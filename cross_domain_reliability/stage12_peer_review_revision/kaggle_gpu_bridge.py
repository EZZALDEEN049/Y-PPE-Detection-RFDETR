#!/usr/bin/env python3
"""Submit one private hardware-only Kaggle job and retrieve one validated JSON report."""
import argparse,contextlib,io,json,os,re,subprocess,time
from kaggle_connection_diagnostic import classify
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
    require(accel=="NvidiaTeslaT4","controlled notebook retry must use the previous T4 request")
    title=f"stage12d1c-nb-{run}-{attempt}"
    kernel=username+"/"+title
    stage=a.out/"submission";stage.mkdir()
    code=a.probe.read_text().replace("__GITHUB_RUN_ID__",run).replace("__GITHUB_RUN_ATTEMPT__",attempt).replace("__GITHUB_COMMIT__",commit)
    # Controlled diagnostic: same hardware probe and T4 request, notebook rather than script.
    notebook=dict(nbformat=4,nbformat_minor=5,metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3"),language_info=dict(name="python")),cells=[dict(id="gpu-probe",cell_type="code",metadata={},execution_count=None,outputs=[],source=code.splitlines(keepends=True))])
    (stage/"probe.ipynb").write_text(json.dumps(notebook,indent=2))
    (stage/"kernel-metadata.json").write_text(json.dumps(dict(id=kernel,title=title,code_file="probe.ipynb",language="python",kernel_type="notebook",is_private=True,enable_gpu=True,machine_shape=accel,enable_internet=False,dataset_sources=[],competition_sources=[],kernel_sources=[],model_sources=[]),indent=2))
    receipt=dict(status="PREPARED",kernel=kernel,accelerator=accel,kernel_type="notebook",github_run_id=run,github_run_attempt=attempt,github_commit=commit)
    receipt_path=a.out/"submission_receipt.json"
    receipt_path.write_text(json.dumps(receipt,indent=2))
    # Use the pinned official API to check actual server acceptance, not only CLI exit code.
    # No automatic retries after a potentially accepted submission.
    try:
        with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
            from kaggle.api.kaggle_api_extended import KaggleApi
            api=KaggleApi()
            api.authenticate()
            method=str(api.config_values.get(api.CONFIG_NAME_AUTH_METHOD,"")).lower()
            require("access_token" in method or "access token" in method,"access-token authentication not confirmed")
            require(str(api.config_values.get(api.CONFIG_NAME_USER,"")).lower()==username.lower(),"authenticated username mismatch")
            receipt["status"]="AUTHENTICATED";receipt_path.write_text(json.dumps(receipt,indent=2))
            quota=api.quota_view().gpu_quota
            require(quota is not None and (quota.total_time_allowed-quota.time_used).total_seconds()>=600,"GPU quota below diagnostic gate")
            receipt["quota_at_least_10_minutes"]=True
            receipt["status"]="SUBMISSION_REQUESTED";receipt_path.write_text(json.dumps(receipt,indent=2))
            result=api.kernels_push(str(stage),timeout="600",acc=accel)
            if getattr(result,"error",None):
                receipt["status"]="SERVER_REJECTED"
                receipt["diagnostic"]=classify(RuntimeError(str(result.error)))
                receipt_path.write_text(json.dumps(receipt,indent=2))
                raise RuntimeError("Kaggle server rejected submission")
            version=getattr(result,"versionNumber",None)
            require(isinstance(version,int) and version>0,"server version number not confirmed")
            receipt["version_number"]=version
    except (Exception,SystemExit) as exc:
        if receipt["status"]!="SERVER_REJECTED":
            receipt["diagnostic"]=classify(exc)
            receipt["status"]="SUBMISSION_NOT_CONFIRMED" if receipt["status"]=="SUBMISSION_REQUESTED" else "AUTHENTICATION_NOT_CONFIRMED"
        receipt_path.write_text(json.dumps(receipt,indent=2))
        print(json.dumps(receipt,indent=2),flush=True)
        raise SystemExit(1)
    receipt["status"]="SUBMITTED";receipt_path.write_text(json.dumps(receipt,indent=2))
    print("Kaggle private hardware probe submitted",flush=True)
    kernel=kernel+"/"+str(receipt["version_number"])
    deadline=time.monotonic()+900
    while time.monotonic()<deadline:
        status=cli("kernels","status",kernel).strip()
        match=re.search(r'has status "(?:[A-Za-z_]+\.)?(COMPLETE|COMPLETED|ERROR|FAILED|CANCELLED|CANCELED|RUNNING|QUEUED|PENDING)"',status,re.I)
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
