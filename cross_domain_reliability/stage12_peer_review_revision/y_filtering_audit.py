#!/usr/bin/env python3
"""Post-review diagnostic of Y-PPE selection effects, without model inference."""
import argparse,csv,hashlib,json,sys
from collections import Counter
from pathlib import Path
from recovery_probe import rebuild_y,run,REPO
from cpu_preflight import CLASSES,require,csv_rows,SOURCE

def manifest(root):
    rows=list(map(json.loads,(root/"manifest.jsonl").read_text().splitlines()))
    d={(r["split"],r["image"]):r for r in rows}
    require(len(d)==len(rows),"duplicate manifest keys")
    return d

def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    rebuild_y(a.work,a.out)
    pre=a.work/"h9_keep_all"
    post=a.work/"h9_v2"/"Y-PPE-h9-v2"
    clean=a.work/"clean"/"Y-PPE"
    names=list(clean.rglob("data.yaml"))+list(clean.rglob("dataset.yaml"))
    require(len(names)>0,"missing source YAML")
    stage3=REPO/"cross_domain_reliability/stage3_semantic_harmonization"
    run(sys.executable,str(stage3/"build_harmonized_detection_dataset.py"),
        "--root",str(clean),"--data-yaml",str(names[0]),
        "--ontology",str(stage3/"ontology_frozen_v1.yaml"),"--dataset-key","Y-PPE",
        "--splits","train:train,valid:val,test:test","--out",str(pre),
        "--summary-out",str(a.work/"meta"/"y_keep_all_summary.json"))
    before,after=manifest(pre),manifest(post)
    require(set(after)<=set(before),"unexpected new image")
    for k,r in after.items():
        require(all(r[x]==before[k][x] for x in ("image_sha256","label_sha256","retained_instances")),"retained bytes changed")
    require(Counter(k[0] for k in before)=={"train":1595,"val":459,"test":234},"before counts drift")
    require(len(before)-len(after)==510,"exclusions drift")
    counts=Counter(); images=Counter(); sizes=Counter(); empty=Counter(); image_totals=Counter()
    for (s,name),r in before.items():
        grp="retained" if (s,name) in after else "excluded"
        image_totals[s,grp]+=1
        seen=set()
        for line in (pre/"labels"/s/r["label"]).read_text().splitlines():
            if not line.strip():continue
            c,x,y,w,h=map(float,line.split());c=int(c);seen.add(c);counts[s,grp,c]+=1
            area=w*h;size="small" if area<.01 else "medium" if area<.1 else "large"
            sizes[s,grp,c,size]+=1
        if not seen:empty[s,grp]+=1
        for c in seen:images[s,grp,c]+=1
    expected={r["class"]:(int(r["stage4_count"]),int(r["final_v2_count"])) for r in csv_rows(SOURCE/"stage11c_class_counts_before_after.csv") if r["dataset"]=="Y-PPE"}
    for c,n in enumerate(CLASSES):
        b=sum(counts[s,g,c] for s in ("train","val","test") for g in ("retained","excluded"))
        k=sum(counts[s,"retained",c] for s in ("train","val","test"))
        require((b,k)==expected[n],"historical class total drift")
    rows=[]
    for s in ("train","val","test"):
        for c,n in enumerate(CLASSES):
            r=counts[s,"retained",c];e=counts[s,"excluded",c]
            rows.append(dict(split=s,category=n,objects_before=r+e,objects_retained=r,objects_excluded=e,
                object_exclusion_pct=100*e/(r+e) if r+e else None,
                positive_images_before=images[s,"retained",c]+images[s,"excluded",c],
                positive_images_retained=images[s,"retained",c],positive_images_excluded=images[s,"excluded",c],
                **{f"{g}_{z}":sizes[s,g,c,z] for g in ("retained","excluded") for z in ("small","medium","large")}))
    with (a.out/"y_filtering_by_split_class.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    # Separate image-wide sample, selected without conditioning on class presence.
    sample=[];sample_counts=[]
    for s in ("train","val","test"):
        keys=sorted((k for k in after if k[0]==s),key=lambda k:hashlib.sha256(f"20261208|{k[0]}|{k[1]}".encode()).hexdigest())[:30]
        sample.extend(keys);sample_counts.append(dict(split=s,selected=len(keys)))
    report=dict(status="PASS_Y_FILTERING_COMPOSITION_ONLY",retained_bytes_identical=True,
        prefilter_images=len(before),retained_images=len(after),excluded_images=len(before)-len(after),
        prefilter_objects=sum(counts.values()),retained_objects=sum(v for (s,g,c),v in counts.items() if g=="retained"),
        excluded_empty_images_by_split={s:empty[s,"excluded"] for s in ("train","val","test")},
        unconditioned_visual_sample_plan=sample_counts,sample_seed=20261208,
        sample_sha256=hashlib.sha256(json.dumps(sample,separators=(",",":")).encode()).hexdigest(),
        visual_review_completed=False,performance_sensitivity_tested=False)
    (a.out/"y_filtering_summary.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
    print(json.dumps([r for r in rows if r["category"].startswith("no_")],indent=2))
if __name__=="__main__":main()
