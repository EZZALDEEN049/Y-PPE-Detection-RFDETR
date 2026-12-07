#!/usr/bin/env python3
"""Stage 12D.0: verify RF-DETR input layout and inspect pinned wheel without training."""
import argparse, ast, hashlib, json, sys, zipfile
from pathlib import Path
from collections import Counter
import yaml
from cpu_preflight import CLASSES, SPECS, sha, require
from recovery_probe import rebuild_y, run, REPO

VERSION="1.10.1"
DATASET="Y-PPE-h9-v2"
STAGE5=REPO/"cross_domain_reliability/stage5_in_domain_baselines"

def wheel_inspect(wheel):
    require(wheel.name.startswith("rfdetr-"+VERSION+"-"),"unexpected RF-DETR distribution")
    fields={}
    with zipfile.ZipFile(wheel) as z:
        configs=[p for p in z.namelist() if p.startswith("rfdetr/") and p.endswith(".py") and ("config" in p or p.endswith("detr.py"))]
        require(bool(configs),"no configuration sources")
        wanted={"aug_config","scale_jitter","multi_scale","expanded_scales","skip_random_resize","early_stopping","use_ema","amp_dtype","run_test","resolution","num_workers","grad_accum_steps","pretrain_weights","augmentation_backend"}
        for p in configs:
            try: tree=ast.parse(z.read(p).decode("utf-8"))
            except SyntaxError: continue
            for node in ast.walk(tree):
                if isinstance(node,ast.ClassDef):
                    for child in node.body:
                        if isinstance(child,ast.AnnAssign) and isinstance(child.target,ast.Name) and child.target.id in wanted:
                            try: value=ast.literal_eval(child.value)
                            except (ValueError,TypeError): value="NON_LITERAL"
                            fields.setdefault(child.target.id,[]).append({"class":node.name,"default":value,"source":p})
        text_files=[p for p in z.namelist() if p.startswith("rfdetr/") and p.endswith(".py")]
        checkpoints=[p for p in text_files if b"last_ema.pth" in z.read(p)]
        required={"aug_config","scale_jitter","early_stopping","use_ema","amp_dtype","run_test","resolution","num_workers","grad_accum_steps"}
        missing=sorted(required-set(fields))
        return dict(version=VERSION,wheel_sha256=sha(wheel),config_fields=fields,required_field_declarations_missing=missing,final_ema_filename_source_hits=len(checkpoints),runtime_api_verified=False,source_inspection_only=True)

def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);p.add_argument("--wheel",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    rebuild_y(a.work,a.out)
    root=a.work/"h9_v2"/DATASET; view=a.work/"rfdetr_view"
    fp,counts,n=SPECS[DATASET]
    run(sys.executable,str(STAGE5/"make_rfdetr_yolo_view.py"),"--source-root",str(root),"--out",str(view),"--expected-fingerprint",fp)
    require(sha(view/"manifest.jsonl")==fp,"view fingerprint drift")
    cfg=yaml.safe_load((view/"data.yaml").read_text())
    require(cfg["names"]==CLASSES and cfg["nc"]==9 and cfg["path"]==".","view ontology drift")
    require(all(cfg[k]==s+"/images" for k,s in (("train","train"),("val","valid"),("test","test"))),"view paths drift")
    seen=Counter(); instances=0
    for r in map(json.loads,(view/"manifest.jsonl").read_text().splitlines()):
        s="valid" if r["split"]=="val" else r["split"]
        require(sha(view/s/"images"/r["image"])==r["image_sha256"] and sha(view/s/"labels"/r["label"])==r["label_sha256"],"view data bytes changed")
        seen[r["split"]]+=1;instances+=r["retained_instances"]
    require(dict(seen)==counts and instances==n,"view counts drift")
    package=wheel_inspect(a.wheel)
    report=dict(status="PASS_Y_RFDETR_LAYOUT_ONLY",dataset=DATASET,manifest_sha256=fp,split_counts=counts,instances=n,all_view_file_hashes_verified=True,
      pinned_package=package,hardware_verified=False,construction_ppe_verified=False,original_yolo_weights_verified=False,
      training_started=False,held_out_inference_started=False,training_gate="BLOCKED_PENDING_BOTH_FROZEN_DATASETS_GPU_AND_RUNTIME_CONFIG")
    (a.out/"stage12d_preflight.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
