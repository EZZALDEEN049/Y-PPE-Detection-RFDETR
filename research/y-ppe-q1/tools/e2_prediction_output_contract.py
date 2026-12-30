#!/usr/bin/env python3
"""Synthetic native post-processing/output-schema contract for YOLO and RF-DETR.

Uses the pinned libraries' real post-processors with deterministic tensors.
No model is instantiated, no weights or images are loaded, and no inference,
training, or Test access occurs. The fixtures are not model predictions.
"""
from __future__ import annotations

import argparse
import json
import math
import traceback
import zipfile
from pathlib import Path
from typing import Any

import torch
from rfdetr.models.postprocess import PostProcess
from ultralytics.utils.nms import non_max_suppression

EXPECTED_NAMES = [
    "Animal", "Child", "Face Masks", "Gloves", "Goggles", "Hard Hat",
    "No Face Mask", "No Gloves", "No Hard Hat", "No Safety Attire",
    "No Safety Boots", "No Safety Vest", "Pants", "Persons",
    "Safety Boots", "Safety Vests", "Soft Hat",
]
NUM_CLASSES = 17
BACKGROUND_ID = 17
THRESHOLD_FIXTURE = 0.5
MAX_DET = 300


def read_names(archive: Path) -> list[str]:
    with zipfile.ZipFile(archive, "r") as zf:
        train = json.loads(zf.read("train/_annotations.coco.json"))
        valid = json.loads(zf.read("valid/_annotations.coco.json"))
    def mapping(doc: dict[str, Any]) -> dict[int, str]:
        cats = sorted(doc["categories"], key=lambda x: int(x["id"]))
        return {int(c["id"]): str(c["name"]) for c in cats}
    train_map, valid_map = mapping(train), mapping(valid)
    if train_map != valid_map:
        raise ValueError("Train and Validation category maps differ")
    if train_map.get(0) != "objects":
        raise ValueError("Unused legacy category ID 0 'objects' missing")
    used = {k: v for k, v in train_map.items() if k != 0}
    if list(used) != list(range(1, NUM_CLASSES + 1)):
        raise ValueError("Expected used COCO category IDs 1..17")
    names = [used[i] for i in range(1, NUM_CLASSES + 1)]
    if names != EXPECTED_NAMES:
        raise ValueError("Actual V4.4 class order differs from the frozen 17-class taxonomy")
    if any(int(a["category_id"]) == 0 for a in train["annotations"] + valid["annotations"]):
        raise ValueError("Unused category ID 0 is referenced by an annotation")
    return names


def to_coco(
    xyxy: torch.Tensor,
    scores: torch.Tensor,
    labels: torch.Tensor,
    image_id: int,
    *,
    drop_background: bool,
) -> list[dict[str, Any]]:
    rows = []
    for box, score, label in zip(xyxy.detach().cpu(), scores.detach().cpu(), labels.detach().cpu(), strict=True):
        class_id = int(label.item())
        confidence = float(score.item())
        if drop_background and class_id == BACKGROUND_ID:
            continue
        if not 0 <= class_id < NUM_CLASSES:
            raise ValueError(f"Unexpected native class index {class_id}")
        vals = [float(v) for v in box.tolist()]
        if not all(math.isfinite(v) for v in vals) or not math.isfinite(confidence):
            raise ValueError("Non-finite native prediction")
        x1, y1, x2, y2 = vals
        if x1 < 0 or y1 < 0 or x2 > 640 or y2 > 640 or x2 <= x1 or y2 <= y1:
            raise ValueError(f"Invalid native xyxy box {vals}")
        if not 0.0 <= confidence <= 1.0:
            raise ValueError(f"Invalid confidence {confidence}")
        rows.append({
            "image_id": int(image_id),
            "category_id": class_id + 1,
            "bbox": [x1, y1, x2 - x1, y2 - y1],
            "score": confidence,
        })
    return rows


def run_yolo_native_fixture() -> dict[str, Any]:
    # Raw Ultralytics prediction contract: [B, 4 + nc, N], xywh center pixels
    # followed by per-class sigmoid scores.
    raw = torch.zeros((1, 4 + NUM_CLASSES, 4), dtype=torch.float32)
    raw[0, 0:4, :] = torch.tensor([
        [160.0, 160.0, 480.0, 320.0],
        [160.0, 160.0, 480.0, 320.0],
        [128.0, 128.0, 100.0, 40.0],
        [192.0, 192.0, 80.0, 40.0],
    ])
    raw[0, 4 + 0, 0] = 0.95
    raw[0, 4 + 0, 1] = 0.85  # duplicate of query 0; native NMS should suppress
    raw[0, 4 + 16, 2] = 0.90
    raw[0, 4 + 1, 3] = 0.49  # below the fixture threshold

    result = non_max_suppression(
        raw,
        conf_thres=THRESHOLD_FIXTURE,
        iou_thres=0.5,
        max_det=MAX_DET,
        nc=NUM_CLASSES,
        multi_label=False,
        agnostic=False,
    )[0]
    if result.shape != (2, 6):
        raise AssertionError(f"YOLO NMS expected 2 detections after duplicate/threshold filtering; got {tuple(result.shape)}")
    rows = to_coco(result[:, :4], result[:, 4], result[:, 5].long(), 101, drop_background=False)
    expected = [
        {"image_id": 101, "category_id": 1, "bbox": [96.0, 64.0, 128.0, 192.0]},
        {"image_id": 101, "category_id": 17, "bbox": [430.0, 440.0, 100.0, 80.0]},
    ]
    actual = [{"image_id": r["image_id"], "category_id": r["category_id"], "bbox": r["bbox"]} for r in rows]
    if actual != expected:
        raise AssertionError(f"YOLO canonical detections differ: {actual}")
    return {
        "package_version": __import__("importlib.metadata", fromlist=["version"]).version("ultralytics"),
        "postprocessor": "ultralytics.utils.nms.non_max_suppression",
        "input_shape": list(raw.shape),
        "native_output_shape": list(result.shape),
        "confidence_threshold_fixture": THRESHOLD_FIXTURE,
        "nms_iou_fixture_only": 0.5,
        "max_det": MAX_DET,
        "native_box_format": "xyxy absolute pixels",
        "canonical_box_format": "xywh absolute pixels",
        "class_index_to_coco_category": "native 0..16 -> COCO 1..17",
        "duplicate_same_class_suppressed": True,
        "below_threshold_detection_dropped": True,
        "background_output_slot": None,
        "canonical_detections": rows,
    }


def run_rfdetr_native_fixture() -> dict[str, Any]:
    # RF-DETR logits have 17 foreground slots plus slot 17 no-object.
    # PostProcess performs top-k selection and xyxy pixel conversion; its
    # detection-only path does not apply NMS. The wrapper's predict() uses
    # strict scores > threshold and exposes background as class_id 17, so the
    # common adapter explicitly drops that slot.
    logits = torch.full((1, 5, NUM_CLASSES + 1), -10.0, dtype=torch.float32)
    logits[0, 0, 0] = 5.0
    logits[0, 1, 0] = 4.0  # duplicate query; native DETR postprocess retains both
    logits[0, 2, 16] = 4.5
    logits[0, 3, BACKGROUND_ID] = 6.0  # no-object/background slot
    logits[0, 4, 1] = -0.04  # sigmoid ~= 0.49, below fixture threshold

    boxes = torch.tensor([[
        [0.25, 0.25, 0.20, 0.30],
        [0.25, 0.25, 0.20, 0.30],
        [0.75, 0.75, 0.15625, 0.125],
        [0.50, 0.50, 0.10, 0.10],
        [0.50, 0.50, 0.10, 0.10],
    ]], dtype=torch.float32)
    post = PostProcess(num_select=MAX_DET)
    outputs = post({"pred_logits": logits, "pred_boxes": boxes}, torch.tensor([[640, 640]]))
    result = outputs[0]
    scores, labels, xyxy = result["scores"], result["labels"], result["boxes"]
    keep = scores > THRESHOLD_FIXTURE
    filtered_scores = scores[keep]
    filtered_labels = labels[keep]
    filtered_boxes = xyxy[keep]
    pre_filter_background_count = int((filtered_labels == BACKGROUND_ID).sum().item())
    rows = to_coco(filtered_boxes, filtered_scores, filtered_labels, 101, drop_background=True)
    if len(rows) != 3:
        raise AssertionError(f"RF-DETR expected 3 foreground detections after background/threshold filtering; got {len(rows)}")
    if any(r["category_id"] == BACKGROUND_ID + 1 for r in rows):
        raise AssertionError("RF-DETR no-object/background slot leaked into COCO detections")
    expected_boxes = [
        [96.0, 64.0, 128.0, 192.0],
        [96.0, 64.0, 128.0, 192.0],
        [430.0, 440.0, 100.0, 80.0],
    ]
    actual_boxes = sorted(r["bbox"] for r in rows)
    expected_boxes = sorted(expected_boxes)
    if len(actual_boxes) != len(expected_boxes) or any(
        not all(math.isclose(a, e, rel_tol=0.0, abs_tol=1e-4) for a, e in zip(actual, expected, strict=True))
        for actual, expected in zip(actual_boxes, expected_boxes, strict=True)
    ):
        raise AssertionError(f"RF-DETR canonical xywh conversion differs: {actual_boxes}")
    if pre_filter_background_count != 1:
        raise AssertionError(f"Expected one background slot in native postprocess output, got {pre_filter_background_count}")
    return {
        "package_version": __import__("importlib.metadata", fromlist=["version"]).version("rfdetr"),
        "postprocessor": "rfdetr.models.postprocess.PostProcess",
        "input_logits_shape": list(logits.shape),
        "input_boxes_shape": list(boxes.shape),
        "native_output_shape": list(xyxy.shape),
        "confidence_threshold_fixture": THRESHOLD_FIXTURE,
        "num_select": MAX_DET,
        "native_box_format": "xyxy absolute pixels after normalized cxcywh scaling",
        "canonical_box_format": "xywh absolute pixels",
        "class_index_to_coco_category": "foreground native 0..16 -> COCO 1..17; native 17 no-object dropped",
        "background_slot_seen_before_filter": pre_filter_background_count,
        "background_slot_dropped": True,
        "below_threshold_detection_dropped": True,
        "duplicate_same_class_retained": True,
        "canonical_detections": rows,
    }


def run_cap_fixture() -> dict[str, Any]:
    # 301 disjoint 4x4 boxes in a 31-column grid; both native postprocessors
    # must enforce their documented per-image cap of 300.
    n = MAX_DET + 1
    centers = [(10.0 + 20.0 * (i % 31), 10.0 + 20.0 * (i // 31)) for i in range(n)]

    yolo_raw = torch.zeros((1, 4 + NUM_CLASSES, n), dtype=torch.float32)
    for i, (cx, cy) in enumerate(centers):
        yolo_raw[0, 0:4, i] = torch.tensor([cx, cy, 4.0, 4.0])
        yolo_raw[0, 4, i] = 0.90
    yolo_out = non_max_suppression(
        yolo_raw, conf_thres=0.5, iou_thres=0.5, max_det=MAX_DET, nc=NUM_CLASSES
    )[0]
    if len(yolo_out) != MAX_DET:
        raise AssertionError(f"YOLO max_det cap expected 300, got {len(yolo_out)}")

    rfd_logits = torch.full((1, n, NUM_CLASSES + 1), -10.0, dtype=torch.float32)
    rfd_logits[0, :, 0] = 5.0
    rfd_boxes = torch.tensor([[
        [cx / 640.0, cy / 640.0, 4.0 / 640.0, 4.0 / 640.0] for cx, cy in centers
    ]], dtype=torch.float32)
    rfd_out = PostProcess(num_select=MAX_DET)(
        {"pred_logits": rfd_logits, "pred_boxes": rfd_boxes},
        torch.tensor([[640, 640]]),
    )[0]
    rfd_keep = (rfd_out["scores"] > 0.5) & (rfd_out["labels"] < NUM_CLASSES)
    if int(rfd_keep.sum().item()) != MAX_DET:
        raise AssertionError(f"RF-DETR num_select cap expected 300 foreground detections, got {int(rfd_keep.sum().item())}")

    return {
        "fixture_candidates": n,
        "yolo_max_det": int(len(yolo_out)),
        "rfdetr_num_select": int(rfd_keep.sum().item()),
        "both_caps_equal_300": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--zip", dest="archive", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    report: dict[str, Any] = {
        "status": "INCOMPLETE",
        "scope": "Native post-processing/output contract using deterministic synthetic tensors and actual V4.4 class metadata only.",
        "predictions_are_model_outputs": False,
        "model_weights_loaded": False,
        "model_instantiated": False,
        "forward_pass_invoked": False,
        "training_invoked": False,
        "inference_invoked": False,
        "dataset_image_bytes_read": False,
        "test_split_accessed": False,
        "threshold_selection_invoked": False,
    }
    try:
        names = read_names(args.archive)
        report["frozen_class_names"] = names
        report["ultralytics_yolo11m_output_contract"] = run_yolo_native_fixture()
        report["rfdetr_small_output_contract"] = run_rfdetr_native_fixture()
        report["max_detection_cap_contract"] = run_cap_fixture()
        report["native_postprocessing_asymmetry"] = {
            "yolo": "class-wise NMS suppresses duplicate same-class overlapping boxes",
            "rfdetr": "top-k query/class selection does not apply NMS; duplicate same-class boxes can remain",
            "protocol_requirement": "Explicitly freeze whether native postprocessing is retained or a shared NMS is added before E3; do not silently treat the pipelines as identical."
        }
        report["status"] = "NATIVE_OUTPUT_CONTRACT_PASS_NOT_E2_PASS"
        report["limitations"] = [
            "Fixtures are synthetic tensors, not detector outputs; no model inference or performance is measured.",
            "The test validates native postprocessor APIs, background handling, class index mapping, coordinate conversion, threshold filtering, and 300-detection caps.",
            "Native YOLO NMS and RF-DETR top-k behavior differ; the final experiment protocol must explicitly state whether to retain native postprocessing or apply a shared postprocessor.",
            "No Test data, dataset images, weights, training, inference, or GPU runtime were used."
        ]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "yolo_dets": len(report["ultralytics_yolo11m_output_contract"]["canonical_detections"]), "rfdetr_dets": len(report["rfdetr_small_output_contract"]["canonical_detections"]), "max_det": MAX_DET}))
        return 0
    except Exception as exc:
        report["status"] = "NATIVE_OUTPUT_CONTRACT_FAILED"
        report["error_type"] = type(exc).__name__
        report["error"] = str(exc)[:2000]
        report["traceback"] = traceback.format_exc()[-8000:]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "error_type": report["error_type"], "error": report["error"]}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
