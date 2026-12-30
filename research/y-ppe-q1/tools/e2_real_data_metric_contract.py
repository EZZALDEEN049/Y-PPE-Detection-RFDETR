#!/usr/bin/env python3
"""Run bbox AP and FNR/FPPI contract tests on actual V4.4 Train/Validation metadata.

Predictions are deterministic ground-truth-derived fixtures used only to test
metric contracts. They are NOT detector predictions and must never be reported
as model performance. No model is loaded; no images or Test data are accessed.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import traceback
import zipfile
from pathlib import Path
from typing import Any

from e2_coco_ap_evaluator import evaluate
from e2_contract_preflight import TARGETS, convert, match, summary


def json_default(value: Any) -> Any:
    if hasattr(value, "tolist"):
        return value.tolist()
    if hasattr(value, "item"):
        return value.item()
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")


def load_split(archive: Path, split: str) -> dict[str, Any]:
    with zipfile.ZipFile(archive, "r") as zf:
        return json.loads(zf.read(f"{split}/_annotations.coco.json"))


def rows_from_rf(rf: dict[str, Any]) -> tuple[list[int], list[tuple], list[tuple]]:
    image_ids = [int(im["id"]) for im in rf["images"]]
    gt_rows = []
    pred_rows = []
    for ann in rf["annotations"]:
        base = (
            int(ann["image_id"]),
            int(ann["category_id"]),
            int(ann["id"]),
            [float(v) for v in ann["bbox"]],
        )
        gt_rows.append(base)
        pred_rows.append((*base, 0.99))
    return image_ids, gt_rows, pred_rows


def run_split(split: str, gt: dict[str, Any]) -> dict[str, Any]:
    yolo_view, rf_view = convert(gt)
    image_ids, gt_rows, perfect_rows = rows_from_rf(rf_view)
    detections = [
        {
            "image_id": int(a["image_id"]),
            "category_id": int(a["category_id"]) + 1,
            "bbox": [float(v) for v in a["bbox"]],
            "score": 0.99,
        }
        for a in rf_view["annotations"]
    ]
    fp_pair = next(
        (
            (class_id, image_id)
            for class_id in sorted(TARGETS)
            for image_id in image_ids
            if not any(int(a["image_id"]) == image_id and int(a["category_id"]) == class_id for a in rf_view["annotations"])
        ),
        None,
    )
    if fp_pair is None:
        raise AssertionError(f"{split}: no target-class-negative image is available for an FPPI fixture")
    fp_class, image_without_target = fp_pair
    false_positive_detection = {
        "image_id": int(image_without_target),
        "category_id": int(fp_class) + 1,
        "bbox": [600.0, 600.0, 20.0, 20.0],
        "score": 1.0,
    }

    perfect_ap = evaluate(gt, detections)
    if not math.isclose(perfect_ap["AP"], 1.0, rel_tol=0, abs_tol=1e-12):
        raise AssertionError(f"{split}: exact GT-derived detections did not yield AP=1: {perfect_ap['AP']}")

    empty_ap = evaluate(gt, [])
    if empty_ap["AP"] != 0.0:
        raise AssertionError(f"{split}: empty detections should yield AP=0, got {empty_ap['AP']}")

    missed_detections = copy.deepcopy(detections)
    missed_detections.pop()
    missed_ap = evaluate(gt, missed_detections)
    if not missed_ap["AP"] < perfect_ap["AP"]:
        raise AssertionError(f"{split}: a missed annotation did not reduce AP")

    false_positive_detections = copy.deepcopy(detections)
    false_positive_detections.append(false_positive_detection)
    false_positive_ap = evaluate(gt, false_positive_detections)
    if not false_positive_ap["AP"] < perfect_ap["AP"]:
        raise AssertionError(f"{split}: a high-confidence false positive did not reduce AP")

    perfect_counts = match(image_ids, gt_rows, perfect_rows, 0.5)
    perfect_metrics = summary(image_ids, perfect_counts)
    if perfect_metrics["fppi"] != 0.0 or any(v != 0.0 for v in perfect_metrics["fnr"].values() if v is not None):
        raise AssertionError(f"{split}: perfect one-to-one match did not yield FNR=0 and FPPI=0")

    target_ann = next(a for a in rf_view["annotations"] if int(a["category_id"]) in TARGETS)
    target_class = int(target_ann["category_id"])
    target_support = sum(1 for a in rf_view["annotations"] if int(a["category_id"]) == target_class)
    miss_id = int(target_ann["id"])
    missed_rows = [r for r in perfect_rows if not (r[0] == int(target_ann["image_id"]) and r[2] == miss_id)]
    missed_counts = match(image_ids, gt_rows, missed_rows, 0.5)
    missed_metrics = summary(image_ids, missed_counts)
    expected_fnr = 1.0 / target_support
    if not math.isclose(missed_metrics["fnr"][target_class], expected_fnr, rel_tol=0, abs_tol=1e-12):
        raise AssertionError(f"{split}: one missed target annotation produced incorrect FNR")

    fp_row = (int(image_without_target), int(fp_class), 2_000_000_000, [600.0, 600.0, 20.0, 20.0], 0.99)
    with_fp_counts = match(image_ids, gt_rows, perfect_rows + [fp_row], 0.5)
    with_fp_metrics = summary(image_ids, with_fp_counts)
    expected_fppi = 1.0 / len(image_ids)
    if not math.isclose(with_fp_metrics["fppi"], expected_fppi, rel_tol=0, abs_tol=1e-12):
        raise AssertionError(f"{split}: one false positive did not yield FPPI=1/N")

    return {
        "split": split,
        "images": len(image_ids),
        "annotations": len(gt["annotations"]),
        "segmentation_ignored_in_bbox_target_view": int(rf_view.get("info", {}).get("segmentation_ignored_count", 0)),
        "yolo_image_roster_including_empty_images": len(yolo_view),
        "perfect_gt_derived_bbox_ap": perfect_ap,
        "empty_prediction_bbox_ap": empty_ap,
        "one_miss_bbox_ap": missed_ap,
        "high_confidence_false_positive_bbox_ap": false_positive_ap,
        "perfect_fnr_by_target_class": perfect_metrics["fnr"],
        "perfect_fppi": perfect_metrics["fppi"],
        "one_missed_target_class_index": target_class,
        "one_miss_expected_fnr": expected_fnr,
        "one_miss_observed_fnr": missed_metrics["fnr"][target_class],
        "one_false_positive_class_index": fp_class,
        "one_false_positive_image_id": int(image_without_target),
        "one_false_positive_expected_fppi": expected_fppi,
        "one_false_positive_observed_fppi": with_fp_metrics["fppi"],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--zip", dest="archive", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    report: dict[str, Any] = {
        "status": "INCOMPLETE",
        "scope": "Actual V4.4 Train/Validation annotation metadata; GT-derived metric contract fixtures only; no model inference or Test access.",
        "prediction_provenance": "Deterministic fixtures copied/perturbed from actual ground-truth boxes; NOT model predictions and NOT performance results.",
        "training_invoked": False,
        "inference_invoked": False,
        "model_weights_loaded": False,
        "test_split_accessed": False,
        "dataset_image_bytes_read": False,
        "threshold_selection_invoked": False,
        "blockers": [],
    }
    try:
        train = load_split(args.archive, "train")
        valid = load_split(args.archive, "valid")
        report["splits"] = {
            "train": run_split("train", train),
            "valid": run_split("valid", valid),
        }
        report["status"] = "REAL_DATA_METRIC_CONTRACT_PASS_NOT_E2_PASS"
        report["limitations"] = [
            "All predictions are constructed from ground-truth annotations; no detector output or model performance is measured.",
            "This tests the bbox AP evaluator and FNR/FPPI one-to-one matching/denominators against actual V4.4 metadata only.",
            "No Test annotation JSON or image bytes were opened.",
            "Native model post-processing and real prediction serialization remain to be validated after the separate head audit.",
            "No threshold selection, training, inference, or GPU runtime test was performed.",
        ]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False, default=json_default) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "train_AP": report["splits"]["train"]["perfect_gt_derived_bbox_ap"]["AP"], "valid_AP": report["splits"]["valid"]["perfect_gt_derived_bbox_ap"]["AP"]}))
        return 0
    except Exception as exc:
        report["status"] = "REAL_DATA_METRIC_CONTRACT_FAILED"
        report["error_type"] = type(exc).__name__
        report["error"] = str(exc)[:2000]
        report["traceback"] = traceback.format_exc()[-8000:]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "error_type": report["error_type"], "error": report["error"]}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
