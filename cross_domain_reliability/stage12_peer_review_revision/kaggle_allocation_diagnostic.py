#!/usr/bin/env python3
"""Read-only diagnostic of the completed CPU-fallback probe and GPU quota."""
import argparse,contextlib,io,json,os,tempfile
from pathlib import Path
from kaggle_connection_diagnostic import classify

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    report=dict(status="BLOCKED",authenticated=False,quota_status="UNKNOWN",server_metadata_status="UNKNOWN",
        remote_job_submitted=False,training_started=False,source_run="47730401569")
    try:
        with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
            from kaggle.api.kaggle_api_extended import KaggleApi
            api=KaggleApi();api.authenticate()
            expected=os.environ.get("KAGGLE_USERNAME","").strip()
            method=str(api.config_values.get(api.CONFIG_NAME_AUTH_METHOD,"")).lower()
            if not ("access_token" in method or "access token" in method) or not expected or str(api.config_values.get(api.CONFIG_NAME_USER,"")).lower()!=expected.lower():
                raise RuntimeError("authentication identity not confirmed")
            report["authenticated"]=True
            try:
                q=api.quota_view().gpu_quota
                if q is None:
                    report["quota_status"]="NOT_RETURNED"
                else:
                    total=q.total_time_allowed.total_seconds()
                    remaining=total-q.time_used.total_seconds()
                    report["quota_status"]="NO_GPU_QUOTA" if total<=0 else "EXHAUSTED" if remaining<=0 else "POSITIVE_REMAINING"
                    report["quota_at_least_10_minutes"]=remaining>=600
            except Exception as e:
                report["quota_error"]=classify(e)
            try:
                with tempfile.TemporaryDirectory() as temp:
                    api.kernels_pull(expected+"/stage12d1c-gpu-47730401569-1",temp,metadata=True,quiet=True)
                    meta=json.loads((Path(temp)/"kernel-metadata.json").read_text())
                    shape=meta.get("machine_shape")
                    safe_shapes={"NvidiaTeslaT4","NvidiaL4","NvidiaL4X1","NvidiaTeslaP100","NvidiaTeslaA100","NvidiaH100","Cpu","CPU","None","Unspecified",""}
                    report["server_metadata_status"]="READ"
                    report["server_enable_gpu"]=meta.get("enable_gpu") if isinstance(meta.get("enable_gpu"),bool) else None
                    report["server_machine_shape"]=shape if shape in safe_shapes or shape is None else "OTHER"
                    report["server_kernel_type"]=meta.get("kernel_type") if meta.get("kernel_type") in ("script","notebook") else "OTHER"
            except Exception as e:
                report["metadata_error"]=classify(e)
            report["status"]="PASS_READ_ONLY_DIAGNOSTIC"
    except (Exception,SystemExit) as e:
        report["error"]=classify(e)
    (a.out/"kaggle_gpu_allocation_diagnostic.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
    if not report["authenticated"]:raise SystemExit(1)
if __name__=="__main__":main()
