#!/usr/bin/env python3
"""Read-only import discrepancy diagnostic; no upload, version generation or training."""
import argparse, hashlib, json, os, re, time
from collections import Counter,defaultdict
from pathlib import Path
from PIL import Image
from roboflow import Roboflow
from recovery_probe import rebuild_y
from cpu_preflight import CLASSES, SPECS, sha, require, recorded_support
DEST="softyyemen/y-ppe-h9-v2-research"
DATASET="Y-PPE-h9-v2"
def sig(classes):
    return tuple(int(classes.get(c,0)) for c in CLASSES)
def alias(name):
    # Reversible only for recognized Roboflow export suffixes; diagnostic, not proof of identity.
    name=Path(name).name.lower()
    name=re.sub(r"\.rf\.[0-9a-f]{16,64}\.[a-z0-9]+$","",name)
    name=re.sub(r"_(jpg|jpeg|png|bmp|webp|tif|tiff)$",r".\1",name)
    return name
def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    report=dict(status="PREFLIGHT",destination=DEST,training_started=False,upload_started=False,version_generated=False)
    def save():
        (a.out/"roundtrip_diagnostic.json").write_text(json.dumps(report,indent=2))
    save()
    try:
        rebuild_y(a.work,a.out)
        d=a.work/"h9_v2"/DATASET
        require(sha(d/"manifest.jsonl")==SPECS[DATASET][0],"manifest drift")
        local=[];bytegroups=defaultdict(list);pixelgroups=defaultdict(list)
        for r in map(json.loads,(d/"manifest.jsonl").read_text().splitlines()):
            if r["split"] not in ("train","val"):continue
            s="valid" if r["split"]=="val" else "train"
            c=Counter(CLASSES[int(l.split()[0])] for l in (d/"labels"/r["split"]/r["label"]).read_text().splitlines() if l.strip())
            item=dict(split=s,name=r["image"],sha=r["image_sha256"],classes=sig(c))
            local.append(item);bytegroups[item["sha"]].append(item)
            with Image.open(d/"images"/r["split"]/r["image"]) as im:
                rgb=im.convert("RGB")
                h=hashlib.sha256(str(rgb.size).encode()+rgb.tobytes()).hexdigest()
            pixelgroups[h].append(item)
        require(len(local)==1592,"local count drift")
        rf=Roboflow(api_key=os.environ["ROBOFLOW_API_KEY"])
        project=rf.workspace("softyyemen").project("y-ppe-h9-v2-research")
        require(project.id==DEST and project.annotation=="yppe-h9-v2-stage12dr-frozen","project identity mismatch")
        remote=[];seen=set()
        for off in range(0,2250,250):
            page=project.search(in_dataset=True,limit=250,offset=off,fields=["id","name","filename","split","annotations"])
            require(isinstance(page,list),"invalid search page")
            for r in page:
                require(r["id"] not in seen,"duplicate ID across pages")
                seen.add(r["id"])
                require(r.get("split") in ("train","valid"),"unexpected split")
                ann=r.get("annotations")
                require(isinstance(ann,dict) and isinstance(ann.get("classes"),dict),"missing annotation counts")
                classes=ann["classes"];require(set(classes)<=set(CLASSES),"unexpected class")
                require(sum(classes.values())==ann.get("count"),"annotation count mismatch")
                remote.append(dict(split=r["split"],name=r.get("filename") or r["name"],classes=sig(classes)))
            if len(page)<250:break
        lc=Counter((r["split"],r["classes"]) for r in local)
        rc=Counter((r["split"],r["classes"]) for r in remote)
        missing=lc-rc;extra=rc-lc
        def counts(rows):
            return {s:{c:sum(r["classes"][i] for r in rows if r["split"]==s) for i,c in enumerate(CLASSES)} for s in ("train","valid")}
        def pairs(groups):
            return [dict(count=len(v),splits=dict(Counter(r["split"] for r in v)),class_signatures=[list(r["classes"]) for r in v]) for v in groups.values() if len(v)>1]
        byname=Counter((r["split"],alias(r["name"]),r["classes"]) for r in remote)
        bylocal=defaultdict(list)
        for r in local:bylocal[r["split"],alias(r["name"]),r["classes"]].append(r)
        absent=[]
        for k,items in bylocal.items():
            if len(items)>byname[k]:
                absent.extend(items)
        # Never publish raw names; signatures/sha only for candidates compatible with missing class profile.
        candidates=[r for r in absent if (r["split"],r["classes"]) in missing]
        report.update(status="PASS_READ_ONLY_DIAGNOSTIC_NOT_EQUIVALENCE",
            source_manifest_sha256=SPECS[DATASET][0],
            project_metadata_images=project.images,project_metadata_splits=project.splits,
            search_unique_images=len(remote),search_splits=dict(Counter(r["split"] for r in remote)),
            source_splits=dict(Counter(r["split"] for r in local)),source_support=counts(local),search_support=counts(remote),
            byte_duplicate_groups=pairs(bytegroups),decoded_rgb_duplicate_groups=pairs(pixelgroups),
            missing_class_profiles=[dict(split=k[0],classes=dict(zip(CLASSES,k[1])),count=v) for k,v in missing.items()],
            extra_class_profiles=[dict(split=k[0],classes=dict(zip(CLASSES,k[1])),count=v) for k,v in extra.items()],
            filename_alias_signature_matched=sum(min(len(v),byname[k]) for k,v in bylocal.items()),
            candidate_count=len(candidates),candidate_image_sha256=[r["sha"] for r in candidates[:30]],
            candidate_identity_confirmed=False,remote_pixel_identity_verified=False,remote_geometry_verified=False,training_gate="BLOCKED_PENDING_ROUNDTRIP")
        save()
    except Exception as e:
        report["error_type"]=type(e).__name__;save();raise SystemExit(1)
if __name__=="__main__":main()
