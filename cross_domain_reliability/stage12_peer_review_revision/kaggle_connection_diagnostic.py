#!/usr/bin/env python3
"""Read-only Kaggle authentication and prior submission check.
Never print raw exceptions, CLI output, account token or private notebook contents.
"""
import argparse,contextlib,io,json,os,re
from pathlib import Path

def classify(e):
    response=getattr(e,"response",None)
    code=getattr(response,"status_code",None)
    s=str(e).lower()
    groups=[
      ("PHONE_VERIFICATION_REQUIRED",("phone verification","verify your phone","phone number verification","phone verified")),
      ("QUOTA_LIMIT",("quota","gpu hours","resource limit","resource exhausted")),
      ("AUTHENTICATION_REJECTED",("invalid credentials","invalid/expired","invalid token","unauthenticated","authentication failed","could not find kaggle.json")),
      ("ACCOUNT_PERMISSION_DENIED",("permission","forbidden","not authorized")),
      ("KERNEL_NOT_FOUND",("not found","does not exist")),
      ("NETWORK_OR_TIMEOUT",("timeout","connection refused","connection error","name resolution")),
      ("ACCELERATOR_UNAVAILABLE",("accelerator","machine shape","gpu is not available")),
    ]
    cat=next((name for name,terms in groups if any(t in s for t in terms)),None)
    if code==401:cat="AUTHENTICATION_REJECTED"
    elif code==404:cat="KERNEL_NOT_FOUND"
    elif code==429:cat="QUOTA_OR_RATE_LIMIT"
    elif code==403 and cat is None:cat="ACCOUNT_PERMISSION_DENIED"
    result=dict(error_type=type(e).__name__,http_status=code,category=cat or "UNCLASSIFIED")
    if isinstance(e,ModuleNotFoundError):
        name=getattr(e,"name",None)
        if isinstance(name,str) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.]{0,160}",name):
            result["missing_module"]=name
        result["category"]="MISSING_PYTHON_MODULE"
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    report=dict(status="BLOCKED",phase="authentication",api_token_authenticated=False,username_matches=False,previous_submission_status="UNKNOWN",remote_job_submitted=False,training_started=False)
    import importlib.metadata as md, importlib.util
    report["installed_versions"]={}
    for package in ("kaggle","kagglesdk","requests","protobuf","jupytext","python-dotenv","python-slugify"):
        try:report["installed_versions"][package]=md.version(package)
        except md.PackageNotFoundError:report["installed_versions"][package]="NOT_INSTALLED"
    report["module_presence"]={name:importlib.util.find_spec(name) is not None for name in ("kaggle","kagglesdk","requests","dotenv","jupytext","slugify")}
    expected=os.environ.get("KAGGLE_USERNAME","").strip()
    try:
        if not re.fullmatch(r"[A-Za-z0-9_-]+",expected) or not os.environ.get("KAGGLE_API_TOKEN"):raise ValueError("missing required credentials")
        # Suppress raw SDK output; report only allowlisted diagnostic fields.
        with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
            report["phase"]="import_kaggle"
            from kaggle.api.kaggle_api_extended import KaggleApi
            report["phase"]="authenticate_token"
            api=KaggleApi()
            api.authenticate()
            method=str(api.config_values.get(api.CONFIG_NAME_AUTH_METHOD,"")).lower()
            report["api_token_authenticated"]="access_token" in method or "access token" in method
            report["username_matches"]=str(api.config_values.get(api.CONFIG_NAME_USER,"")).lower()==expected.lower()
            if not report["api_token_authenticated"]:
                report["status"]="BLOCKED_TOKEN_NOT_AUTHENTICATED"
            elif not report["username_matches"]:
                report["status"]="BLOCKED_USERNAME_MISMATCH"
            else:
                report["phase"]="prior_submission_check"
                prior=expected+"/stage12d1c-gpu-47728805960-2"
                try:
                    response=api.kernels_status(prior)
                    status=str(response.status).upper()
                    match=re.search(r"(COMPLETE|COMPLETED|ERROR|FAILED|CANCELLED|CANCELED|RUNNING|QUEUED|PENDING)",status)
                    report["previous_submission_status"]=match.group(1) if match else "EXISTS_STATUS_OTHER"
                    if getattr(response,"failure_message",None):
                        report["previous_failure_category"]=classify(RuntimeError(response.failure_message))["category"]
                    report["status"]="PASS_AUTH_PRIOR_KERNEL_FOUND"
                except Exception as e:
                    report["prior_check_error"]=classify(e)
                    report["previous_submission_status"]="NOT_FOUND" if report["prior_check_error"]["http_status"]==404 else "NOT_CONFIRMED"
                    report["status"]="PASS_AUTH_PRIOR_KERNEL_NOT_CONFIRMED"
    except (Exception,SystemExit) as e:
        report["diagnostic_error"]=classify(e)
        report["status"]="BLOCKED_AUTHENTICATION"
    (a.out/"kaggle_connection_diagnostic.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
    if not report["status"].startswith("PASS_AUTH_"):raise SystemExit(1)
if __name__=="__main__":main()
