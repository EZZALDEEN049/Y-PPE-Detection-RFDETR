#!/usr/bin/env python3
"""GPU resource and final EMA smoke test. Synthetic data only; no research experiment."""
import argparse, hashlib, importlib.metadata as md, json, os, random, shutil, subprocess
from pathlib import Path

PIN="1.10.1"
CLASSES=["person","helmet","gloves","vest","boots","goggles","no_helmet","no_gloves","no_boots"]
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
    return h.hexdigest()
def save(out,name,d):
    (out/name).write_text(json.dumps(d,indent=2))
    print(json.dumps(d,indent=2),flush=True)
def hardware(out):
    require(shutil.which("nvidia-smi") is not None,"nvidia-smi unavailable")
    raw=subprocess.check_output(["nvidia-smi","--query-gpu=name,memory.total,driver_version","--format=csv,noheader,nounits"],text=True)
    rows=[x.strip().split(",") for x in raw.strip().splitlines()]
    require(len(rows)==1,"exactly one physical GPU required")
    name,vram,driver=map(str.strip,rows[0]);require(int(vram)>=15000,"VRAM below original 15000 MiB gate")
    save(out,"hardware.json",dict(status="PASS_HARDWARE_ONLY",gpu=name,vram_mib=int(vram),driver=driver,training_started=False))
def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);p.add_argument("--hardware-only",action="store_true");a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    hardware(a.out)
    if a.hardware_only:return
    require(md.version("rfdetr")==PIN,"existing isolated RF-DETR environment must be 1.10.1")
    import torch, numpy as np, yaml
    from PIL import Image
    from rfdetr import RFDETRSmall
    from rfdetr.training import RFDETRDataModule
    require(torch.cuda.is_available() and torch.cuda.device_count()==1,"CUDA single-device gate failed")
    free,total=torch.cuda.mem_get_info(0)
    require(total>=15000*1024**2 and free>=14000*1024**2,"insufficient free GPU memory for smoke test")
    require(torch.version.cuda is not None,"CPU-only PyTorch")
    # Actual FP16 CUDA kernel and synchronization; not just device enumeration.
    x=torch.randn(64,64,device="cuda",dtype=torch.float16)
    y=x@x
    require(bool(torch.isfinite(y).all()),"CUDA FP16 kernel failed")
    del x,y;torch.cuda.synchronize()
    software={k:md.version(k) for k in ("rfdetr","torch","torchvision","pydantic","pytorch_lightning","torchmetrics")}
    save(a.out,"cuda_environment.json",dict(status="PASS_CUDA_ENVIRONMENT_ONLY",software=software,cuda=torch.version.cuda,
      gpu=torch.cuda.get_device_name(0),compute_capability=list(torch.cuda.get_device_capability(0)),free_mib=free//1024**2,total_mib=total//1024**2,training_started=False))
    a.work.mkdir(parents=True,exist_ok=False)
    data=a.work/"synthetic";output=a.work/"smoke";weights=a.work/"weights"/"rf-detr-small.pth"
    weights.parent.mkdir()
    # 80 synthetic training images = five accumulation groups of 16; nine validation images.
    for split,n in (("train",80),("valid",9)):
        (data/split/"images").mkdir(parents=True);(data/split/"labels").mkdir()
        for i in range(n):
            h,w=((384,640),(640,384),(512,512))[i%3]
            yy,xx=np.indices((h,w))
            rgb=np.stack(((xx*3+yy+i)%256,(xx+yy*5+i*3)%256,(xx*7+yy*2+i*7)%256),axis=-1).astype(np.uint8)
            Image.fromarray(rgb).save(data/split/"images"/f"synthetic_{i:03d}.png")
            (data/split/"labels"/f"synthetic_{i:03d}.txt").write_text(f"{i%9} 0.19 0.28 0.16 0.22\n{(i+1)%9} 0.76 0.73 0.10 0.14\n")
    (data/"data.yaml").write_text(yaml.safe_dump(dict(path=".",train="train/images",val="valid/images",nc=9,names=CLASSES),sort_keys=False))
    require(not (data/"test").exists(),"unexpected test split")
    random.seed(17);np.random.seed(17);torch.manual_seed(17);torch.cuda.manual_seed_all(17)
    # Official RF-DETR downloader, fresh temporary directory; no user checkpoint is loaded.
    # Initialize at native resolution, then use the documented train resolution override.
    model=RFDETRSmall(pretrain_weights=str(weights),device="cuda:0")
    require(weights.is_file() and weights.stat().st_size>0,"pretrained checkpoint unavailable")
    initial_sha=sha(weights)
    save(a.out,"pretrained.json",dict(status="PASS_PRETRAINED_CONSTRUCTION_ONLY",filename=weights.name,sha256=initial_sha,bytes=weights.stat().st_size,official_downloader_used=True))
    torch.cuda.reset_peak_memory_stats(0)
    model.train(dataset_dir=str(data),output_dir=str(output),dataset_file="yolo",epochs=1,
        resolution=640,batch_size=1,grad_accum_steps=16,num_workers=2,seed=17,device="cuda:0",
        multi_scale=False,expanded_scales=False,scale_jitter=False,aug_config={},
        do_random_resize_via_padding=False,square_resize_div_64=True,augmentation_backend="cpu",
        early_stopping=False,use_ema=True,amp_dtype="fp16",run_test=False,
        tensorboard=False,wandb=False,mlflow=False,clearml=False,save_dataset_grids=False)
    torch.cuda.synchronize()
    require(model.model_config.resolution==640,"resolved model resolution drift")
    require(model.model_config.positional_encoding_size==40,"positional encoding size drift")
    ck=output/"last_ema.pth";require(ck.is_file() and ck.stat().st_size>0,"missing final EMA file")
    # Only the freshly generated local file is trusted, never an arbitrary external checkpoint.
    payload=torch.load(ck,map_location="cpu",weights_only=False)
    require(isinstance(payload,dict) and isinstance(payload.get("model"),dict),"invalid EMA payload")
    require(int(payload.get("global_step",-1))==5,"unexpected optimizer step count")
    require(int(payload.get("epoch",-1)) in (0,1),"unexpected smoke epoch")
    args=payload.get("args");require(isinstance(args,dict),"checkpoint args missing")
    for k,v in dict(epochs=1,batch_size=1,grad_accum_steps=16,seed=17,multi_scale=False,expanded_scales=False,scale_jitter=False,aug_config={},run_test=False,use_ema=True,early_stopping=False).items():
        require(args.get(k)==v,"checkpoint setting mismatch: "+k)
    require(bool(payload.get("callbacks")),"callback state absent")
    tensors=payload["model"];require(len(tensors)>0 and all(bool(torch.isfinite(t).all()) for t in tensors.values() if torch.is_tensor(t) and t.is_floating_point()),"nonfinite EMA weights")
    require(sha(weights)==initial_sha,"initial checkpoint modified")
    save(a.out,"stage12d1c_smoke_report.json",dict(status="PASS_GPU_SYNTHETIC_SMOKE_ONLY",software=software,
       gpu=torch.cuda.get_device_name(0),cuda=torch.version.cuda,epochs=1,seed=17,optimizer_steps=5,
       peak_allocated_mib=torch.cuda.max_memory_allocated(0)//1024**2,peak_reserved_mib=torch.cuda.max_memory_reserved(0)//1024**2,
       initial_checkpoint_sha256=initial_sha,final_ema_sha256=sha(ck),final_ema_bytes=ck.stat().st_size,
       final_ema_epoch=int(payload["epoch"]),finite_ema_tensors=True,model_resolution=640,
       research_training_started=False,synthetic_training_performed=True,real_data_accessed=False,
       held_out_test_evaluated=False,full_training_gate="BLOCKED_PENDING_EXACT_CONSTRUCTION_PPE_AND_FULL_EVALUATION_PROTOCOL"))
if __name__=="__main__":main()
