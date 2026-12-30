#!/usr/bin/env python3
"""Read-only structural audit of the actual V4.4 COCO archive for E2.

This tool does not train, load a detector, run inference, or open Test image bytes.
It audits Test annotation metadata and archive membership only. Train/Validation
image bytes are decoded to verify native input geometry before adapter work.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import tempfile
import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath
from typing import Any

from PIL import Image

SPLITS = ("train", "valid", "test")
EXPECTED_COUNTS = {
    "train": {"images": 1514, "annotations": 10958},
    "valid": {"images": 445, "annotations": 3286},
    "test": {"images": 234, "annotations": 1131},
}
EXPECTED_COCO_SHA256 = {
    "train": "8c3110837e011a1d33d21a009be43d8658ba385a55693fdf702e108eb36f7398",
    "valid": "67bd9b828be739884618265ab2e278d8b1dbb5a56f5e070db1f2e34c0c11c55a",
    "test": "40c82d4dc0d61a8657251b0a20bbb9b2cae3214d530794eabe3b89117959b627",
}
EXPECTED_CATEGORIES = {
    0: "objects",
    1: "Animal",
    2: "Child",
    3: "Face Masks",
    4: "Gloves",
    5: "Goggles",
    6: "Hard Hat",
    7: "No Face Mask",
    8: "No Gloves",
    9: "No Hard Hat",
    10: "No Safety Attire",
    11: "No Safety Boots",
    12: "No Safety Vest",
    13: "Pants",
    14: "Persons",
    15: "Safety Boots",
    16: "Safety Vests",
    17: "Soft Hat",
}
USED_CATEGORY_IDS = set(range(1, 18))


def is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))


def safe_member_name(value: Any) -> bool:
    if not isinstance(value, str) or not value or "\\" in value:
        return False
    p = PurePosixPath(value)
    return not p.is_absolute() and all(part not in ("", ".", "..") for part in p.parts)


def segmentation_kind(value: Any) -> tuple[str, bool]:
    if value is None:
        return "missing", True
    if value == []:
        return "empty", True
    if isinstance(value, list):
        for polygon in value:
            if not isinstance(polygon, list) or len(polygon) < 6 or len(polygon) % 2:
                return "invalid", False
            if not all(is_number(x) for x in polygon):
                return "invalid", False
        return "polygon", True
    if isinstance(value, dict):
        ok = "counts" in value and "size" in value
        return ("rle", True) if ok else ("invalid", False)
    return "invalid", False


def audit_archive(
    archive_path: Path,
    expected_counts: dict[str, dict[str, int]] | None = None,
    expected_hashes: dict[str, str] | None = None,
) -> dict[str, Any]:
    if expected_counts is None:
        expected_counts = EXPECTED_COUNTS
    if expected_hashes is None:
        expected_hashes = EXPECTED_COCO_SHA256
    blockers: list[str] = []
    warnings: list[str] = []
    split_reports: dict[str, Any] = {}
    image_ids_by_split: dict[str, set[int]] = {}
    annotation_ids_by_split: dict[str, set[int]] = {}
    category_maps: dict[str, dict[int, str]] = {}

    with zipfile.ZipFile(archive_path, "r") as zf:
        members = set(zf.namelist())

        for split in SPLITS:
            annotation_path = f"{split}/_annotations.coco.json"
            if annotation_path not in members:
                blockers.append(f"{split}: missing COCO annotation JSON")
                continue

            raw = zf.read(annotation_path)
            coco_sha = hashlib.sha256(raw).hexdigest()
            if expected_hashes and coco_sha != expected_hashes.get(split):
                blockers.append(f"{split}: COCO JSON SHA-256 differs from frozen V4.4 reference")

            try:
                doc = json.loads(raw)
            except Exception:
                blockers.append(f"{split}: COCO JSON is not valid JSON")
                continue

            images = doc.get("images")
            annotations = doc.get("annotations")
            categories = doc.get("categories")
            if not isinstance(images, list) or not isinstance(annotations, list) or not isinstance(categories, list):
                blockers.append(f"{split}: images/annotations/categories must be lists")
                continue

            if len(images) != expected_counts[split]["images"]:
                blockers.append(f"{split}: image count differs from frozen V4.4 count")
            if len(annotations) != expected_counts[split]["annotations"]:
                blockers.append(f"{split}: annotation count differs from frozen V4.4 count")

            cmap: dict[int, str] = {}
            category_ids_seen: set[int] = set()
            for category in categories:
                if not isinstance(category, dict):
                    blockers.append(f"{split}: malformed category record")
                    continue
                cid, name = category.get("id"), category.get("name")
                if not isinstance(cid, int) or isinstance(cid, bool) or not isinstance(name, str):
                    blockers.append(f"{split}: invalid category ID/name")
                    continue
                if cid in category_ids_seen:
                    blockers.append(f"{split}: duplicate category ID")
                category_ids_seen.add(cid)
                cmap[cid] = name
            category_maps[split] = cmap
            if cmap != EXPECTED_CATEGORIES:
                blockers.append(f"{split}: category ID/name map differs from frozen 17-class taxonomy")

            image_ids: set[int] = set()
            filenames: set[str] = set()
            image_sizes: dict[int, tuple[int, int]] = {}
            missing_files = 0
            bad_image_metadata = 0
            decode_errors = 0
            decoded_images = 0
            empty_images = 0
            image_annotation_counts: Counter[int] = Counter()

            for image in images:
                if not isinstance(image, dict):
                    bad_image_metadata += 1
                    continue
                iid = image.get("id")
                if not isinstance(iid, int) or isinstance(iid, bool):
                    bad_image_metadata += 1
                    continue
                if iid in image_ids:
                    blockers.append(f"{split}: duplicate image ID within split")
                image_ids.add(iid)

                width, height = image.get("width"), image.get("height")
                if not isinstance(width, int) or not isinstance(height, int) or width != 640 or height != 640:
                    bad_image_metadata += 1
                image_sizes[iid] = (width, height) if isinstance(width, int) and isinstance(height, int) else (0, 0)

                filename = image.get("file_name")
                if not safe_member_name(filename):
                    bad_image_metadata += 1
                    continue
                if filename in filenames:
                    blockers.append(f"{split}: duplicate file_name within split")
                filenames.add(filename)

                member = f"{split}/{filename}"
                if member not in members:
                    missing_files += 1
                    continue

                # Test image bytes are deliberately not opened in this preflight.
                if split in ("train", "valid"):
                    try:
                        with zf.open(member, "r") as stream:
                            with Image.open(stream) as im:
                                im.load()
                                if im.size != (width, height) or im.size != (640, 640):
                                    bad_image_metadata += 1
                                decoded_images += 1
                    except Exception:
                        decode_errors += 1

            if bad_image_metadata:
                blockers.append(f"{split}: invalid image metadata or decoded dimensions ({bad_image_metadata})")
            if missing_files:
                blockers.append(f"{split}: missing image archive members ({missing_files})")
            if decode_errors:
                blockers.append(f"{split}: Train/Validation image decode failures ({decode_errors})")

            image_ids_by_split[split] = image_ids

            annotation_ids: set[int] = set()
            class_counts: Counter[int] = Counter()
            invalid_bbox = 0
            out_of_bounds_bbox = 0
            orphan_annotations = 0
            unknown_categories = 0
            missing_area = 0
            invalid_area = 0
            bbox_area_mismatch = 0
            crowd_nonzero = 0
            crowd_invalid = 0
            ignore_nonzero = 0
            ignore_invalid = 0
            segmentation_counts: Counter[str] = Counter()
            invalid_segmentation = 0

            for ann in annotations:
                if not isinstance(ann, dict):
                    invalid_bbox += 1
                    continue

                aid = ann.get("id")
                if not isinstance(aid, int) or isinstance(aid, bool):
                    invalid_bbox += 1
                elif aid in annotation_ids:
                    blockers.append(f"{split}: duplicate annotation ID within split")
                else:
                    annotation_ids.add(aid)

                iid = ann.get("image_id")
                if iid not in image_ids:
                    orphan_annotations += 1
                else:
                    image_annotation_counts[iid] += 1

                cid = ann.get("category_id")
                if cid not in USED_CATEGORY_IDS:
                    unknown_categories += 1
                else:
                    class_counts[cid] += 1

                bbox = ann.get("bbox")
                if not isinstance(bbox, list) or len(bbox) != 4 or not all(is_number(v) for v in bbox):
                    invalid_bbox += 1
                else:
                    x, y, w, h = map(float, bbox)
                    if w <= 0 or h <= 0:
                        invalid_bbox += 1
                    iw, ih = image_sizes.get(iid, (0, 0))
                    if x < 0 or y < 0 or x + w > iw + 1e-8 or y + h > ih + 1e-8:
                        out_of_bounds_bbox += 1

                    area = ann.get("area")
                    if area is None:
                        missing_area += 1
                    elif not is_number(area) or float(area) <= 0:
                        invalid_area += 1
                    elif w > 0 and h > 0 and abs(float(area) - w * h) / max(w * h, 1e-12) > 0.01:
                        bbox_area_mismatch += 1

                crowd = ann.get("iscrowd", 0)
                if isinstance(crowd, bool):
                    crowd = int(crowd)
                if not isinstance(crowd, int) or crowd not in (0, 1):
                    crowd_invalid += 1
                elif crowd:
                    crowd_nonzero += 1

                ignore = ann.get("ignore", 0)
                if isinstance(ignore, bool):
                    ignore = int(ignore)
                if not isinstance(ignore, int) or ignore not in (0, 1):
                    ignore_invalid += 1
                elif ignore:
                    ignore_nonzero += 1

                kind, valid = segmentation_kind(ann.get("segmentation"))
                segmentation_counts[kind] += 1
                if not valid:
                    invalid_segmentation += 1

            annotation_ids_by_split[split] = annotation_ids
            empty_images = sum(1 for iid in image_ids if image_annotation_counts[iid] == 0)

            if orphan_annotations:
                blockers.append(f"{split}: orphan annotations ({orphan_annotations})")
            if unknown_categories:
                blockers.append(f"{split}: annotations use unknown/unused categories ({unknown_categories})")
            if invalid_bbox:
                blockers.append(f"{split}: invalid annotation IDs/boxes ({invalid_bbox})")
            if out_of_bounds_bbox:
                blockers.append(f"{split}: out-of-bounds boxes ({out_of_bounds_bbox})")
            if missing_area:
                blockers.append(f"{split}: annotations missing area ({missing_area})")
            if invalid_area:
                blockers.append(f"{split}: annotations with invalid area ({invalid_area})")
            if crowd_nonzero or crowd_invalid:
                blockers.append(f"{split}: crowd policy unresolved (nonzero={crowd_nonzero}, invalid={crowd_invalid})")
            if ignore_nonzero or ignore_invalid:
                blockers.append(f"{split}: ignore policy unresolved (nonzero={ignore_nonzero}, invalid={ignore_invalid})")
            if invalid_segmentation:
                blockers.append(f"{split}: malformed segmentation values ({invalid_segmentation})")

            expected_class_ids = set(EXPECTED_CATEGORIES) - {0}
            missing_classes = sorted(expected_class_ids - set(class_counts))
            if missing_classes:
                blockers.append(f"{split}: missing one or more used classes")

            split_members = {
                name for name in members
                if name.startswith(f"{split}/") and not name.endswith("/")
                and name != annotation_path
            }
            referenced_members = {f"{split}/{name}" for name in filenames if safe_member_name(name)}
            unreferenced_members = len(split_members - referenced_members)
            if unreferenced_members:
                blockers.append(f"{split}: unreferenced archive image/file members ({unreferenced_members})")

            if bbox_area_mismatch:
                warnings.append(f"{split}: {bbox_area_mismatch} annotation area values differ from bbox area by >1%; inspect COCO area semantics before size-stratified AP.")
            if segmentation_counts["missing"] or segmentation_counts["empty"]:
                warnings.append(f"{split}: segmentation is absent/empty for some annotations; bbox AP may proceed only under an explicitly bbox-only policy.")

            split_reports[split] = {
                "images": len(images),
                "annotations": len(annotations),
                "coco_json_sha256": coco_sha,
                "image_ids_unique_within_split": len(image_ids) == len(images),
                "annotation_ids_unique_within_split": len(annotation_ids) == len(annotations),
                "decoded_images": decoded_images,
                "test_image_bytes_read": False if split == "test" else None,
                "missing_image_members": missing_files,
                "image_decode_errors": decode_errors,
                "bad_image_metadata_or_dimensions": bad_image_metadata,
                "unreferenced_archive_members": unreferenced_members,
                "empty_images": empty_images,
                "class_annotation_counts": {EXPECTED_CATEGORIES[cid]: class_counts[cid] for cid in sorted(USED_CATEGORY_IDS)},
                "missing_used_classes": missing_classes,
                "invalid_boxes_or_annotation_ids": invalid_bbox,
                "out_of_bounds_boxes": out_of_bounds_bbox,
                "orphan_annotations": orphan_annotations,
                "unknown_or_unused_category_annotations": unknown_categories,
                "area_missing": missing_area,
                "area_invalid": invalid_area,
                "area_vs_bbox_area_mismatch_gt_1pct": bbox_area_mismatch,
                "iscrowd_nonzero": crowd_nonzero,
                "iscrowd_invalid": crowd_invalid,
                "ignore_nonzero": ignore_nonzero,
                "ignore_invalid": ignore_invalid,
                "segmentation_field_counts": dict(segmentation_counts),
                "segmentation_invalid": invalid_segmentation,
            }

    image_id_union = set().union(*image_ids_by_split.values()) if image_ids_by_split else set()
    annotation_id_union = set().union(*annotation_ids_by_split.values()) if annotation_ids_by_split else set()
    total_scoped_image_ids = sum(len(v) for v in image_ids_by_split.values())
    total_scoped_annotation_ids = sum(len(v) for v in annotation_ids_by_split.values())
    cross_split_image_id_reuse = total_scoped_image_ids - len(image_id_union)
    cross_split_annotation_id_reuse = total_scoped_annotation_ids - len(annotation_id_union)

    if len(category_maps) == 3 and not (category_maps["train"] == category_maps["valid"] == category_maps["test"]):
        blockers.append("category maps differ across splits")

    if cross_split_image_id_reuse:
        warnings.append("COCO image IDs are reused across split JSONs; keep evaluation split-wise or namespace IDs before combining splits.")
    if cross_split_annotation_id_reuse:
        warnings.append("COCO annotation IDs are reused across split JSONs; keep annotation namespaces split-wise.")

    return {
        "status": "STRUCTURAL_PREFLIGHT_PASS_NOT_E2_PASS" if not blockers else "STRUCTURAL_PREFLIGHT_COMPLETED_WITH_BLOCKERS",
        "scope": "Actual V4.4 COCO structural preflight only; no detector load, training, inference, threshold selection, or Test-image access.",
        "archive_name": archive_path.name,
        "expected_v44_counts": expected_counts,
        "splits": split_reports,
        "cross_split_id_reuse": {
            "scoped_image_ids": total_scoped_image_ids,
            "distinct_image_ids_across_splits": len(image_id_union),
            "reused_image_id_count": cross_split_image_id_reuse,
            "scoped_annotation_ids": total_scoped_annotation_ids,
            "distinct_annotation_ids_across_splits": len(annotation_id_union),
            "reused_annotation_id_count": cross_split_annotation_id_reuse,
            "evaluation_rule": "split-wise COCO evaluation unless IDs are explicitly namespaced",
        },
        "test_image_bytes_read": False,
        "blockers": sorted(set(blockers)),
        "warnings": sorted(set(warnings)),
        "limitations": [
            "A structural pass is not an E2 pass and does not validate native model adapters, native head class order, model outputs, GPU/runtime, or resource controls.",
            "No Test image bytes were opened; Test COCO annotation metadata and archive member names were inspected only.",
            "Area-versus-bbox-area differences are reported for review and are not automatically rewritten.",
        ],
    }


def self_test() -> dict[str, Any]:
    """Small deterministic fixture test for parser and split-isolation behavior."""
    from PIL import Image
    from io import BytesIO

    cats = [{"id": k, "name": v} for k, v in EXPECTED_CATEGORIES.items()]
    counts = {s: {"images": 1, "annotations": 17} for s in SPLITS}
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "fixture.zip"
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for split in SPLITS:
                anns = []
                for cid in sorted(USED_CATEGORY_IDS):
                    anns.append({
                        "id": cid, "image_id": 1, "category_id": cid,
                        "bbox": [10.0, 10.0, 10.0, 10.0], "area": 100.0,
                        "iscrowd": 0, "ignore": 0, "segmentation": [],
                    })
                doc = {
                    "images": [{"id": 1, "file_name": "fixture.jpg", "width": 640, "height": 640}],
                    "annotations": anns,
                    "categories": cats,
                }
                zf.writestr(f"{split}/_annotations.coco.json", json.dumps(doc, separators=(",", ":")))
                if split != "test":
                    image_buffer = BytesIO()
                    Image.new("RGB", (640, 640)).save(image_buffer, format="JPEG")
                    zf.writestr(f"{split}/fixture.jpg", image_buffer.getvalue())
                else:
                    # Member exists, but the test image bytes are intentionally not written/read.
                    zf.writestr(f"{split}/fixture.jpg", b"TEST_BYTES_MUST_NOT_BE_OPENED")
        report = audit_archive(path, expected_counts=counts, expected_hashes={})
        assert report["status"] == "STRUCTURAL_PREFLIGHT_PASS_NOT_E2_PASS", report["blockers"]
        assert report["test_image_bytes_read"] is False
        assert report["cross_split_id_reuse"]["reused_image_id_count"] == 2
        assert report["splits"]["train"]["decoded_images"] == 1
        assert report["splits"]["valid"]["decoded_images"] == 1
        assert report["splits"]["test"]["decoded_images"] == 0
        return {"status": "PASS", "checks": 6, "test_image_bytes_read": False}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--zip", dest="archive", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        print(json.dumps(self_test(), indent=2))
        return 0

    if not args.archive or not args.out:
        parser.error("--zip and --out are required unless --self-test is used")

    try:
        report = audit_archive(args.archive)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "blockers": len(report["blockers"]), "warnings": len(report["warnings"])}))
        return 0
    except Exception as exc:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        failure = {
            "status": "STRUCTURAL_PREFLIGHT_EXECUTION_FAILED",
            "error_type": type(exc).__name__,
            "error": str(exc)[:1000],
            "scope": "No training or inference.",
        }
        args.out.write_text(json.dumps(failure, indent=2) + "\n", encoding="utf-8")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
