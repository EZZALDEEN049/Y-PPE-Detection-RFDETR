#!/usr/bin/env python3
"""One approved public train/validation upload, no test images or training."""
import argparse,json,os,time,zipfile
from pathlib import Path
from collections import Counter
import yaml
from recovery_probe import rebuild_y
from cpu_preflight import CLASSES,SPECS,require,sha,recorded_support
from roboflow import Roboflow
from roboflow.adapters import rfapi

WS="softyyemen"
SLUG="y-ppe-h9-v2-research"
DEST=WS+"/"+SLUG
GROUP="yppe-h9-v2-stage12dr-frozen"
DATASET="Y-PPE-h9-v2"
NOTICE="4dc30ae227478be6788c36e9ab04ea42d910937b47ec40a3135da5b26c46f1f1"
def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    report={"status":"PREFLIGHT","destination":DEST,"public_upload_user_approved":True,"test_upload_count":0,"training_started":False,"remote_upload_requested":False}
    def save():
        (a.out/"upload_receipt.json").write_text(json.dumps(report,indent=2))
    save()
    try:
        key=os.environ["ROBOFLOW_API_KEY"]
        rf=Roboflow(api_key=key)
        project=rf.workspace(WS).project(SLUG)
        require(project.id==DEST and project.public is True and project.annotation==GROUP,"destination identity mismatch")
        require(project.images==0 and not project.get_version_information(),"destination not empty; inspect previous attempt before retry")
        rebuild_y(a.work,a.out)
        root=a.work/"h9_v2"/DATASET
        fp,splits,n=SPECS[DATASET]
        require(sha(root/"manifest.jsonl")==fp,"source fingerprint drift")
        source=Path(json.loads((a.work/"meta/y_download_metadata.json").read_text())["dataset_location"])
        notices=[f for f in source.rglob("*") if f.is_file() and f.name.lower().startswith(("readme","license","licence","copyright")) and f.stat().st_size<200000]
        require(any(sha(f)==NOTICE for f in notices),"source license notice drift")
        archive=a.work/"stage12dr_train_valid.zip"
        counts=Counter();support=Counter();members=set()
        with zipfile.ZipFile(archive,"x",compression=zipfile.ZIP_DEFLATED,compresslevel=1) as z:
            z.writestr("data.yaml",yaml.safe_dump(dict(train="train/images",val="valid/images",nc=9,names=CLASSES),sort_keys=False))
            for row in map(json.loads,(root/"manifest.jsonl").read_text().splitlines()):
                s=row["split"]
                if s not in ("train","val"):continue
                split="valid" if s=="val" else s
                for kind,keyname,hashname in (("images","image","image_sha256"),("labels","label","label_sha256")):
                    name=row[keyname];f=root/kind/s/name
                    require(Path(name).name==name and sha(f)==row[hashname],"source file drift")
                    dest=f"{split}/{kind}/{name}"
                    require(dest not in members,"duplicate member");members.add(dest);z.write(f,dest)
                counts[s]+=1
                for line in (root/"labels"/s/row["label"]).read_text().splitlines():
                    if line.strip():support[s,CLASSES[int(line.split()[0])]]+=1
        expected=recorded_support()
        require(dict(counts)=={"train":1236,"val":356},"subset count mismatch")
        require(all(support[s,c]==expected[DATASET,s,c] for s in counts for c in CLASSES),"class support drift")
        with zipfile.ZipFile(archive) as z:
            require(set(z.namelist())==members|{"data.yaml"} and not any(x.startswith("test/") for x in z.namelist()),"archive membership drift")
            require(z.testzip() is None,"archive CRC failure")
        require(archive.stat().st_size<2_000_000_000,"archive exceeds safe transfer limit")
        report.update(status="VERIFIED_SUBSET_READY",manifest_sha256=fp,subset_counts=dict(counts),instances=sum(support.values()),zip_sha256=sha(archive),zip_bytes=archive.stat().st_size)
        save()
        # A single submission only. The signed URL and raw remote response stay private.
        ticket=rfapi.init_zip_upload(key,WS,SLUG,split="train",tags=["stage12dr-frozen","source-altayyar-v2","cc-by-4-0"],batch_name="Y-PPE-h9-v2 original train and validation only",annotation_overwrite=False)
        task=ticket.get("taskId");url=ticket.get("signedUrl")
        require(isinstance(task,str) and isinstance(url,str) and url.startswith("https://"),"upload ticket invalid")
        report.update(status="UPLOAD_TICKET_CREATED",task_id=task,remote_upload_requested=True);save()
        rfapi.upload_zip_to_signed_url(url,str(archive))
        report["status"]="ZIP_TRANSFERRED";save()
        deadline=time.monotonic()+1800
        while time.monotonic()<deadline:
            remote=rfapi.get_zip_upload_status(key,WS,task)
            state=remote.get("status")
            if state in ("completed","failed"):break
            time.sleep(15)
        else:
            report["status"]="PROCESSING_NOT_CONFIRMED";save();return
        result=remote.get("result") or {}
        report.update(status="IMPORT_REPORTED",remote_status=state,uploaded=result.get("uploaded"),annotated=result.get("annotated"),duplicates=result.get("duplicates"),screening=result.get("screening"),failed_chunks=remote.get("failedChunks",result.get("failedChunks")),upload_error_count=len(result.get("uploadErrors") or []),annotation_error_count=len(result.get("annotationErrors") or []),warning_count=len(result.get("warnings") or []))
        save()
        require(state=="completed" and report["uploaded"]==1592 and report["annotated"]==1592 and not report["screening"] and not report["failed_chunks"] and not report["upload_error_count"] and not report["annotation_error_count"],"import incomplete; inspect remote project")
        report["status"]="PASS_IMPORT_COUNTS_ONLY_PENDING_ROUNDTRIP";save()
    except Exception as e:
        report["error_type"]=type(e).__name__
        code=getattr(e,"status_code",None)
        if isinstance(code,int):report["http_status"]=code
        save()
        raise SystemExit(1)
if __name__=="__main__":main()
