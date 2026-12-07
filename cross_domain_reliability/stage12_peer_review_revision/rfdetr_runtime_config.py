#!/usr/bin/env python3
"""Stage 12D.1a: execute pinned config validators on CPU and locate implementation call sites.
No model construction, weights download, dataset access, optimizer steps, or test inference.
"""
import argparse, ast, hashlib, importlib.metadata as md, inspect, json, tempfile
from pathlib import Path

PIN="1.10.1"
WHEEL_SHA="96fa7a8ecbcaeea5f5150ff0b503699d2d4d75a32a87eeabfc0ab90485076a52"
TRAIN=dict(epochs=100,batch_size=1,grad_accum_steps=16,num_workers=2,seed=17,
    multi_scale=False,expanded_scales=False,scale_jitter=False,aug_config={},
    early_stopping=False,use_ema=True,amp_dtype="fp16",run_test=False)
TOKENS={"multi_scale","expanded_scales","scale_jitter","aug_config","last_ema.pth","resolution"}
def require(ok,msg):
    if not ok:raise RuntimeError(msg)

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);p.add_argument("--wheel",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    require(hashlib.sha256(a.wheel.read_bytes()).hexdigest()==WHEEL_SHA,"RF-DETR wheel identity drift")
    require(md.version("rfdetr")==PIN,"installed RF-DETR version drift")
    import torch
    from rfdetr.config import RFDETRSmallConfig,TrainConfig
    import rfdetr
    package=Path(inspect.getfile(rfdetr)).resolve().parent
    require(not torch.cuda.is_available(),"CPU-only configuration probe expected")
    require(set(TRAIN)<=set(TrainConfig.model_fields),"required TrainConfig fields absent")
    with tempfile.TemporaryDirectory(prefix="rfdetr_config_fixture_") as tmp:
        fixture=Path(tmp)
        # Empty path fixture only; no research data and no model construction.
        model=RFDETRSmallConfig(resolution=640)
        kwargs=dict(TRAIN,dataset_dir=str(fixture),output_dir=str(fixture/"output"))
        cfg=TrainConfig(**kwargs)
        resolved=cfg.model_dump(mode="json")
        for key,value in TRAIN.items():
            require(resolved[key]==value,"configuration mismatch: "+key)
        require(model.resolution==640,"model resolution mismatch")
        require(str(model.pretrain_weights).endswith("rf-detr-small.pth"),"unexpected pretrained filename")
        # Probe all seeds through config validation, without training.
        seeds=[]
        for seed in (17,42,2026):
            seed_cfg=TrainConfig(**{**kwargs,"seed":seed})
            require(seed_cfg.seed==seed,"seed drift")
            seeds.append(seed)
    sites=[]
    # Report compact source locations and AST snippets, not package source dumps.
    for path in sorted(package.rglob("*.py")):
        rel=path.relative_to(package).as_posix()
        if any(x in rel.lower() for x in ("test","example","benchmark")):continue
        try: source=path.read_text(encoding="utf-8");tree=ast.parse(source)
        except (UnicodeError,SyntaxError):continue
        for node in ast.walk(tree):
            if not isinstance(node,(ast.If,ast.Call,ast.Assign,ast.AnnAssign,ast.BoolOp,ast.Compare)):continue
            code=ast.get_source_segment(source,node) or ""
            first=code.splitlines()[0] if code else ""
            matched=sorted(t for t in TOKENS if t in first)
            if not matched:continue
            if len(first)>320:first=first[:320]+"..."
            sites.append(dict(file=rel,line=node.lineno,tokens=matched,expression=first))
    report=dict(status="PASS_CONFIG_VALIDATION_ONLY",wheel_sha256=WHEEL_SHA,
       versions={n:md.version(n) for n in ("rfdetr","torch","torchvision","pydantic")},
       model_resolution=model.resolution,pretrained_filename=str(model.pretrain_weights),
       resolved_training={k:resolved[k] for k in TRAIN},validated_seeds=seeds,
       source_callsite_count=len(sites),model_constructed=False,weights_downloaded_by_probe=False,
       dataset_accessed=False,training_started=False,transform_behavior_verified=False,
       final_ema_write_verified=False,gpu_verified=False,
       training_gate="BLOCKED_PENDING_RUNTIME_TRANSFORM_CHECK_GPU_BOTH_FROZEN_DATASETS")
    (a.out/"stage12d1_config_report.json").write_text(json.dumps(report,indent=2))
    (a.out/"stage12d1_source_callsites.json").write_text(json.dumps(sites,indent=2))
    print(json.dumps(report,indent=2))
    # Compact diagnostic for the subsequent targeted transform behavior test.
    for token in sorted(TOKENS):
        subset=[s for s in sites if token in s["tokens"]]
        print("CALLSITES",token,json.dumps(subset[:30]))
if __name__=="__main__":main()
