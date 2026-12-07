#!/usr/bin/env python3
"""Round-trip check of diagnostic version 1; no training or new uploads."""
import argparse,hashlib,json,math,os
from collections import Counter,defaultdict
from pathlib import Path
from PIL import Image
import yaml
from roboflow import Roboflow
from recovery_probe import rebuild_y,IMG
from cpu_preflight import CLASSES,SPECS,require,sha
DEST="softyyemen/y-ppe-h9-v2-research"
NAME="Y-PPE-h9-v2"
TOL=1e-5 # prospective diagnostic tolerance in normalized YOLO coordinates; not byte identity

def pixels(p):
    with Image.open(p) as im:
        rgb=im.convert("RGB")
        return hashlib.sha256(str(rgb.size).encode()+rgb.tobytes()).hexdigest()

def boxes(p,names):
    result=[]
    for line in p.read_text().splitlines():
        if not line.strip():continue
        q=line.split();require(len(q)==5,"invalid YOLO row")
        k=int(q[0]);require(0<=k<len(names),"class id invalid")
        v=tuple(map(float,q[1:]));x,y,w,h=v
        require(all(map(math.isfinite,v)) and w>0 and h>0 and min(x-w/2,y-h/2)>=-1e-5 and max(x+w/2,y+h/2)<=1+1e-5,"geometry invalid")
        result.append((names[k],v))
    return result

def same(a,b):
    if len(a)!=len(b):return False
    edges=[[j for j,(d,w) in enumerate(b) if c==d and max(abs(x-y) for x,y in zip(v,w))<=TOL] for c,v in a]
    assigned={}
    def visit(i,seen):
        for j in edges[i]:
            if j in seen:continue
            seen.add(j)
            if j not in assigned or visit(assigned[j],seen):
                assigned[j]=i;return True
        return False
    return all(visit(i,set()) for i in range(len(a)))

def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    report=dict(status="PREFLIGHT",destination=DEST,version=1,training_started=False,new_upload=False,normalized_box_tolerance=TOL)
    def save():(a.out/"roundtrip_export_report.json").write_text(json.dumps(report,indent=2))
    save()
    try:
        rebuild_y(a.work,a.out)
        root=a.work/"h9_v2"/NAME
        groups=defaultdict(list);source_counts=Counter()
        for r in map(json.loads,(root/"manifest.jsonl").read_text().splitlines()):
            s=r["split"]
            if s not in ("train","val"):continue
            ip=root/"images"/s/r["image"];lp=root/"labels"/s/r["label"]
            groups[s,pixels(ip)].append(dict(sha=sha(ip),boxes=boxes(lp,CLASSES)))
            source_counts[s]+=1
        require(dict(source_counts)=={"train":1236,"val":356},"source split drift")
        rf=Roboflow(api_key=os.environ["ROBOFLOW_API_KEY"])
        project=rf.workspace("softyyemen").project("y-ppe-h9-v2-research")
        require(project.id==DEST and project.annotation=="yppe-h9-v2-stage12dr-frozen","project mismatch")
        v=project.version(1)
        require(str(v.id).endswith("/1") and int(v.images)==1591,"version identity/count mismatch")
        require(v.splits.get("train")==1235 and v.splits.get("valid")==356 and not v.splits.get("test",0),"version split mismatch")
        export=Path(v.download("yolov11",location=str(a.work/"remote_export")).location)
        cfg=yaml.safe_load((export/"data.yaml").read_text())
        names=cfg["names"]
        if isinstance(names,dict):names=[names[k] if k in names else names[str(k)] for k in range(len(names))]
        require(len(names)==9 and set(names)==set(CLASSES),"export ontology mismatch")
        remaining={k:list(x) for k,x in groups.items()}
        rc=Counter();support=Counter();exact_bytes=0;pixel_match=0;geometry_match=0;unmatched=0;geometry_mismatch=0
        for split,s in (("train","train"),("valid","val")):
            images=export/split/"images";labels=export/split/"labels"
            require(images.is_dir() and labels.is_dir(),"export split layout")
            files=[f for f in images.iterdir() if f.is_file() and f.suffix.lower() in IMG]
            require({f.stem for f in files}=={f.stem for f in labels.glob("*.txt")} and len({f.stem for f in files})==len(files),"image-label pairing drift")
            for ip in files:
                rc[s]+=1
                b=boxes(labels/(ip.stem+".txt"),names)
                for c,_ in b:support[s,c]+=1
                k=s,pixels(ip);options=remaining.get(k,[])
                if not options:unmatched+=1;continue
                pixel_match+=1
                matches=[i for i,r in enumerate(options) if same(r["boxes"],b)]
                if not matches:geometry_mismatch+=1;continue
                # Prefer exact file bytes when there are duplicate pixel candidates.
                i=next((i for i in matches if options[i]["sha"]==sha(ip)),matches[0])
                r=options.pop(i);geometry_match+=1
                if r["sha"]==sha(ip):exact_bytes+=1
        require(dict(rc)=={"train":1235,"val":356},"export counts mismatch")
        require(not any(f.is_file() and f.suffix.lower() in IMG for f in (export/"test").rglob("*")),"unexpected test export")
        leftovers=[(k,r) for k,rs in remaining.items() for r in rs]
        duplicate_only=False
        if len(leftovers)==1:
            k,r=leftovers[0]
            duplicate_only=(k[0]=="train" and len(groups[k])==2 and all(x["sha"]==r["sha"] and same(x["boxes"],r["boxes"]) for x in groups[k]))
        verified=geometry_match==1591 and unmatched==0 and geometry_mismatch==0 and duplicate_only
        report.update(status="PASS_DERIVED_DEDUPLICATED_CONTENT_ONLY" if verified else "BLOCKED_ROUNDTRIP_DIFFERENCE",
            source_counts=dict(source_counts),export_counts=dict(rc),export_class_support={s:{c:support[s,c] for c in CLASSES} for s in rc},
            exact_image_byte_matches=exact_bytes,matched_decoded_pixels=pixel_match,matched_pixel_and_geometry=geometry_match,
            unmatched_export_pixels=unmatched,geometry_mismatch=geometry_mismatch,unmatched_source_images=len(leftovers),
            sole_remaining_source_is_identical_training_duplicate=duplicate_only,source_manifest_sha256=SPECS[NAME][0],
            full_historical_dataset_equivalent=False,training_gate="PENDING_PROTOCOL_COST_AND_CHECKPOINT_APPROVAL" if verified else "BLOCKED")
        save()
        require(verified,"roundtrip not verified")
    except Exception as e:
        report["error_type"]=type(e).__name__;save();raise SystemExit(1)
if __name__=="__main__":main()
