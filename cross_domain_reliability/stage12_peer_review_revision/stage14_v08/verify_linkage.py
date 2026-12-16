"""Verify frozen data and compare all transfer-negative records against test labels.

Run in a full project checkout. Outputs contain no image names or individual
records. The check does not recalculate a model's detection decisions.
"""
import argparse
import csv
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cpu_preflight import CLASSES, SPECS, require, sha, verify_data

YAML_SHA = "49287ae34f9d17be5b88f209f28646665cfac25c881a21bab1d392dfcffd65b6"
SEEDS = (17, 42, 2026)
DOMAIN = {"Y-PPE-h9-v2": "C_to_Y", "Construction-PPE-h9-v2": "Y_to_C"}


def expected_objects(root):
    expected = {}
    for dataset in SPECS:
        source = root / dataset
        require(sha(source / "data.yaml") == YAML_SHA, "Data configuration differs")
        rows = (source / "manifest.jsonl").read_text().splitlines()
        for row in map(json.loads, rows):
            if row["split"] != "test":
                continue
            lab = source / "labels" / "test" / row["label"]
            for index, line in enumerate(lab.read_text().splitlines()):
                cls, _, _, width, height = line.split()
                category = CLASSES[int(cls)]
                if category not in CLASSES[6:]:
                    continue
                area = float(width) * float(height)
                size = "small" if area < 0.01 else ("medium" if area < 0.10 else "large")
                key = (DOMAIN[dataset], row["image"], category, index)
                require(key not in expected, "Duplicate ground-truth key")
                expected[key] = (area, size)
    return expected


def flag(text):
    require(text in ("True", "False", "1", "0"), "Invalid binary flag")
    return text in ("True", "1")


def check(root, records, out):
    out.mkdir(parents=True, exist_ok=False)
    verify_data(root, out)
    expected = expected_objects(root)
    seen = set()
    counts, misses, images = Counter(), Counter(), set()
    with records.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            key = (row["direction"], Path(row["image"]).name, row["class"], int(row["gt_index"]))
            require(key in expected and key not in seen, "Unknown or repeated test object")
            seen.add(key)
            area, size = expected[key]
            require(math.isclose(area, float(row["area_fraction"]), rel_tol=0, abs_tol=1e-12),
                    "Box area mismatch")
            require(size == row["size_bin"], "Incorrect size stratum")
            detected = [flag(row[f"detected_seed_{seed}"]) for seed in SEEDS]
            missed = flag(row["consensus_fn"])
            require(missed == (not any(detected)), "Inconsistent consensus flags")
            group = (key[0], key[2])
            images.add((group, key[1]))
            counts[group] += 1
            misses[group] += int(missed)
    require(seen == set(expected) and len(seen) == 235, "Incomplete transfer records")
    groups = [dict(direction=k[0], category=k[1], objects=counts[k],
                   positive_images=sum(g == k for g, image in images),
                   consensus_missed=misses[k]) for k in sorted(counts)]
    report = dict(status="PASS_FROZEN_LABEL_LINKAGE", matched_objects=len(seen),
                  unmatched_objects=0, area_abs_tolerance=1e-12, groups=groups,
                  consensus_missed=sum(misses.values()), predictions_regenerated=False,
                  training_started=False, human_annotation_validation_performed_here=False)
    (out / "linkage.json").write_text(json.dumps(report, indent=2) + "\n")
    print("Verified", len(seen), "label links with", report["consensus_missed"], "archived misses")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("frozen_root", type=Path)
    p.add_argument("consensus_csv", type=Path)
    p.add_argument("new_output", type=Path)
    a = p.parse_args()
    check(a.frozen_root, a.consensus_csv, a.new_output)
