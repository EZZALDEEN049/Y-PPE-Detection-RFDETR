#!/usr/bin/env python3
"""CPU-only format/scoring contract; synthetic fixtures, no model or dataset access."""
import math
import json
from collections import Counter
from pathlib import Path

NAMES=("Animal","Child","Face Masks","Gloves","Goggles","Hard Hat","No Face Mask","No Gloves","No Hard Hat","No Safety Attire","No Safety Boots","No Safety Vest","Pants","Persons","Safety Boots","Safety Vests","Soft Hat")
TARGETS=set(range(6,12))

def check(ok,msg):
    if not ok: raise ValueError(msg)

def box(b,w,h):
    check(len(b)==4 and all(type(x) in (float,int) and math.isfinite(x) for x in b),"invalid geometry")
    x,y,bw,bh=b
    check(w>0 and h>0 and bw>0 and bh>0 and min(x,y)>=0 and x+bw<=w+1e-9 and y+bh<=h+1e-9,"bounds")
    return x,y,bw,bh

def convert(doc):
    check({c["id"]:c["name"] for c in doc["categories"]}=={0:"objects",**{i+1:n for i,n in enumerate(NAMES)}} and len(doc["categories"])==18,"taxonomy")
    ims={i["id"]:i for i in doc["images"]}
    check(len(ims)==len(doc["images"]),"duplicate image ID")
    check(len({a["id"] for a in doc["annotations"]})==len(doc["annotations"]),"duplicate annotation ID")
    yolo={i:[] for i in ims}
    rf=[]
    segmentation_ignored_count=0
    for a in doc["annotations"]:
        check(a["image_id"] in ims and type(a["category_id"]) is int and 1<=a["category_id"]<=17,"reference/category")
        check(a.get("iscrowd",0)==0,"crowd annotations require a separately approved policy")
        # The ratified scoring/model-input scope is bbox-only. The source COCO
        # JSON is retained unchanged; segmentation is not passed to the derived
        # bbox-only YOLO/RF-DETR target views.
        if a.get("segmentation"):
            segmentation_ignored_count += 1
        im=ims[a["image_id"]];w,h=im["width"],im["height"]
        x,y,bw,bh=box(a["bbox"],w,h)
        c=a["category_id"]-1
        yolo[im["id"]].append((c,(x+bw/2)/w,(y+bh/2)/h,bw/w,bh/h))
        rf.append(dict(id=a["id"],image_id=im["id"],category_id=c,bbox=[x,y,bw,bh],area=bw*bh,iscrowd=0))
    return yolo,dict(images=list(ims.values()),categories=[dict(id=i,name=n) for i,n in enumerate(NAMES)],annotations=rf,
                     info={"evaluation_scope":"bbox-only","segmentation_ignored_count":segmentation_ignored_count,
                           "segmentation_source_policy":"original COCO source preserved; segmentation not used in derived detection targets"})

def reverse_yolo(r,w,h):
    c,x,y,bw,bh=r
    return c+1,[(x-bw/2)*w,(y-bh/2)*h,bw*w,bh*h]

def iou(a,b):
    x,y,w,h=a;X,Y,W,H=b
    i=max(0,min(x+w,X+W)-max(x,X))*max(0,min(y+h,Y+H)-max(y,Y))
    return i/(w*h+W*H-i)

def match(images,gt,pred,threshold):
    # Rows: image ID, common class index, unique record ID, xywh, score (pred only).
    # Explicit complete image roster, includes negatives; no crowd support in this prototype.
    check(len(set(images))==len(images) and len(images)>0,"roster")
    roster=set(images)
    for rows in (gt,pred):
        check(len({(r[0],r[2]) for r in rows})==len(rows),"duplicate record ID")
        for r in rows:
            check(r[0] in roster and type(r[1]) is int and 0<=r[1]<17,"image/class")
            box(r[3],640,640)
    for r in pred: check(type(r[4]) in (int,float) and math.isfinite(r[4]) and 0<=r[4]<=1,"score")
    check(0<=threshold<=1,"threshold")
    # Index once by image/class. The previous repeated full-list scans were
    # quadratic in the number of images and annotations and made full-split
    # Train/Validation metric qualification unnecessarily expensive.
    gt_by_key={}
    pred_by_key={}
    for r in gt:
        gt_by_key.setdefault((r[0],r[1]),[]).append(r)
    for r in pred:
        if r[4]>=threshold:
            pred_by_key.setdefault((r[0],r[1]),[]).append(r)
    for rows in pred_by_key.values():
        rows.sort(key=lambda r:(-r[4],r[2]))

    counts={}
    for im in images:
        for c in range(17):
            g=gt_by_key.get((im,c),[])
            p=pred_by_key.get((im,c),[])
            used=set()
            for r in p:
                cand=sorted(((iou(r[3],q[3]),q[2]) for q in g if q[2] not in used),key=lambda t:(-t[0],t[1]))
                if cand and cand[0][0]>=.5:used.add(cand[0][1])
            counts[im,c]=(len(used),len(g)-len(used),len(p)-len(used))
    return counts

def summary(images,counts):
    c={k:tuple(sum(counts[i,k][j] for i in images) for j in range(3)) for k in sorted(TARGETS)}
    tp,fn,fp=(sum(v[j] for v in c.values()) for j in range(3))
    return dict(fnr={k:(v[1]/(v[0]+v[1]) if v[0]+v[1] else None) for k,v in c.items()},fppi=fp/len(images),micro_f1=2*tp/(2*tp+fn+fp) if 2*tp+fn+fp else 0)

def select(images,gt,pred,split):
    check(split=="valid","validation only")
    rows=[]
    for i in range(1,20):
        t=i/20;s=summary(images,match(images,gt,pred,t));rows.append((t,s))
    return max(rows,key=lambda r:(r[1]["micro_f1"],-r[1]["fppi"],r[0]))

def selftest():
    from copy import deepcopy
    tests=[]
    def ok(name,condition):
        check(condition,name);tests.append(name)
    def fails(name,fn):
        try:fn()
        except ValueError:tests.append(name);return
        raise AssertionError(name)
    d=dict(categories=[dict(id=0,name="objects")]+[dict(id=i+1,name=n) for i,n in enumerate(NAMES)],
           images=[dict(id=1,width=640,height=640),dict(id=2,width=640,height=640)],
           annotations=[dict(id=i,image_id=1,category_id=i,bbox=[i+.125,2.25,20.5,30.75]) for i in range(1,18)])
    y,r=convert(d)
    ok("17 bijective categories",len(r["categories"])==17 and [a["category_id"] for a in r["annotations"]]==list(range(17)))
    ok("empty image retained",y[2]==[])
    ok("17 bbox round trips",all(reverse_yolo(row,640,640)[0]==a["category_id"] and all(abs(x-z)<1e-10 for x,z in zip(reverse_yolo(row,640,640)[1],a["bbox"])) for row,a in zip(y[1],d["annotations"])))
    ok("RF xywh unchanged",all(a["bbox"]==b["bbox"] for a,b in zip(d["annotations"],r["annotations"])))
    for name,field,val in [("unused class","category_id",0),("unknown class","category_id",18),("negative width","bbox",[0,0,-1,5]),("outside","bbox",[639,0,2,2]),("nan","bbox",[0,0,float("nan"),2]),("crowd","iscrowd",1),("orphan","image_id",99)]:
        e=deepcopy(d);e["annotations"][0][field]=val;fails(name,lambda:convert(e))
    e=deepcopy(d);e["annotations"][0]["segmentation"]=[[1,2,3,4,5,6]]
    _,bbox_only=convert(e)
    ok("valid segmentation ignored under bbox-only policy",bbox_only["info"]["segmentation_ignored_count"]==1 and "segmentation" not in bbox_only["annotations"][0])
    e=deepcopy(d);e["annotations"][1]["id"]=1;fails("duplicate annotation",lambda:convert(e))
    e=deepcopy(d);e["categories"][1]["name"]="wrong";fails("class name drift",lambda:convert(e))
    g=[(1,6,1,[0,0,10,10]),(1,7,2,[20,20,10,10])]
    p=[(1,6,10,[0,0,10,10],.9),(1,6,11,[0,0,10,10],.7),(1,8,12,[20,20,10,10],.8),(2,6,13,[0,0,10,10],.6)]
    c=match([1,2],g,p,.5);s=summary([1,2],c)
    ok("one-to-one",c[1,6]==(1,0,1))
    ok("wrong class FN",c[1,7]==(0,1,0))
    ok("wrong class FP",c[1,8]==(0,0,1))
    ok("negative image denominator",s["fppi"]==1.5)
    ok("undefined FNR",s["fnr"][9] is None)
    ok("empty image counts",len(c)==34)
    ok("IoU exact boundary",iou([0,0,10,10],[0,0,5,10])==.5)
    ok("threshold tie rule",select([1,2],g,p,"valid")[0]==.9)
    fails("test selection rejected",lambda:select([1,2],g,p,"test"))
    fails("unknown prediction class",lambda:match([1,2],g,p+[(1,17,14,[0,0,10,10],.9)],.5))
    fails("unknown prediction image",lambda:match([1,2],g,p+[(3,6,14,[0,0,10,10],.9)],.5))
    return dict(status="SYNTHETIC_CONTRACT_ONLY",passed=len(tests),tests=tests,limitations=["In-memory adapters only, not native detector loaders or real V4.4 conversion.","No COCO AP evaluator yet; crowd annotations remain unsupported pending policy.","BBox-only derived targets ignore segmentation while the original COCO source remains unchanged; no segmentation AP is evaluated.","No model predictions or training."])
if __name__=="__main__":
    print(json.dumps(selftest(),indent=2))
