"""Generate four aggregate tables from existing records. No model inference.

Usage: python Additional_analyses.py INPUT_DIRECTORY OUTPUT_DIRECTORY
The output directory should be distinct from the raw input directory.
"""
from itertools import product
from pathlib import Path
import argparse

import pandas as pd
from scipy.stats import binomtest

SEEDS = [17, 42, 2026]
DIRECTIONS = ["Y_to_C", "C_to_Y"]
CLASSES = ["no_helmet", "no_gloves", "no_boots"]
SIZES = ["small", "medium", "large"]


def range_text(values):
    return f"{values.min():.4f}–{values.max():.4f}"


def miss_count(records):
    return f"{records.consensus_fn.sum()}/{len(records)}" if len(records) else "—"


def group_summaries(root):
    data = pd.read_csv(root / "stage7_consensus_fn_records.csv")
    flags = [f"detected_seed_{seed}" for seed in SEEDS]
    keys = ["direction", "image", "class", "gt_index"]
    if len(data) != 235 or data.duplicated(keys).any() or data[keys].isna().any().any():
        raise ValueError("Expected 235 unique ground-truth object keys")
    if not (data.direction.isin(DIRECTIONS) & data["class"].isin(CLASSES)
            & data.size_bin.isin(SIZES)).all():
        raise ValueError("Unknown group label")
    if not data[flags + ["consensus_fn"]].isin([0, 1]).all().all():
        raise ValueError("Expected binary detection and miss flags")
    data["hits"] = data[flags].sum(axis=1)
    if not (data.hits.eq(0) == data.consensus_fn).all():
        raise ValueError("Consensus flags do not agree with the three observed detections")
    complete, strata, ranges = [], [], []
    for direction, category in product(DIRECTIONS, CLASSES):
        part = data[(data.direction == direction) & (data["class"] == category)]
        group = [direction.replace("_to_", "→"), category]
        images = part.groupby("image").agg(
            objects=("gt_index", "size"), misses=("consensus_fn", "sum"), hits=("hits", "sum")
        )
        m = len(images)
        if m < 2:
            raise ValueError("At least two positive images are required in each group")
        q = int((images.objects == images.misses).sum())
        low, high = binomtest(q, m).proportion_ci(0.95, method="exact")
        complete.append(group + [len(part), m, q, f"{q/m:.3f}", f"{low:.3f}–{high:.3f}"])
        strata.append(group + [miss_count(part[part.size_bin == s]) for s in SIZES] + [miss_count(part)])
        # Each row omits all objects from one positive image, including all seed flags.
        retained = images.sum() - images
        ranges.append(group + [m, range_text(retained.misses / retained.objects),
                               range_text(retained.hits / (len(SEEDS) * retained.objects))])
    return complete, strata, ranges


def fixed_test(root):
    results = []
    for name, checkpoint in [("stage6_12cell_summary.csv", "last.pt"),
                             ("stage11d_best_12cell_summary.csv", "best.pt")]:
        frame = pd.read_csv(root / name)
        keys = ["train_domain", "test_domain", "seed"]
        observed = set(frame[keys].itertuples(index=False, name=None))
        expected = set(product("YC", "YC", SEEDS))
        if len(frame) != 12 or observed != expected or not frame.map50_95.between(0, 1).all():
            raise ValueError(f"Check the archived 12-cell grid in {name}")
        for target, other in [("Y", "C"), ("C", "Y")]:
            grid = frame[frame.test_domain == target].pivot(
                index="seed", columns="train_domain", values="map50_95"
            ).loc[SEEDS]
            # Same held-out domain, same seed, different training sources.
            diff = grid[target] - grid[other]
            results.append([target, checkpoint] + [f"{n:.5f}" for n in [*diff, diff.mean()]])
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("Choose a separate output directory")
    complete, strata, ranges = group_summaries(args.input)
    headings = ["Train→Test", "Class"]
    tables = {
        "Table_10": (complete, headings + ["Objects", "Positive images (m)", "Complete failures (q)",
                                         "q/m", "95% exact CI"]),
        "Table_S9": (strata, headings + ["Small", "Medium", "Large", "All sizes"]),
        "Table_S10": (ranges, headings + ["Images", "Consensus miss fraction", "Mean detection fraction"]),
        "Table_S11": (fixed_test(args.input), ["Fixed test set", "Checkpoint", "Seed 17",
                                             "Seed 42", "Seed 2026", "Mean"]),
    }
    args.output.mkdir(parents=True, exist_ok=True)
    for name, (rows, header) in tables.items():
        pd.DataFrame(rows, columns=header).to_csv(args.output / f"{name}.csv", index=False, lineterminator="\n")


if __name__ == "__main__":
    main()
