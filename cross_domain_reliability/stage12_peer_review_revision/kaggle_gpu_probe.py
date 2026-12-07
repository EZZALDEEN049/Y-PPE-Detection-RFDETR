#!/usr/bin/env python3
"""Kaggle hardware-only diagnostic. No research inputs, model download or training."""
import os
os.environ["CUDA_VISIBLE_DEVICES"]="0"
import json, subprocess, platform
from pathlib import Path
import torch

RUN_ID="__GITHUB_RUN_ID__"
ATTEMPT="__GITHUB_RUN_ATTEMPT__"
COMMIT="__GITHUB_COMMIT__"

def main():
    report=dict(status="BLOCKED",github_run_id=RUN_ID,github_run_attempt=ATTEMPT,github_commit=COMMIT,
        python=platform.python_version(),torch=torch.__version__,cuda=torch.version.cuda,
        training_started=False,real_data_accessed=False,checkpoint_verified=False)
    try:
        raw=subprocess.check_output(["nvidia-smi","--query-gpu=name,memory.total,driver_version","--format=csv,noheader,nounits"],text=True)
        report["physical_gpus"]=[dict(name=x[0].strip(),vram_mib=int(x[1].strip()),driver=x[2].strip()) for x in [l.split(",") for l in raw.strip().splitlines()]]
        if not torch.cuda.is_available() or torch.cuda.device_count()!=1:
            raise RuntimeError("one logical CUDA device required")
        free,total=torch.cuda.mem_get_info(0)
        report.update(logical_gpu_count=torch.cuda.device_count(),gpu=torch.cuda.get_device_name(0),
            free_mib=free//1024**2,total_mib=total//1024**2,compute_capability=list(torch.cuda.get_device_capability(0)))
        if total<15000*1024**2 or free<14000*1024**2:raise RuntimeError("VRAM gate failed")
        x=torch.randn((64,64),device="cuda",dtype=torch.float16)
        y=x@x;torch.cuda.synchronize()
        if not bool(torch.isfinite(y).all()):raise RuntimeError("FP16 finite kernel check failed")
        report["status"]="PASS_KAGGLE_SINGLE_VISIBLE_GPU_ONLY"
    except Exception as e:
        report["error_type"]=type(e).__name__
        report["error_message"]=str(e)[:300]
    out=Path("/kaggle/working")/"stage12d1c_kaggle_gpu_report.json"
    out.write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2),flush=True)

if __name__=="__main__":main()
