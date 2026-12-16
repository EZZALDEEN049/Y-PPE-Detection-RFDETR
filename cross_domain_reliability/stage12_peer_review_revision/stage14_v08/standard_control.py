"""Prospective YOLO11m training control. Planning never launches a training job.

Use a private, writable copy of the frozen bundle and a dedicated output area.
The original stage5 baseline code, checkpoints and results are left in place.
"""
import argparse
import csv
from datetime import datetime, timezone
from importlib import metadata
import json
from pathlib import Path
import platform
import random
import sys
from tempfile import TemporaryDirectory

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cpu_preflight import SPECS, require, sha, verify_data

SEEDS = (17, 42, 2026)
DATASETS = {"Y": "Y-PPE-h9-v2", "C": "Construction-PPE-h9-v2"}
ARM = "stage14_default_detection_augmentation"
ULTRA = "8.4.156"
YAML_SHA = "49287ae34f9d17be5b88f209f28646665cfac25c881a21bab1d392dfcffd65b6"
FIXED = dict(epochs=100, imgsz=640, batch=8, device="0", workers=2,
             deterministic=True, pretrained=True, amp=True, patience=0,
             val=True, optimizer="auto", name="train", exist_ok=False,
             save=True, save_period=10, plots=True, cache=False)
# Omit the 15 zero/empty overrides from the baseline. Do not set augment=True.
TRANSFORMS = ("hsv_h", "hsv_s", "hsv_v", "degrees", "translate", "scale", "shear",
              "perspective", "flipud", "fliplr", "bgr", "mosaic", "mixup", "cutmix",
              "augmentations")


def clock():
    return datetime.now(timezone.utc).isoformat()


def dump(path, data):
    with path.open("x", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
        file.write("\n")


def run_name(domain, seed):
    return f"{domain}_YOLO_s{seed}"


def plan():
    return dict(arm=ARM, planned_only=True, training_started=False,
                framework_version=ULTRA, fixed=FIXED,
                inherit_detection_defaults=list(TRANSFORMS),
                cells=[dict(train=d, seed=s, id=run_name(d, s),
                            evaluate_later=["Y", "C"]) for d in DATASETS for s in SEEDS])


def verify_inputs(root):
    with TemporaryDirectory() as folder:
        verify_data(root, Path(folder))
    for name in DATASETS.values():
        require(sha(root / name / "data.yaml") == YAML_SHA, "YAML digest mismatch")


def readiness(weights):
    versions = {}
    for lib in ["ultralytics", "torch", "torchvision", "numpy", "albumentations", "PyYAML"]:
        try:
            versions[lib] = metadata.version(lib)
        except metadata.PackageNotFoundError:
            versions[lib] = None
    gpu, vram, cuda = None, 0, None
    if versions["torch"]:
        import torch
        cuda = torch.version.cuda
        if torch.cuda.is_available():
            gpu = torch.cuda.get_device_name(0)
            vram = torch.cuda.get_device_properties(0).total_memory / (1024**3)
    metrics = {"python": platform.python_version(), "versions": versions,
               "gpu": gpu, "vram_gib": vram, "cuda_runtime": cuda,
               "weights_sha256": sha(weights) if weights and weights.is_file() else None}
    conditions = {"pinned_framework": versions["ultralytics"] == ULTRA,
                  "torch_environment": bool(versions["torch"] and versions["torchvision"]),
                  "original_gpu_capacity": vram >= 14.0,
                  "local_initial_weights": bool(weights and weights.name == "yolo11m.pt"
                                                and weights.is_file() and weights.stat().st_size)}
    metrics.update(checks=conditions, basic_requirements_met=all(conditions.values()))
    return metrics


def finished(run, domain, seed):
    name, dataset = run_name(domain, seed), DATASETS[domain]
    meta = json.loads((run / "run_manifest_post.json").read_text())
    require(meta["status"] == "training_completed" and meta["arm"] == ARM and
            meta["run_id"] == name and meta["seed"] == seed and meta["dataset"] == dataset and
            meta["dataset_fingerprint_sha256"] == SPECS[dataset][0] and
            meta["test_evaluation_performed"] is False and meta["epochs"] == 100,
            "Run metadata mismatch")
    require(sha(run / "train/weights/last.pt") == meta["final_sha256"], "Checkpoint changed")
    for name in ("args.yaml", "results.csv"):
        require(sha(run / "train" / name) == meta["records"][name], "Run record changed")
    return meta


def audit_completion(run, seed):
    cfg = yaml.safe_load((run / "train/args.yaml").read_text())
    for key in ("epochs", "imgsz", "batch", "workers", "patience", "amp", "deterministic"):
        require(cfg.get(key) == FIXED[key], f"Changed training setting {key}")
    require(cfg["seed"] == seed, "Unexpected seed")
    require(any(float(cfg.get(key, 0) or 0) > 0 for key in TRANSFORMS[:-1]),
            "No nonzero numeric detection augmentation settings were recorded")
    with (run / "train/results.csv").open(encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = [x.strip() for x in next(reader)]
        epochs = [int(row[header.index("epoch")]) for row in reader if row]
        require(epochs == list(range(1, 101)), "Missing, duplicated or incomplete epoch history")
    model = run / "train/weights/last.pt"
    require(model.is_file() and model.stat().st_size > 0, "No final checkpoint")
    return dict(final_sha256=sha(model), recorded_transform_settings={k: cfg.get(k) for k in TRANSFORMS},
                records={x: sha(run / "train" / x) for x in ("args.yaml", "results.csv")})


def train_one(a, env):
    require(env["basic_requirements_met"], "Runtime, GPU or initial weights unavailable")
    import numpy as np
    import torch
    from ultralytics import YOLO

    dataset = DATASETS[a.domain]
    src = a.data.resolve() / dataset
    name = run_name(a.domain, a.seed)
    out = a.out.resolve() / ARM
    require(not out.is_relative_to(a.data.resolve()), "Keep results outside the datasets")
    for d in DATASETS:
        for s in SEEDS:
            existing = out / run_name(d, s)
            if (existing / "run_manifest_post.json").is_file():
                old = finished(existing, d, s)
                require(old["environment"] == env, "Environment or initialization differs across controls")
    run = out / name
    run.mkdir(exist_ok=False, parents=True)
    runtime = run / "data_runtime_absolute.yaml"
    cfg = yaml.safe_load((src / "data.yaml").read_text())
    cfg["path"] = str(src)
    runtime.write_text(yaml.safe_dump(cfg, sort_keys=False))
    pre = dict(arm=ARM, status="training_started", run_id=name, dataset=dataset,
               dataset_fingerprint_sha256=SPECS[dataset][0], model="YOLO11m", seed=a.seed,
               epochs=100, resolution=640, batch_size=8, workers=2, environment=env,
               primary_checkpoint_policy="final_epoch", test_evaluation_performed=False,
               start_utc=clock(), script_sha256=sha(Path(__file__)), fixed=FIXED)
    dump(run / "run_manifest_pre.json", pre)
    random.seed(a.seed)
    np.random.seed(a.seed)
    torch.manual_seed(a.seed)
    torch.cuda.manual_seed_all(a.seed)
    try:
        model = YOLO(str(a.weights.resolve()))
        model.train(data=str(runtime), project=str(run), seed=a.seed, **FIXED)
        result = audit_completion(run, a.seed)
        require(sha(a.weights) == env["weights_sha256"], "Initialization changed during the run")
        dump(run / "run_manifest_post.json",
             {**pre, **result, "status": "training_completed", "end_utc": clock()})
    except BaseException as exc:
        dump(run / "incomplete.json", {"status": "incomplete", "end_utc": clock(),
                                      "error_type": type(exc).__name__})
        raise


def status(out):
    data, environments = {}, []
    for d in DATASETS:
        for seed in SEEDS:
            key = run_name(d, seed)
            root = out / ARM / key
            if not root.exists():
                data[key] = "not_started"
            elif not (root / "run_manifest_post.json").is_file():
                data[key] = "incomplete"
            else:
                record = finished(root, d, seed)
                environments.append(record["environment"])
                data[key] = "recorded_complete"
    consistent = len(environments) == 6 and all(m == environments[0] for m in environments)
    return dict(arm=ARM, runs=data, six_records_consistent=consistent,
                automatic_evaluation=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    actions = ap.add_subparsers(dest="mode", required=True)
    actions.add_parser("plan")
    actions.add_parser("status").add_argument("--out", required=True, type=Path)
    for mode in ["preflight", "train-one"]:
        p = actions.add_parser(mode)
        p.add_argument("--data", type=Path, required=True, help="Parent of the two h9-v2 folders")
        p.add_argument("--weights", type=Path, required=(mode == "train-one"))
        if mode == "train-one":
            p.add_argument("--out", type=Path, required=True)
            p.add_argument("--domain", choices=list(DATASETS), required=True)
            p.add_argument("--seed", choices=SEEDS, type=int, required=True)
    a = ap.parse_args()
    if a.mode == "plan":
        print(json.dumps(plan(), indent=2))
    elif a.mode == "status":
        print(json.dumps(status(a.out), indent=2))
    else:
        verify_inputs(a.data)
        env = readiness(a.weights)
        print(json.dumps(env, indent=2))
        if a.mode == "train-one":
            train_one(a, env)
        elif not env["basic_requirements_met"]:
            raise SystemExit(2)


if __name__ == "__main__":
    main()
