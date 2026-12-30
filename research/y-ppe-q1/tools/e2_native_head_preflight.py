#!/usr/bin/env python3
"""Architecture-only native class-head audit for YOLO11m and RF-DETR Small.

Reads only Train/Validation COCO annotation metadata. Builds both architectures
with random initialization, no checkpoint downloads, no dataset image access,
no forward pass, no training, no inference, and no Test access.
"""
from __future__ import annotations

import argparse
import gc
import json
import traceback
import zipfile
from pathlib import Path
from typing import Any

EXPECTED_NAMES = [
    "Animal", "Child", "Face Masks", "Gloves", "Goggles", "Hard Hat",
    "No Face Mask", "No Gloves", "No Hard Hat", "No Safety Attire",
    "No Safety Boots", "No Safety Vest", "Pants", "Persons",
    "Safety Boots", "Safety Vests", "Soft Hat",
]


def read_frozen_categories(archive: Path) -> dict[str, Any]:
    with zipfile.ZipFile(archive, "r") as zf:
        docs = {}
        for split in ("train", "valid"):
            raw = zf.read(f"{split}/_annotations.coco.json")
            docs[split] = json.loads(raw)

    maps = {}
    for split, doc in docs.items():
        categories = sorted(doc["categories"], key=lambda x: int(x["id"]))
        cat_map = {int(c["id"]): str(c["name"]) for c in categories}
        if cat_map.get(0) != "objects":
            raise ValueError(f"{split}: expected legacy category 0 'objects' is absent or renamed")
        if sorted(int(a["category_id"]) for a in doc["annotations"] if int(a["category_id"]) == 0):
            raise ValueError(f"{split}: unused category ID 0 is referenced by an annotation")
        used = {k: v for k, v in cat_map.items() if k != 0}
        if list(used.keys()) != list(range(1, 18)):
            raise ValueError(f"{split}: expected used COCO category IDs 1..17")
        names = [used[k] for k in range(1, 18)]
        if names != EXPECTED_NAMES:
            raise ValueError(f"{split}: category name order differs from the frozen 17-class taxonomy")
        maps[split] = {"category_map": cat_map, "names": names}

    if maps["train"]["category_map"] != maps["valid"]["category_map"]:
        raise ValueError("Train and Validation category maps differ")

    return {
        "category_map": maps["train"]["category_map"],
        "class_names": maps["train"]["names"],
        "source": "V4.4 Train/Validation COCO metadata only",
        "test_split_accessed": False,
    }


def audit_yolo_head(names: list[str]) -> dict[str, Any]:
    import ultralytics
    from ultralytics.nn.tasks import parse_model, yaml_model_load

    model_yaml = Path(ultralytics.__file__).parent / "cfg" / "models" / "11" / "yolo11m.yaml"
    cfg = yaml_model_load(str(model_yaml))
    if cfg.get("scale") != "m":
        raise ValueError(f"Expected YOLO11m scale 'm', got {cfg.get('scale')!r}")
    cfg["nc"] = len(names)
    modules, _save = parse_model(cfg, ch=3, verbose=False)
    head = modules[-1]
    head_nc = int(getattr(head, "nc", -1))
    if head_nc != len(names):
        raise ValueError(f"YOLO11m Detect head has nc={head_nc}; expected {len(names)}")
    names_map = {i: name for i, name in enumerate(names)}
    if list(names_map.values()) != names or len(names_map) != head_nc:
        raise ValueError("YOLO11m output-index to class-name mapping is not a bijection")
    return {
        "package_version": __import__("importlib.metadata", fromlist=["version"]).version("ultralytics"),
        "architecture_yaml": "yolo11m.yaml (resolved from packaged yolo11.yaml with scale=m)",
        "architecture_scale": cfg.get("scale"),
        "head_type": type(head).__name__,
        "head_class_outputs": head_nc,
        "output_index_to_class_name": {str(k): v for k, v in names_map.items()},
        "parameters_built": int(sum(p.numel() for p in modules.parameters())),
        "weights_loaded": False,
        "forward_pass_invoked": False,
        "training_invoked": False,
        "inference_invoked": False,
    }


def audit_rfdetr_head(names: list[str]) -> dict[str, Any]:
    import torch
    import torchvision
    from rfdetr.config import RFDETRSmallConfig, TrainConfig
    from rfdetr.models import ModelDefaults
    from rfdetr.models.lwdetr import build_model_from_config

    if not callable(getattr(torch.jit, "script", None)):
        raise RuntimeError(f"RF-DETR 1.10.1 requires torch.jit.script; torch={torch.__version__}")

    # The Small model uses patch_size=16. Its DINOv2 constructor therefore
    # disables loading of upstream DINOv2 weights. build_model_from_config
    # builds only the architecture and does not call RFDETR's checkpoint
    # downloader or checkpoint loader.
    model_config = RFDETRSmallConfig(
        num_classes=len(names),
        resolution=640,
        pretrain_weights=None,
    )
    train_config = TrainConfig(
        dataset_dir=".",
        output_dir="e2-head-architecture-only",
        epochs=1,
        batch_size=1,
        num_workers=0,
        run_test=False,
        multi_scale=False,
        expanded_scales=False,
        aug_config={},
        scale_jitter=False,
        use_ema=False,
    )
    defaults = ModelDefaults(
        force_no_pretrain=True,
        pretrained_encoder=None,
        pretrained_distiller=None,
    )
    model = build_model_from_config(model_config, train_config, defaults=defaults)

    class_embed = getattr(model, "class_embed", None)
    if class_embed is None:
        raise ValueError("RF-DETR model does not expose the expected class_embed layer")
    out_features = int(class_embed.out_features)
    # RF-DETR's builder defines num_classes as foreground classes and adds
    # one final no-object/background logit to the classification head.
    expected_outputs = len(names) + 1
    if out_features != expected_outputs:
        raise ValueError(
            f"RF-DETR class_embed has {out_features} outputs; expected {expected_outputs} "
            f"({len(names)} foreground classes + no-object)"
        )

    encoder_heads = getattr(model.transformer, "enc_out_class_embed", None)
    encoder_outputs: list[int] = []
    if getattr(model, "two_stage", False):
        if encoder_heads is None or len(encoder_heads) == 0:
            raise ValueError("RF-DETR two-stage model is missing encoder classification heads")
        encoder_outputs = [int(head.out_features) for head in encoder_heads]
        if any(v != expected_outputs for v in encoder_outputs):
            raise ValueError(f"RF-DETR encoder class heads have inconsistent output sizes: {encoder_outputs}")

    result = {
        "package_version": __import__("importlib.metadata", fromlist=["version"]).version("rfdetr"),
        "torch_version": torch.__version__,
        "torchvision_version": torchvision.__version__,
        "model_variant": "RF-DETR Small",
        "model_config_num_foreground_classes": int(model_config.num_classes),
        "class_embed_outputs_including_no_object": out_features,
        "no_object_output_index": len(names),
        "encoder_class_head_outputs": encoder_outputs,
        "two_stage": bool(getattr(model, "two_stage", False)),
        "output_index_to_class_name": {str(i): name for i, name in enumerate(names)},
        "weights_loaded": False,
        "pretrain_weights_config": None,
        "pretrained_encoder": None,
        "force_no_pretrain": True,
        "forward_pass_invoked": False,
        "training_invoked": False,
        "inference_invoked": False,
    }
    del model
    gc.collect()
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--zip", dest="archive", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    report: dict[str, Any] = {
        "status": "INCOMPLETE",
        "scope": "Architecture-only native head audit; no model weights, forward pass, training, inference, dataset image access, or Test split access.",
        "test_split_accessed": False,
        "dataset_image_bytes_read": False,
        "model_weights_loaded": False,
        "training_invoked": False,
        "inference_invoked": False,
        "forward_pass_invoked": False,
        "blockers": [],
    }
    try:
        frozen = read_frozen_categories(args.archive)
        report["frozen_taxonomy"] = frozen
        report["ultralytics_yolo11m"] = audit_yolo_head(frozen["class_names"])
        report["rfdetr_small"] = audit_rfdetr_head(frozen["class_names"])
        report["status"] = "NATIVE_HEADS_PASS_NOT_E2_PASS"
        report["limitations"] = [
            "This verifies architecture output dimensions and the index-to-name contract, not learned semantic class discrimination.",
            "No checkpoint or pretrained encoder weights were loaded; RF-DETR architecture was initialized without pretrained weights.",
            "No model forward pass was executed; Ultralytics parse_model builds modules without stride-probe forward.",
            "No dataset image bytes, Test annotations, or Test images were accessed.",
            "This does not validate real prediction post-processing, common AP/FNR/FPPI scoring, GPU runtime, or resource controls.",
        ]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "yolo_head_nc": report["ultralytics_yolo11m"]["head_class_outputs"], "rfdetr_head_outputs": report["rfdetr_small"]["class_embed_outputs_including_no_object"]}))
        return 0
    except Exception as exc:
        report["status"] = "NATIVE_HEAD_PREFLIGHT_FAILED"
        report["error_type"] = type(exc).__name__
        report["error"] = str(exc)[:2000]
        report["traceback"] = traceback.format_exc()[-8000:]
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "error_type": report["error_type"], "error": report["error"]}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
