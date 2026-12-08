#!/usr/bin/env python3
"""Prepare deterministic private human-review packets; never fabricate judgments."""
import argparse,csv,hashlib,html,json
from collections import Counter,defaultdict
from pathlib import Path
from PIL import Image,ImageDraw
from cpu_preflight import CLASSES,require,sha
from recovery_probe import rebuild_y,verify_y_data

def digest(x):return hashlib.sha256(json.dumps(x,separators=(",",":")).encode()).hexdigest()
def write_csv(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def prepare(root,evidence,private=None):
    rows=list(map(json.loads,(root/"manifest.jsonl").read_text().splitlines()))
    bykey={(r["split"],r["image"]):r for r in rows}
    labels={k:[tuple(map(float,l.split())) for l in (root/"labels"/k[0]/r["label"]).read_text().splitlines() if l.strip()] for k,r in bykey.items()}
    pos=[];un=[];plan=[]
    for s in ("train","val","test"):
        for c in (6,7,8):
            ks=[k for k in bykey if k[0]==s and any(int(b[0])==c for b in labels[k])]
            chosen=sorted(ks,key=lambda k:hashlib.sha256(f"20261207|{s}|{c}|{k[1]}".encode()).hexdigest())[:30]
            pos.extend((s,c,k[1]) for k in chosen)
            plan.append(dict(split=s,category=CLASSES[c],eligible_images=len(ks),selected_images=len(chosen)))
        chosen=sorted((k for k in bykey if k[0]==s),key=lambda k:hashlib.sha256(f"20261208|{k[0]}|{k[1]}".encode()).hexdigest())[:30]
        un.extend(chosen)
    require(len(pos)==231 and len(un)==90 and digest(pos)=="617a315b92b681a3243b1940d9d9d7a7498e706a18d677c84125ae510080f3ef","sample drift")
    duplicate=[k for k,r in bykey.items() if r["image_sha256"]=="51d0de764c819fd10245cab94f20c581109bd9521394cf66874ab9b96f3f7adf"]
    require(len(duplicate)==2 and all(k[0]=="train" for k in duplicate),"duplicate drift")
    ordinary=set((s,n) for s,c,n in pos)|set(un)
    keys=sorted(ordinary,key=lambda k:hashlib.sha256(f"blind-review|{k[0]}|{k[1]}".encode()).hexdigest())
    ids={k:f"Y{idx+1:04d}" for idx,k in enumerate(keys)}
    summary=dict(status="PASS_REVIEW_PACKET_PREPARATION_ONLY",positive_stratum_memberships=len(pos),unconditioned_memberships=len(un),
      unique_sample_records=len(keys),positive_plan=plan,positive_sample_sha256=digest(pos),unconditioned_sample_sha256=digest(un),
      overlapping_records=len(set((s,n) for s,c,n in pos)&set(un)),duplicate_case_records=len(duplicate),
      human_review_completed=False,reviewer_agreement_estimated=False,construction_ppe_review_completed=False,raw_data_published=False)
    # CI publishes only aggregate summary. Private packet requires explicit local path.
    if private:
        private=private.resolve()
        require(not private.exists(),"private output already exists")
        private.mkdir(parents=True);(private/"raw").mkdir();(private/"overlay").mkdir()
        index=[];form=[]
        for k in keys:
            i=ids[k];r=bykey[k]
            with Image.open(root/"images"/k[0]/k[1]) as original:im=original.convert("RGB")
            im.save(private/"raw"/(i+".png"))
            d=ImageDraw.Draw(im);w,h=im.size
            for n,(c,x,y,bw,bh) in enumerate(labels[k],1):
                xx=(x-bw/2)*w;yy=(y-bh/2)*h
                d.rectangle((xx,yy,(x+bw/2)*w,(y+bh/2)*h),outline="yellow",width=2)
                d.text((max(0,xx),max(0,yy-11)),f"{n}:{CLASSES[int(c)]}",fill="yellow",stroke_width=1,stroke_fill="black")
            im.save(private/"overlay"/(i+".png"))
            index.append(dict(audit_id=i,split=k[0],filename=k[1],unconditioned=int(k in un),positive_strata=";".join(CLASSES[c] for s,c,n in pos if (s,n)==k)))
            for c in CLASSES[6:]:form.append(dict(audit_id=i,category=c,visible_absence_count="",visible_presence_count="",not_assessable_count="",label_wrong_state_count="",label_wrong_region_count="",missing_visible_absence_count="",ambiguous_count="",notes=""))
        write_csv(private/"PRIVATE_sample_key.csv",index)
        for reviewer in ("A","B"):
            write_csv(private/f"reviewer_{reviewer}_blank.csv",form)
            write_csv(private/f"reviewer_{reviewer}_duplicate_blank.csv",[dict(case="duplicate",alternative=x,box1_judgment="",box2_judgment="",reason="") for x in ("A","B")])
        # Separate duplicate case, blinded to platform retention. Do not rank or choose labels automatically.
        dup=sorted(duplicate,key=lambda k:hashlib.sha256(f"duplicate-blind|{k[1]}".encode()).hexdigest())
        dupmap=[]
        for letter,k in zip(("A","B"),dup):
            with Image.open(root/"images"/k[0]/k[1]) as original:im=original.convert("RGB")
            d=ImageDraw.Draw(im);w,h=im.size
            for j,(c,x,y,bw,bh) in enumerate(labels[k],1):
                d.rectangle(((x-bw/2)*w,(y-bh/2)*h,(x+bw/2)*w,(y+bh/2)*h),outline="yellow",width=2)
                d.text(((x-bw/2)*w,(y-bh/2)*h),str(j),fill="yellow",stroke_width=1,stroke_fill="black")
            im.save(private/"overlay"/f"duplicate_{letter}.png");dupmap.append(dict(alternative=letter,source_filename=k[1]))
        write_csv(private/"PRIVATE_duplicate_key.csv",dupmap)
        for mode in ("raw","overlay"):
            parts=["<!doctype html><meta charset='utf-8'><title>Private "+mode+" review</title><style>body{font:16px sans-serif;max-width:1000px;margin:auto}img{max-width:95%;height:auto}section{border-bottom:1px solid #aaa;padding:15px}</style><h1>Private "+mode+" review</h1><p>Record decisions in your own reviewer CSV. No model predictions are shown. Do not publish this packet.</p>"]
            for k in keys:
                i=ids[k];parts.append(f"<section><h2>{i}</h2><img loading='lazy' src='{mode}/{i}.png'></section>")
            if mode=="overlay":
                for letter in ("A","B"):parts.append(f"<section><h2>Duplicate alternative {letter}</h2><img src='overlay/duplicate_{letter}.png'></section>")
            (private/f"{mode}_review.html").write_text("\n".join(parts))
        summary["private_packet_generated"]=True
    else:summary["private_packet_generated"]=False
    (evidence/"manual_review_plan.json").write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
def main():
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument("--work",type=Path);g.add_argument("--root",type=Path)
    p.add_argument("--out",type=Path,required=True);p.add_argument("--private-review-dir",type=Path);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    if a.work:rebuild_y(a.work,a.out);root=a.work/"h9_v2"/"Y-PPE-h9-v2"
    else:root=a.root;verify_y_data(root.parent,a.out);require(root.name=="Y-PPE-h9-v2","root identity")
    prepare(root,a.out,a.private_review_dir)
if __name__=="__main__":main()
