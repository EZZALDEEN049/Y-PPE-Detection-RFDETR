#!/usr/bin/env python3
"""Structural annotation audit of the verified Y-PPE derivative.
No semantic adjudication, model inference, label changes, or image publication.
"""
import argparse, json, hashlib, statistics, csv
from collections import Counter, defaultdict
from pathlib import Path
from recovery_probe import rebuild_y
from cpu_preflight import CLASSES, require

PAIRS=[(1,6),(2,7),(4,8)]
SPLITS=("train","val","test")
SEED=20261207
def iou(a,b):
    x,y,w,h=a; X,Y,W,H=b
    i=max(0,min(x+w/2,X+W/2)-max(x-w/2,X-W/2))*max(0,min(y+h/2,Y+H/2)-max(y-h/2,Y-H/2))
    return i/(w*h+W*H-i) if i else 0.0
def area_bin(a):
    return "small" if a<.01 else "medium" if a<.1 else "large"
def audit(root,out):
    manifest=list(map(json.loads,(root/"manifest.jsonl").read_text().splitlines()))
    support=Counter(); positive_images=Counter(); bins=Counter(); areas=defaultdict(list)
    duplicates=Counter(); paircounts=Counter(); pairimages=Counter(); cooccur=Counter()
    candidates=defaultdict(list); hash_splits=defaultdict(set)
    for row in manifest:
        s=row["split"]; name=row["image"]; hash_splits[row["image_sha256"]].add(s)
        labels=defaultdict(list)
        for line in (root/"labels"/s/row["label"]).read_text().splitlines():
            if not line.strip():continue
            a=line.split(); c=int(float(a[0])); box=tuple(map(float,a[1:]))
            labels[c].append(box); support[s,c]+=1
            area=box[2]*box[3]; bins[s,c,area_bin(area)]+=1; areas[s,c].append(area)
        for c,boxes in labels.items():
            positive_images[s,c]+=1
            duplicates[s,c]+=len(boxes)-len(set(boxes))
            if c in (6,7,8):
                rank=hashlib.sha256(f"{SEED}|{s}|{c}|{name}".encode()).hexdigest()
                candidates[s,c].append((rank,name))
        for a,b in PAIRS:
            if a in labels and b in labels:cooccur[s,a,b]+=1
            n=sum(iou(x,y)>=.5 for x in labels[a] for y in labels[b])
            paircounts[s,a,b]+=n
            pairimages[s,a,b]+=int(n>0)
    rows=[]
    for s in SPLITS:
        for c,name in enumerate(CLASSES):
            vals=areas[s,c]
            rows.append(dict(split=s,category=name,instances=support[s,c],images_with_class=positive_images[s,c],small=bins[s,c,"small"],medium=bins[s,c,"medium"],large=bins[s,c,"large"],median_normalized_area=statistics.median(vals) if vals else None,exact_duplicate_rows=duplicates[s,c]))
    pairs=[dict(split=s,ppe=CLASSES[a],negative=CLASSES[b],cooccurrence_images=cooccur[s,a,b],iou_ge_050_pairs=paircounts[s,a,b],flagged_images=pairimages[s,a,b]) for s in SPLITS for a,b in PAIRS]
    samples=[]; sample_keys=[]
    for s in SPLITS:
        for c in (6,7,8):
            # Sample at most 30 class-positive images per stratum, not objects.
            chosen=sorted(candidates[s,c])[:30]
            samples.append(dict(split=s,category=CLASSES[c],eligible_images=len(candidates[s,c]),selected_images=len(chosen)))
            sample_keys.extend((s,c,name) for _,name in chosen)
    # Publish no image filenames; the sample is reproducible from verified data.
    sample_digest=hashlib.sha256(json.dumps(sample_keys,separators=(",",":")).encode()).hexdigest()
    report=dict(status="PASS_STRUCTURAL_AUDIT_ONLY",dataset="Y-PPE-h9-v2",images=len(manifest),instances=sum(support.values()),cross_split_exact_image_hash_groups=sum(len(v)>1 for v in hash_splits.values()),class_support=rows,opposite_state_overlap_flags=pairs,visual_sample_plan=samples,visual_sample_sha256=sample_digest,visual_sample_seed=SEED,visual_review_completed=False,semantic_equivalence_established=False,training_started=False)
    require(report["images"]==1778 and report["instances"]==9471,"support drift")
    (out/"y_annotation_structural_audit.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))
def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    rebuild_y(a.work,a.out)
    audit(a.work/"h9_v2"/"Y-PPE-h9-v2",a.out)
if __name__=="__main__":main()
