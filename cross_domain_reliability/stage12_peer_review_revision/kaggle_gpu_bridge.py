#!/usr/bin/env python3
"""Submit one private hardware-only Kaggle job and retrieve one validated JSON report."""
import argparse,json,os,re,subprocess,time
from pathlib import Path

def require(ok,msg):
    if not ok:raise RuntimeError(msg)

def cli(*args):
    p=subprocess.run(["kaggle",*args],text=True,capture_output=True,timeout=120)
    if p.returncode:
        # Do not print arbitrary server output with account or credential details.
        raise RuntimeError("Kaggle CLI command failed: "+" ".join(args[:2])+"; exit="+str(p.returncode))
    return p.stdout

def main():
    p=argparse.ArgumentParser();p.add_argument("--probe",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    username=os.environ.get("KAGGLE_USERNAME","").strip()
    require(bool(re.fullmatch(r"[A-Za-z0-9_-]+",username)),"KAGGLE_USERNAME repository variable missing/invalid")
    require(bool(os.environ.get("KAGGLE_API_TOKEN")),"KAGGLE_API_TOKEN secret missing")
    run=os.environ["GITHUB_RUN_ID"];attempt=os.environ["GITHUB_RUN_ATTEMPT"];commit=os.environ["GITHUB_SHA"]
    require(run.isdigit() and attempt.isdigit() and bool(re.fullmatch(r"[0-9a-f]{40}",commit)),"GitHub provenance invalid")
    accel=os.environ.get("KAGGLE_ACCELERATOR","").strip() or "NvidiaTeslaT4"
    require(accel in ("NvidiaTeslaT4","NvidiaL4"),"unsupported accelerator selection")
    title=f"stage12d1c-gpu-{run}-{attempt}"
    kernel=username+"/"+title
    stage=a.out/"submission";stage.mkdir()
    code=a.probe.read_text().replace("__GITHUB_RUN_ID__",run).replace("__GITHUB_RUN_ATTEMPT__",attempt).replace("__GITHUB_COMMIT__",commit)
    (stage/"probe.py").write_text(code)
    (stage/"kernel-metadata.json").write_text(json.dumps(dict(id=kernel,title=title,code_file="probe.py",language="python",kernel_type="script",is_private=True,enable_gpu=True,enable_internet=False,dataset_sources=[],competition_sources=[],kernel_sources=[],model_sources=[]),indent=2))
    receipt=dict(status="PREPARED",kernel=kernel,accelerator=accel,github_run_id=run,github_run_attempt=attempt,github_commit=commit)
    receipt_path=a.out/"submission_receipt.json"
    receipt_path.write_text(json.dumps(receipt,indent=2))
    # No automatic retries of a submission that could already have reached Kaggle.
    cli("kernels","push","-p",str(stage),"--accelerator",accel,"--timeout","600")
    receipt["status"]="SUBMITTED";receipt_path.write_text(json.dumps(receipt,indent=2))
    print("Kaggle private hardware probe submitted",flush=True)
    deadline=time.monotonic()+900
    while time.monotonic()<deadline:
        status=cli("kernels","status",kernel).strip()
        match=re.search(r"\b(COMPLETE|COMPLETED|ERROR|FAILED|CANCELLED|CANCELED|RUNNING|QUEUED|PENDING)\b",status,re.I)
        if match:
            state=match.group(1).upper()
            print("Kaggle status:",state,flush=True)
            if state in ("COMPLETE","COMPLETED"):break
            if state in ("ERROR","FAILED","CANCELLED","CANCELED"):raise RuntimeError("remote job terminal status: "+state)
        time.sleep(20)
    else:raise RuntimeError("Kaggle result not available within polling window; inspect private kernel before retrying")
    download=a.out/"download";download.mkdir()
    cli("kernels","output",kernel,"-p",str(download),"--file-pattern",r"(^|/)stage12d1c_kaggle_gpu_report\.json$")
    files=list(download.rglob("stage12d1c_kaggle_gpu_report.json"))
    require(len(files)==1 and files[0].stat().st_size<100000,"missing or unexpected GPU report")
    report=json.loads(files[0].read_text())
    for key,value in (("github_run_id",run),("github_run_attempt",attempt),("github_commit",commit)):
        require(report.get(key)==value,"remote evidence provenance mismatch")
    require(report.get("training_started") is False and report.get("real_data_accessed") is False,"research scope drift")
    (a.out/"stage12d1c_kaggle_gpu_report.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
    require(report.get("status")=="PASS_KAGGLE_SINGLE_VISIBLE_GPU_ONLY","GPU gate not passed")
    receipt["status"]="PASS_HARDWARE_ONLY";receipt_path.write_text(json.dumps(receipt,indent=2))

if __name__=="__main__":main()
