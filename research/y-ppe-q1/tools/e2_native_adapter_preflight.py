#!/usr/bin/env python3
"""Actual V4.4 Train/Validation native data-loader preflight for YOLO and RF-DETR.

No model object is instantiated, no weights are loaded, no training/inference is
run, and no Test annotation or image is opened. RF-DETR consumes the native
Roboflow COCO layout; Ultralytics consumes a deterministic YOLO-label view
derived from the same COCO annotations.
"""
from __future__ import annotations

import argparse
import json
import math
import tempfile
import traceback
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import torch
import yaml
from PIL import Image

SPLITS = ("train", "valid")
EXPECTED_COUNTS = {
    "train": {"images": 1514, "annotations": 10958},
    "valid": {"images": 445, "annotations": 3286},
}
EXPECTED_NAMES = [
    "Animal", "Child", "Face Masks", "Gloves", "Goggles", "Hard Hat",
    "No Face Mask", "No Gloves", "No Hard Hat", "No Safety Attire",
    "No Safety Boots", "No Safety Vest", "Pants", "Persons",
    "Safety Boots", "Safety Vests", "Soft Hat",
]


def to_numpy(value: Any) -> np.ndarray:
    if isinstance(value, torch.Tensor):
        return value.detach().cpu().numpy()
    return np.asarray(value)


def finite_array(value: Any) -> bool:
    arr = to_numpy(value)
    return bool(np.isfinite(arr).all())


def canonical_yolo_row(category_id: int, bbox: list[float], width: int, height: int) -> tuple[float, ...]:
    x, y, w, h = map(float, bbox)
    return (float(category_id - 1), (x + w / 2.0) / width, (y + h / 2.0) / height, w / width, h / height)


def sorted_rows(rows: list[tuple[float, ...]]) -> list[tuple[float, ...]]:
    return sorted(tuple(round(float(v), 7) for v in row) for row in rows)


def extract_and_build_yolo_view(archive: Path, root: Path) -> tuple[Path, Path, dict[str, Any]]:
    """Extract Train/Validation only and materialize the deterministic YOLO view."""
    rfdetr_root = root / "rfdetr_coco"
    yolo_root = root / "ultralytics_yolo"
    expected: dict[str, dict[str, list[tuple[float, ...]]]] = {}
    expected_by_id: dict[str, dict[int, list[tuple[float, ...]]]] = {}
    image_id_to_name: dict[str, dict[int, str]] = {}
    class_counts: dict[str, Counter[int]] = {}
    names: list[str] | None = None

    with zipfile.ZipFile(archive, "r") as zf:
        for split in SPLITS:
            raw = zf.read(f"{split}/_annotations.coco.json")
            doc = json.loads(raw)
            category_map = {int(c["id"]): c["name"] for c in doc["categories"]}
            split_names = [category_map[i] for i in range(1, 18)]
            if names is None:
                names = split_names
            if split_names != names or names != EXPECTED_NAMES:
                raise ValueError(f"{split}: frozen class order differs from expected 17-class taxonomy")
            if 0 in {int(a["category_id"]) for a in doc["annotations"]}:
                raise ValueError(f"{split}: category ID 0 'objects' is used by annotations")

            # Native RF-DETR COCO directory: train/valid plus each split's COCO JSON.
            rf_split = rfdetr_root / split
            rf_split.mkdir(parents=True, exist_ok=True)
            (rf_split / "_annotations.coco.json").write_bytes(raw)

            image_dir = yolo_root / "images" / ("train" if split == "train" else "val")
            label_dir = yolo_root / "labels" / ("train" if split == "train" else "val")
            image_dir.mkdir(parents=True, exist_ok=True)
            label_dir.mkdir(parents=True, exist_ok=True)

            by_image: dict[int, list[dict[str, Any]]] = {}
            class_counts[split] = Counter()
            for ann in doc["annotations"]:
                by_image.setdefault(int(ann["image_id"]), []).append(ann)
                class_counts[split][int(ann["category_id"]) - 1] += 1

            expected[split] = {}
            expected_by_id[split] = {}
            image_id_to_name[split] = {}
            seen_stems: set[str] = set()
            for image in doc["images"]:
                filename = str(image["file_name"])
                stem = Path(filename).stem
                if stem in seen_stems:
                    raise ValueError(f"{split}: duplicate filename stem prevents unambiguous YOLO label mapping")
                seen_stems.add(stem)
                member = f"{split}/{filename}"
                raw_image = zf.read(member)
                (rf_split / filename).write_bytes(raw_image)
                (image_dir / filename).write_bytes(raw_image)

                width, height = int(image["width"]), int(image["height"])
                rows = [
                    canonical_yolo_row(int(a["category_id"]), a["bbox"], width, height)
                    for a in by_image.get(int(image["id"]), [])
                ]
                expected[split][filename] = rows
                image_id = int(image["id"])
                expected_by_id[split][image_id] = rows
                image_id_to_name[split][image_id] = filename
                lines = [
                    f"{int(row[0])} {row[1]:.10f} {row[2]:.10f} {row[3]:.10f} {row[4]:.10f}"
                    for row in rows
                ]
                (label_dir / f"{stem}.txt").write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    assert names is not None
    yaml_doc = {
        "path": str(yolo_root),
        "train": "images/train",
        "val": "images/val",
        "names": names,
        "nc": 17,
    }
    (yolo_root / "data.yaml").write_text(yaml.safe_dump(yaml_doc, sort_keys=False), encoding="utf-8")
    return rfdetr_root, yolo_root, {
        "names": names,
        "expected_yolo_rows": expected,
        "expected_rfdetr_rows_by_image_id": expected_by_id,
        "image_id_to_name": image_id_to_name,
        "source_class_counts": {
            split: {str(k): int(v) for k, v in sorted(counter.items())}
            for split, counter in class_counts.items()
        },
    }


def run_ultralytics_loader(yolo_root: Path, expected: dict[str, Any]) -> dict[str, Any]:
    from ultralytics.data.dataset import YOLODataset
    from ultralytics.utils import DEFAULT_CFG

    results: dict[str, Any] = {}
    for split in SPLITS:
        img_dir = yolo_root / "images" / ("train" if split == "train" else "val")
        data = {"names": expected["names"], "nc": 17}
        ds = YOLODataset(
            img_path=str(img_dir),
            imgsz=640,
            batch_size=1,
            augment=False,
            hyp=DEFAULT_CFG,
            rect=False,
            cache=False,
            single_cls=False,
            stride=32,
            pad=0.0,
            prefix=f"{split}: ",
            data=data,
            task="detect",
        )
        if len(ds) != EXPECTED_COUNTS[split]["images"]:
            raise ValueError(f"Ultralytics {split}: dataset length mismatch")

        loaded_images = 0
        loaded_annotations = 0
        class_counts: Counter[int] = Counter()
        geometry_checks = 0
        expected_rows = expected["expected_yolo_rows"][split]

        for index in range(len(ds)):
            sample = ds[index]
            image = sample.get("img")
            if not isinstance(image, torch.Tensor) or tuple(image.shape) != (3, 640, 640):
                raise ValueError(f"Ultralytics {split}: unexpected image tensor shape")
            im_file = Path(str(sample.get("im_file", ""))).name
            if im_file not in expected_rows:
                raise ValueError(f"Ultralytics {split}: loader returned an unknown image path")
            cls = to_numpy(sample.get("cls", np.empty((0, 1)))).reshape(-1)
            boxes = to_numpy(sample.get("bboxes", np.empty((0, 4)))).reshape(-1, 4)
            if len(cls) != len(boxes):
                raise ValueError(f"Ultralytics {split}: class/box row count mismatch")
            if not finite_array(cls) or not finite_array(boxes):
                raise ValueError(f"Ultralytics {split}: non-finite class/box values")
            if len(boxes) and (
                np.any(cls < 0) or np.any(cls >= 17)
                or np.any(boxes < -1e-6) or np.any(boxes > 1.000001)
                or np.any(boxes[:, 2:] <= 0)
            ):
                raise ValueError(f"Ultralytics {split}: invalid class index or normalized box")
            actual_rows = [
                (float(int(round(float(c)))), *map(float, b))
                for c, b in zip(cls, boxes)
            ]
            expected_image_rows = expected_rows[im_file]
            if len(actual_rows) != len(expected_image_rows):
                raise ValueError(f"Ultralytics {split}: annotation count changed for an image")
            a = np.asarray(sorted_rows(actual_rows), dtype=np.float64).reshape(-1, 5)
            e = np.asarray(sorted_rows(expected_image_rows), dtype=np.float64).reshape(-1, 5)
            if a.shape != e.shape or (a.size and not np.allclose(a, e, atol=2e-5, rtol=0)):
                raise ValueError(f"Ultralytics {split}: class/box coordinates changed during native loading")
            for c in cls:
                class_counts[int(round(float(c)))] += 1
            loaded_images += 1
            loaded_annotations += len(cls)
            geometry_checks += 1

        expected_classes = {int(k): int(v) for k, v in expected["source_class_counts"][split].items()}
        if dict(sorted(class_counts.items())) != expected_classes:
            raise ValueError(f"Ultralytics {split}: class counts differ from source COCO mapping")
        if loaded_annotations != EXPECTED_COUNTS[split]["annotations"]:
            raise ValueError(f"Ultralytics {split}: total annotation count mismatch")

        results[split] = {
            "images_loaded": loaded_images,
            "annotations_loaded": loaded_annotations,
            "class_counts_zero_based": {str(k): int(v) for k, v in sorted(class_counts.items())},
            "native_image_shape": [3, 640, 640],
            "exact_class_box_roundtrip_checks": geometry_checks,
            "augmentation_enabled": False,
        }
    return results


def run_rfdetr_loader(rfdetr_root: Path, expected: dict[str, Any], output_dir: Path) -> dict[str, Any]:
    import torchvision
    if not callable(getattr(torch.jit, "script", None)):
        raise RuntimeError(
            f"RF-DETR 1.10.1 requires torch.jit.script, unavailable in torch {torch.__version__}; "
            "use the validated CPU preflight pin or qualify a newer RF-DETR release."
        )
    from rfdetr.config import RFDETRSmallConfig, TrainConfig
    from rfdetr.training import RFDETRDataModule

    model_fields = set(RFDETRSmallConfig.model_fields)
    train_fields = set(TrainConfig.model_fields)
    required_model = {"num_classes", "resolution", "pretrain_weights"}
    required_train = {"dataset_dir", "dataset_file", "output_dir", "epochs", "batch_size", "num_workers", "run_test", "multi_scale", "aug_config", "scale_jitter", "pack_targets", "use_ema"}
    if not required_model.issubset(model_fields) or not required_train.issubset(train_fields):
        raise ValueError("Pinned RF-DETR API does not expose the required configuration fields")

    model_config = RFDETRSmallConfig(num_classes=17, resolution=640, pretrain_weights=None)
    train_config = TrainConfig(
        dataset_file="roboflow",
        dataset_dir=str(rfdetr_root),
        output_dir=str(output_dir),
        epochs=1,
        batch_size=1,
        num_workers=0,
        run_test=False,
        multi_scale=False,
        aug_config={},
        scale_jitter=False,
        pack_targets=False,
        use_ema=False,
    )
    dm = RFDETRDataModule(model_config, train_config)
    dm.setup("fit")

    class_names = list(dm.class_names or [])
    if class_names != expected["names"]:
        raise ValueError(f"RF-DETR class-name order mismatch: {class_names!r}")

    results: dict[str, Any] = {}
    for split, loader in (("train", dm.train_dataloader()), ("valid", dm.val_dataloader())):
        loaded_images = 0
        loaded_annotations = 0
        class_counts: Counter[int] = Counter()
        seen_ids: set[int] = set()
        geometry_checks = 0
        expected_by_id = expected["expected_rfdetr_rows_by_image_id"][split]
        image_id_to_name = expected["image_id_to_name"][split]

        for batch in loader:
            if not isinstance(batch, (tuple, list)) or len(batch) < 2:
                raise ValueError(f"RF-DETR {split}: unexpected dataloader batch structure")
            samples, targets = batch[0], batch[1]
            if not isinstance(targets, (tuple, list)):
                raise ValueError(f"RF-DETR {split}: targets are not a sequence")
            tensor = getattr(samples, "tensors", samples if isinstance(samples, torch.Tensor) else None)
            if tensor is None or not isinstance(tensor, torch.Tensor):
                raise ValueError(f"RF-DETR {split}: image batch is not a tensor/NestedTensor")
            if tensor.ndim != 4 or tensor.shape[1] != 3 or tuple(tensor.shape[-2:]) != (640, 640):
                raise ValueError(f"RF-DETR {split}: unexpected image batch shape")

            for target in targets:
                labels = to_numpy(target.get("labels", np.empty((0,), dtype=np.int64))).reshape(-1)
                boxes = to_numpy(target.get("boxes", np.empty((0, 4)))).reshape(-1, 4)
                if len(labels) != len(boxes):
                    raise ValueError(f"RF-DETR {split}: class/box row count mismatch")
                if not finite_array(labels) or not finite_array(boxes):
                    raise ValueError(f"RF-DETR {split}: non-finite class/box values")
                if len(labels) and (
                    np.any(labels < 0) or np.any(labels >= 17)
                    or np.any(boxes < -1e-6) or np.any(boxes > 1.000001)
                ):
                    raise ValueError(f"RF-DETR {split}: invalid class index or normalized box")
                image_id = target.get("image_id")
                if image_id is None:
                    raise ValueError(f"RF-DETR {split}: target is missing the source image_id")
                ids = to_numpy(image_id).reshape(-1)
                if len(ids) != 1:
                    raise ValueError(f"RF-DETR {split}: target image_id is not scalar")
                iid = int(ids[0])
                seen_ids.add(iid)
                if iid not in expected_by_id:
                    raise ValueError(f"RF-DETR {split}: loader returned unknown image_id {iid}")
                actual_rows = [
                    (float(int(round(float(label)))), *map(float, box))
                    for label, box in zip(labels, boxes)
                ]
                expected_rows = expected_by_id[iid]
                if len(actual_rows) != len(expected_rows):
                    raise ValueError(f"RF-DETR {split}: annotation count changed for image {image_id_to_name[iid]}")
                actual_sorted = np.asarray(sorted_rows(actual_rows), dtype=np.float64).reshape(-1, 5)
                expected_sorted = np.asarray(sorted_rows(expected_rows), dtype=np.float64).reshape(-1, 5)
                if actual_sorted.shape != expected_sorted.shape or (actual_sorted.size and not np.allclose(actual_sorted, expected_sorted, atol=2e-5, rtol=0)):
                    raise ValueError(f"RF-DETR {split}: class/box coordinates changed for image {image_id_to_name[iid]}")
                geometry_checks += 1
                for label in labels:
                    class_counts[int(round(float(label)))] += 1
                loaded_images += 1
                loaded_annotations += len(labels)

        expected_classes = {int(k): int(v) for k, v in expected["source_class_counts"][split].items()}
        if dict(sorted(class_counts.items())) != expected_classes:
            raise ValueError(f"RF-DETR {split}: class counts differ from source COCO mapping")
        if loaded_images != EXPECTED_COUNTS[split]["images"]:
            raise ValueError(f"RF-DETR {split}: image count mismatch")
        if loaded_annotations != EXPECTED_COUNTS[split]["annotations"]:
            raise ValueError(f"RF-DETR {split}: annotation count mismatch")
        if seen_ids and len(seen_ids) != loaded_images:
            raise ValueError(f"RF-DETR {split}: image IDs are not unique within split")

        results[split] = {
            "images_loaded": loaded_images,
            "annotations_loaded": loaded_annotations,
            "class_counts_zero_based": {str(k): int(v) for k, v in sorted(class_counts.items())},
            "image_ids_unique_within_split": len(seen_ids) == loaded_images,
            "exact_class_box_roundtrip_checks": geometry_checks,
            "native_image_shape": [3, 640, 640],
            "dataset_file": "roboflow",
            "category_id_remapping_expected": "COCO category IDs 1..17 -> contiguous model labels 0..16",
            "augmentation_config": {},
            "scale_jitter": False,
        }
    return {
        "package_version": __import__("importlib.metadata", fromlist=["version"]).version("rfdetr"),
        "torch_version": torch.__version__,
        "torchvision_version": torchvision.__version__,
        "torch_jit_script_available": callable(getattr(torch.jit, "script", None)),
        "class_names": class_names,
        "model_config_num_classes": int(model_config.num_classes),
        "train_config_dataset_file": train_config.dataset_file,
        "splits": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--zip", dest="archive", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    report: dict[str, Any] = {
        "status": "INCOMPLETE",
        "scope": "Train/Validation native data-loader preflight only; no model weights, training, inference, or Test split access.",
        "training_invoked": False,
        "inference_invoked": False,
        "model_weights_loaded": False,
        "test_split_accessed": False,
        "blockers": [],
    }

    try:
        with tempfile.TemporaryDirectory(prefix="yppe-e2-native-") as td:
            root = Path(td)
            rfdetr_root, yolo_root, expected = extract_and_build_yolo_view(args.archive, root)
            report["class_names_expected"] = expected["names"]
            report["source_class_counts"] = expected["source_class_counts"]

            report["ultralytics"] = {
                "package_version": __import__("importlib.metadata", fromlist=["version"]).version("ultralytics"),
                "splits": run_ultralytics_loader(yolo_root, expected),
            }
            report["rfdetr"] = run_rfdetr_loader(rfdetr_root, expected, root / "rfdetr-output")

        report["status"] = "NATIVE_ADAPTERS_PASS_NOT_E2_PASS"
        report["limitations"] = [
            "This verifies actual Train/Validation data loaders and label mapping only.",
            "No detector model weights were loaded and no forward pass, inference, training, or GPU test was performed.",
            "No Test annotation JSON or Test image bytes were opened.",
            "This does not validate the common real-prediction AP/FNR/FPPI evaluator, checkpoint architecture compatibility, GPU runtime, or resource controls.",
        ]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "training_invoked": False, "inference_invoked": False}))
        return 0
    except Exception as exc:
        report["status"] = "NATIVE_ADAPTER_PREFLIGHT_FAILED"
        report["error_type"] = type(exc).__name__
        report["error"] = str(exc)[:1500]
        report["traceback"] = traceback.format_exc()[-6000:]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "error_type": report["error_type"]}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
