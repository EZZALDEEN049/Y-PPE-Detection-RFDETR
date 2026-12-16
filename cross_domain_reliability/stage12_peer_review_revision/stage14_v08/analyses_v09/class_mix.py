"""Class-mixture standardization of three negative-state recalls and paired AP gaps.
Run with python class_mix.py DIR OUT. DIR contains the two 12-cell tables and
stage7_class_instance_counts.csv. All derived files contain aggregate results.
"""
import csv
import math
import sys
from itertools import product
from pathlib import Path
from statistics import mean

CLASSES = ("no_helmet", "no_gloves", "no_boots")
SEEDS = (17, 42, 2026)
TEST = {"Y-PPE-h9-v2": "Y", "Construction-PPE-h9-v2": "C"}


def read(root, filename):
    with (root / filename).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def cells(root, filename):
    rows = read(root, filename)
    data = {(r["train_domain"], r["test_domain"], int(r["seed"])): r for r in rows}
    if len(rows) != 12 or set(data) != set(product("YC", "YC", SEEDS)):
        raise ValueError("Incomplete or repeated evaluation cells")
    if not all(0 <= float(r["map50_95"]) <= 1 for r in rows):
        raise ValueError("Invalid AP")
    return data


def write(out, name, header, data):
    with (out / name).open("w", encoding="utf-8", newline="") as file:
        w = csv.writer(file, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)


def summarize(root, out):
    support = read(root, "stage7_class_instance_counts.csv")
    n = {(TEST[r["dataset"]], r["class"]): int(r["instances"]) for r in support
         if r["split"] == "test" and r["class"] in CLASSES}
    counts = {d: [n[d, c] for c in CLASSES] for d in "YC"}
    if counts != {"Y": [14, 88, 30], "C": [37, 51, 15]}:
        raise ValueError("Unexpected test support")
    share = {d: [i / sum(counts[d]) for i in counts[d]] for d in "YC"}
    weights = [mean(x) for x in zip(share["Y"], share["C"])]
    last = cells(root, "stage6_12cell_summary.csv")
    best = cells(root, "stage11d_best_12cell_summary.csv")
    table, gaps = [], []
    for train, away in (("Y", "C"), ("C", "Y")):
        mix, ap = [], []
        for seed in SEEDS:
            rates = {}
            for test in (train, away):
                row = last[train, test, seed]
                rec = [1 - int(row[c + "_fn"]) / n[test, c] for c in CLASSES]
                for name, val in zip(CLASSES, rec):
                    if not 0 <= val <= 1 or not math.isclose(val, float(row[name + "_recall"]), abs_tol=1e-12):
                        raise ValueError("Mismatch between counts and reported recall")
                rates[test] = rec
            raw = sum(a * b for a,b in zip(share[train], rates[train])) - sum(
                a * b for a,b in zip(share[away], rates[away]))
            adjusted = sum(w * (a-b) for w,a,b in zip(weights, rates[train], rates[away]))
            composition = sum((x-y)*(a+b)/2 for x,y,a,b in zip(
                share[train], share[away], rates[train], rates[away]))
            if not math.isclose(raw, adjusted + composition, abs_tol=1e-12):
                raise ValueError("Symmetric decomposition failed")
            mix.append([raw, adjusted, composition])
            first, second = [float(z[train, train, seed]["map50_95"]) -
                             float(z[train, away, seed]["map50_95"]) for z in (last, best)]
            ap.append([first, second, second-first])
        for series, target in [(mix, table), (ap, gaps)]:
            avg = [mean(col) for col in zip(*series)]
            for tag, vals in zip([*SEEDS, "Mean"], [*series, avg]):
                target.append([train, tag] + [f"{val:.5f}" for val in vals])
    out.mkdir(parents=True, exist_ok=True)
    write(out, "Table_S12.csv", ["Train", "Seed", "Observed gap", "Common-mix gap", "Mix component"], table)
    write(out, "Table_S13.csv", ["Train", "Seed", "last.pt gap", "best.pt gap", "Change"], gaps)


if __name__ == "__main__":
    summarize(Path(sys.argv[1]), Path(sys.argv[2]))
