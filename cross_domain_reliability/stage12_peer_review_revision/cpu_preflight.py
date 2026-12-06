#!/usr/bin/env python3
"""Stage 12 CPU evidence checks. Never train, infer, or export images/labels."""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

CLASSES = ["person","helmet","gloves","vest","boots","goggles","no_helmet","no_gloves","no_boots"]
SAFETY = CLASSES[6:]
SPECS = {
 "Y-PPE-h9-v2": ("82c08766d5c5e50e93d41d21c4751fd686a3932ea6a8cb24ffd2838d9e30fba8", {"train":1236,"val":356,"test":186},9471),
 "Construction-PPE-h9-v2": ("59469299ba67355dbcb0e725851f73d244a7ad6e93522d44601be3c8323d3c14", {"train":1046,"val":132,"test":138},9514),
}
PRE = {"Y-PPE":(1595,459,234),"Construction-PPE":(1077,134,141)}
SOURCE = Path(__file__).resolve().parents[1]/"stage11_major_revision"

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def sha(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""):
            h.update(block)
    return h.hexdigest()

def csv_rows(p):
    with p.open(newline="",encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def write_csv(p, rows):
    require(bool(rows),"empty output")
    with p.open("x",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def recorded_support():
    counts={}
    for r in csv_rows(SOURCE/"stage11c_final_class_counts_by_split.csv"):
        key=(r["dataset"],r["split"],r["class"])
        require(key not in counts,"duplicate support row")
        counts[key]=int(r["instances"])
    expected={(d,s,c) for d,(_,splits,_) in SPECS.items() for s in splits for c in CLASSES}
    require(set(counts)==expected and min(counts.values())>=0,"support matrix mismatch")
    for d,(_,_,n) in SPECS.items():
        require(sum(v for k,v in counts.items() if k[0]==d)==n,"support total mismatch")
    return counts

def aggregates(out):
    support=recorded_support()
    images=[]
    for d,(_,splits,_) in SPECS.items():
        raw=d.removesuffix("-h9-v2")
        pairs=list(zip(PRE[raw],splits.values()))
        for s,(b,a) in zip([*splits,"all"],pairs+[(sum(b for b,a in pairs),sum(a for b,a in pairs))]):
            images.append(dict(dataset=raw,split=s,before=b,after=a,excluded=b-a,excluded_pct=100*(b-a)/b))
    write_csv(out/"image_selection.csv",images)
    class_rows=[]; seen=set()
    for r in csv_rows(SOURCE/"stage11c_class_counts_before_after.csv"):
        d=r["dataset"]; c=r["class"]; b=int(r["stage4_count"]); a=int(r["final_v2_count"])
        require(d in PRE and c in CLASSES and (d,c) not in seen,"invalid class row")
        seen.add((d,c))
        require(0<=a<=b and b>0 and a==sum(support[d+"-h9-v2",s,c] for s in ("train","val","test")),"class totals inconsistent")
        class_rows.append(dict(dataset=d,category=c,before=b,after=a,excluded=b-a,excluded_pct=100*(b-a)/b))
    require(len(seen)==18,"incomplete class matrix")
    write_csv(out/"class_selection.csv",class_rows)
    rows=[]; seen=set()
    for r in csv_rows(SOURCE/"stage11e_image_cluster_bootstrap_safety_ci.csv"):
        if r["metric"]!="consensus_fn_rate": continue
        d=r["direction"]; c=r["class"]; n=int(r["n_gt_objects"]); m=int(r["n_images_with_class"]); p=float(r["point_estimate"])
        require(d in ("Y_to_C","C_to_Y") and c in SAFETY and (d,c) not in seen,"unexpected consensus row")
        seen.add((d,c))
        target="Construction-PPE-h9-v2" if d=="Y_to_C" else "Y-PPE-h9-v2"
        require(n==support[target,"test",c] and 0<m<=n and 0<=p<=1,"denominator mismatch")
        k=round(p*n)
        require(math.isclose(p,k/n,abs_tol=1e-10),"noninteger consensus count")
        if k==n:
            # For k=m successes out of m independent Bernoulli trials, exact two-sided CP lower = (alpha/2)^(1/m).
            rows.append(dict(direction=d,category=c,objects=n,consensus_missed=k,positive_images=m,
              images_all_objects_consensus_missed=m,image_endpoint=1.0,image_cp95_lower=0.025**(1/m),
              image_cp95_upper=1.0,object_ci="NOT_ESTIMATED_AT_BOUNDARY",
              assumption="independent exchangeable class-positive images; fixed models; scene dependence unresolved"))
    require(len(seen)==6 and len(rows)==2 and {r["positive_images"] for r in rows}=={5,15},"unexpected boundary support")
    write_csv(out/"image_boundary.csv",rows)
    print("PASS_RECORDED_AGGREGATES_ONLY")

def verify_data(root,out):
    import yaml
    recorded=recorded_support()
    reports=[]
    for name,(fp,splits,n) in SPECS.items():
        d=root/name; man=d/"manifest.jsonl"
        require(sha(man)==fp,"manifest fingerprint mismatch")
        cfg=yaml.safe_load((d/"data.yaml").read_text())
        require(cfg["names"]==CLASSES and cfg["nc"]==9 and cfg["path"]==".","ontology mismatch")
        require(all(cfg[s]=="images/"+s for s in splits),"split YAML mismatch")
        seen=set(); labs=set(); counts=Counter(); support=Counter()
        for r in map(json.loads,man.read_text().splitlines()):
            s,i,l=r["split"],r["image"],r["label"]
            require(s in splits and Path(i).name==i and Path(l).name==l and Path(i).stem==Path(l).stem,"unsafe manifest row")
            require((s,i) not in seen and (s,l) not in labs,"duplicate manifest row")
            seen.add((s,i)); labs.add((s,l))
            ip=d/"images"/s/i; lp=d/"labels"/s/l
            require(sha(ip)==r["image_sha256"] and sha(lp)==r["label_sha256"],"file digest mismatch")
            lines=[x.split() for x in lp.read_text().splitlines() if x.strip()]
            require(len(lines)==r["retained_instances"] and bool(lines),"instance count mismatch")
            for line in lines:
                require(len(line)==5,"invalid label row")
                c,x,y,w,h=map(float,line)
                require(all(map(math.isfinite,(c,x,y,w,h))) and c.is_integer() and 0<=c<9 and w>0 and h>0 and min(x-w/2,y-h/2)>=-1e-6 and max(x+w/2,y+h/2)<=1+1e-6,"invalid bounding box")
                support[s,CLASSES[int(c)]]+=1
            counts[s]+=1
        for s in splits:
            actual={(s,p.relative_to(d/"images"/s).as_posix()) for p in (d/"images"/s).rglob("*") if p.is_file() and p.suffix.lower() in {".jpg",".jpeg",".png",".bmp",".tif",".tiff",".webp"}}
            actual_l={(s,p.relative_to(d/"labels"/s).as_posix()) for p in (d/"labels"/s).rglob("*.txt")}
            require(actual=={x for x in seen if x[0]==s} and actual_l=={x for x in labs if x[0]==s},"unmanifested/missing files")
        require(dict(counts)==splits and sum(support.values())==n,"dataset totals mismatch")
        require(all(support[s,c]==recorded[name,s,c] for s in splits for c in CLASSES),"class support mismatch with Stage11C")
        reports.append(dict(dataset=name,manifest_sha256=fp,split_counts=splits,instances=n,all_image_and_label_hashes_verified=True))
    (out/"dataset_preflight.json").write_text(json.dumps(dict(status="PASS_DATASET_INTEGRITY_ONLY",datasets=reports,weights_checked=False,training_started=False),indent=2))
    print("PASS_DATASET_INTEGRITY_ONLY")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=("aggregates","datasets"))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data-root",type=Path)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    if a.mode=="aggregates": aggregates(a.out)
    else:
        require(a.data_root is not None,"data root required")
        verify_data(a.data_root,a.out)
if __name__=="__main__": main()
