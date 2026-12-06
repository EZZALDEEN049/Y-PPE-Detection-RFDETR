#!/usr/bin/env python3
"""Stage 12 recovery: independent exact Y-PPE rebuild and C-PPE archive inspection.
No training, inference, image publication, test-membership changes or substitution.
"""
import argparse, csv, hashlib, json, math, os, shutil, subprocess, sys, urllib.request, zipfile
from collections import Counter
from pathlib import Path, PurePosixPath
from cpu_preflight import CLASSES, SPECS, require, sha, recorded_support

REPO=Path(__file__).resolve().parents[2]
PY=sys.executable
OLD_C_SHA="bef8dcb599aa4e9d9f5e602cb6fa7143d3c84d7f6a0ff40463d7f2a4c2632ccc"
C_URL="https://github.com/ultralytics/assets/releases/download/v0.0.0/construction-ppe.zip"
IMG={".jpg",".jpeg",".png",".bmp",".tif",".tiff",".webp"}

def run(*args):
    subprocess.run(args,check=True,cwd=REPO)

def verify_y_data(root,out):
    import yaml
    recorded=recorded_support()
    reports=[]
    for name,(fp,splits,n) in SPECS.items():
        if name != 'Y-PPE-h9-v2': continue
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
    (out/"dataset_preflight.json").write_text(json.dumps(dict(status="PASS_Y_DATASET_INTEGRITY_ONLY",datasets=reports,weights_checked=False,training_started=False),indent=2))
    print("PASS_Y_DATASET_INTEGRITY_ONLY")


def rebuild_y(out, evidence):
    out.mkdir(parents=True,exist_ok=False)
    meta=out/"meta";meta.mkdir()
    stage2=REPO/"cross_domain_reliability/stage2_data_audit"
    stage3=REPO/"cross_domain_reliability/stage3_semantic_harmonization"
    stage45=REPO/"cross_domain_reliability/stage4_5_label_completeness"
    # 1) Reconstruct audited clean Y-PPE Version 2.
    y_download = out / "downloads" / "y_ppe"
    run(PY, str(stage2 / "download_roboflow_dataset.py"),
        "--workspace", "master-fylfq", "--project", "altayyar-0oflt-lafos-qqauz-ty5nh",
        "--version", "2", "--format", "yolov11", "--out", str(y_download),
        "--metadata-out", str(meta / "y_download_metadata.json"))
    y_src = Path(json.loads((meta / "y_download_metadata.json").read_text(encoding="utf-8"))["dataset_location"])
    y_clean = out / "clean" / "Y-PPE"
    run(PY, str(stage2 / "apply_y_ppe_stage2_corrections.py"),
        "--root", str(y_src), "--out", str(y_clean),
        "--file-manifest", str(stage2 / "results" / "Y-PPE_v2_conservative_file_correction_manifest_2026-09-19.csv"),
        "--near-box-manifest", str(stage2 / "results" / "Y-PPE_v2_near_box_removal_manifest_2026-09-19.csv"),
        "--expected-exclusions", "39", "--expected-exact-row-removals", "68",
        "--expected-near-box-removals", "1", "--summary-out", str(meta / "y_stage2_correction_summary.json"))
    y_yaml_candidates = list(y_clean.rglob("data.yaml")) + list(y_clean.rglob("dataset.yaml"))
    if not y_yaml_candidates:
        raise SystemExit("Could not locate cleaned Y-PPE data.yaml")
    y_clean_yaml = y_yaml_candidates[0]


    y_audit=out/"stage45_audit"/"Y-PPE"
    run(PY,str(stage45/"stage4_5_label_completeness_audit.py"),
        "--dataset","Y-PPE","--root",str(y_clean),"--names-yaml",str(y_clean_yaml),
        "--splits","train:train,val:valid,test:test","--out",str(y_audit))
    y_corrected=out/"clean_stage45"/"Y-PPE"
    run(PY,str(stage45/"apply_stage4_5_conservative_filter.py"),
        "--root",str(y_clean),"--splits","train:train,val:valid,test:test",
        "--risk-csv",str(y_audit/"image_risk_table.csv"),"--out",str(y_corrected),
        "--summary-out",str(meta/"y_stage45_policy_summary.json"),
        "--exclusion-manifest-out",str(meta/"y_stage45_exclusion_manifest.csv"),
        "--expected-exclusions","510")
    h9=out/"h9_v2"
    run(PY,str(stage3/"build_harmonized_detection_dataset.py"),
        "--root",str(y_corrected),"--data-yaml",str(y_clean_yaml),
        "--ontology",str(stage3/"ontology_frozen_v1.yaml"),"--dataset-key","Y-PPE",
        "--splits","train:train,valid:val,test:test","--out",str(h9/"Y-PPE-h9-v2"),
        "--summary-out",str(meta/"y_h9_v2_summary.json"))
    verify_y_data(h9,evidence)

def inspect_c(out,evidence):
    out.mkdir(parents=True,exist_ok=False)
    archive=out/"construction-ppe.zip"
    req=urllib.request.Request(C_URL,headers={"User-Agent":"Stage2-Audit/1.0"})
    with urllib.request.urlopen(req,timeout=120) as r, archive.open("xb") as f:
        shutil.copyfileobj(r,f)
    digest=sha(archive)
    layouts=Counter()
    by_split={"train":set(),"val":set(),"test":set()}
    label_by_split={s:set() for s in by_split}
    ambiguous=0; image_total=0; label_total=0
    with zipfile.ZipFile(archive) as z:
        for item in z.infolist():
            if item.is_dir():continue
            p=PurePosixPath(item.filename)
            parts=p.parts
            if p.is_absolute() or ".." in parts:
                raise ValueError("unsafe archive path")
            kind="images" if p.suffix.lower() in IMG else "labels" if p.suffix.lower()==".txt" else None
            if kind is None:continue
            if kind=="images":image_total+=1
            else:label_total+=1
            if len(parts)<3:continue
            a,b=parts[-3:-1]
            if a==kind: split=b;layout="kind/split"
            elif b==kind:split=a;layout="split/kind"
            else:continue
            split="val" if split in {"valid","validation"} else split
            if split not in by_split:continue
            layouts[(layout,split,kind)]+=1
            target=by_split if kind=="images" else label_by_split
            if p.name in target[split]:ambiguous+=1
            target[split].add(p.name)
    results=REPO/"cross_domain_reliability/stage2_data_audit/results"
    exclude=results/"Construction-PPE_conservative_file_correction_manifest_2026-09-20.csv"
    orphan=results/"Construction-PPE_orphan_label_removal_manifest_2026-09-20.csv"
    with exclude.open(newline="",encoding="utf-8") as f:
        ex=list(csv.DictReader(f))
    with orphan.open(newline="",encoding="utf-8") as f:
        orph=list(csv.DictReader(f))
    report=dict(status="UPSTREAM_ARCHIVE_INSPECTED_NOT_APPROVED_FOR_EXPERIMENTS",
      sha256=digest,historical_sha256=OLD_C_SHA,archive_matches_historical=(digest==OLD_C_SHA),
      archive_bytes=archive.stat().st_size,archive_image_files=image_total,archive_txt_files=label_total,
      recognized_layout_counts=[dict(layout=k[0],split=k[1],kind=k[2],count=v) for k,v in sorted(layouts.items())],
      recognized_unique_image_names={k:len(v) for k,v in by_split.items()},
      recognized_unique_label_names={k:len(v) for k,v in label_by_split.items()},
      historical_expected_images={"train":1132,"val":143,"test":141},
      historical_exclusion_images_found=sum(r["file"].strip() in by_split[r["split"].strip()] for r in ex),
      historical_exclusion_images_total=len(ex),
      historical_orphan_labels_found=sum(r["label_file"].strip() in label_by_split[r["split"].strip()] for r in orph),
      historical_orphan_labels_total=len(orph),duplicate_names_within_split=ambiguous,
      frozen_derivative_verified=False,training_started=False)
    (evidence/"construction_archive_probe.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=("y","c"))
    p.add_argument("--work",type=Path,required=True)
    p.add_argument("--evidence",type=Path,required=True)
    a=p.parse_args()
    a.evidence.mkdir(parents=True,exist_ok=False)
    if a.mode=="y": rebuild_y(a.work,a.evidence)
    else: inspect_c(a.work,a.evidence)
if __name__=="__main__":main()
