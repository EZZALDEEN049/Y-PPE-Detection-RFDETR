#!/usr/bin/env python3
"""Stage 12D.1b: actual RF-DETR data transforms on synthetic train/val fixtures only."""
import argparse, hashlib, importlib.metadata as md, json, random, tempfile
from pathlib import Path
import numpy as np
import torch
from PIL import Image
import yaml
from rfdetr.config import RFDETRSmallConfig, TrainConfig
from rfdetr.training.module_data import RFDETRDataModule

CLASSES=["person","helmet","gloves","vest","boots","goggles","no_helmet","no_gloves","no_boots"]
SEEDS=(17,42,2026)
SHAPES=((384,640),(640,384),(512,512))
WHEEL_SHA="96fa7a8ecbcaeea5f5150ff0b503699d2d4d75a32a87eeabfc0ab90485076a52"
BOXES=torch.tensor([[.19,.28,.16,.22],[.76,.73,.10,.14]],dtype=torch.float32)
LABELS=[0,8]
def require(ok,msg):
    if not ok: raise RuntimeError(msg)
def fixture(root):
    for split in ("train","valid"):
        (root/split/"images").mkdir(parents=True)
        (root/split/"labels").mkdir()
        for i,(h,w) in enumerate(SHAPES):
            y,x=np.indices((h,w))
            rgb=np.stack(((x*3+y)%256,(x+y*5)%256,(x*7+y*2)%256),axis=-1).astype(np.uint8)
            Image.fromarray(rgb).save(root/split/"images"/f"fixture_{i}.png")
            (root/split/"labels"/f"fixture_{i}.txt").write_text("0 0.19 0.28 0.16 0.22\n8 0.76 0.73 0.10 0.14\n")
    (root/"data.yaml").write_text(yaml.safe_dump(dict(path=".",train="train/images",val="valid/images",nc=9,names=CLASSES),sort_keys=False))
def digest(t):
    return hashlib.sha256(t.detach().contiguous().cpu().numpy().tobytes()).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);p.add_argument("--wheel",type=Path,required=True);a=p.parse_args()
    require(md.version("rfdetr")=="1.10.1" and hashlib.sha256(a.wheel.read_bytes()).hexdigest()==WHEEL_SHA,"wheel drift")
    require(not torch.cuda.is_available(),"CPU-only probe expected")
    torch.set_num_threads(1)
    samples=[];reference={};max_error=0.
    with tempfile.TemporaryDirectory(prefix="stage12d1b_fixture_") as tmp:
        root=Path(tmp)/"synthetic";fixture(root)
        for seed in SEEDS:
            random.seed(seed);np.random.seed(seed);torch.manual_seed(seed)
            mc=RFDETRSmallConfig(resolution=640,num_classes=9)
            tc=TrainConfig(dataset_dir=str(root),output_dir=str(Path(tmp)/"unused"),dataset_file="yolo",
                epochs=100,batch_size=1,grad_accum_steps=16,num_workers=2,seed=seed,
                multi_scale=False,expanded_scales=False,scale_jitter=False,aug_config={},
                do_random_resize_via_padding=False,square_resize_div_64=True,augmentation_backend="cpu",
                early_stopping=False,use_ema=True,amp_dtype="fp16",run_test=False)
            dm=RFDETRDataModule(mc,tc)
            dm.setup("fit")
            require(dm._dataset_test is None,"unexpected test dataset construction")
            require(dm._kornia_pipeline is None,"unexpected GPU augmentation pipeline")
            for split,ds in (("train",dm._dataset_train),("val",dm._dataset_val)):
                require(len(ds)==3,"fixture count drift")
                for j in range(len(ds)):
                    for repeat in range(4):
                        im,t=ds[j]
                        require(tuple(im.shape)==(3,640,640),"input shape drift")
                        require(bool(torch.isfinite(im).all()),"nonfinite tensor")
                        require(t["labels"].tolist()==LABELS,"class mapping drift")
                        err=float((t["boxes"]-BOXES).abs().max())
                        max_error=max(max_error,err)
                        require(err<1e-5,"normalized box drift")
                        h=digest(im)
                        key=(split,j)
                        if key not in reference:reference[key]=h
                        require(h==reference[key],"stochastic pixel change across reads or seeds")
                        samples.append(dict(seed=seed,split=split,index=j,repeat=repeat,shape=list(im.shape),image_sha256=h,box_max_abs_error=err))
            for j in range(3):
                require(reference["train",j]==reference["val",j],"train/val transform discrepancy")
        require(not (root/"test").exists(),"unexpected test fixture")
    a.out.mkdir(parents=True,exist_ok=False)
    report=dict(status="PASS_SYNTHETIC_CPU_TRANSFORMS_ONLY",wheel_sha256=WHEEL_SHA,
      software={k:md.version(k) for k in ("rfdetr","torch","torchvision","pydantic")},
      seeds=list(SEEDS),fixture_shapes=[list(s) for s in SHAPES],samples_checked=len(samples),
      output_shape=[3,640,640],same_pixels_across_seeds_and_repeats=True,train_val_pixels_identical=True,
      max_normalized_box_error=max_error,class_ids_preserved=True,model_constructed=False,
      real_research_data_accessed=False,test_dataset_constructed=False,training_started=False,
      gpu_behavior_verified=False,final_ema_write_verified=False,training_gate="BLOCKED_PENDING_GPU_BOTH_FROZEN_DATASETS")
    (a.out/"stage12d1b_transform_report.json").write_text(json.dumps(report,indent=2))
    (a.out/"stage12d1b_fixture_checks.json").write_text(json.dumps(samples,indent=2))
    print(json.dumps(report,indent=2))
if __name__=="__main__":main()
