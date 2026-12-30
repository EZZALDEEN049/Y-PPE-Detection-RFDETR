#!/usr/bin/env python3
"""Shared COCO bbox AP evaluator and synthetic contract tests. No model loading."""
import copy, json, math
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval
import numpy as np

NAMES=("Animal","Child","Face Masks","Gloves","Goggles","Hard Hat","No Face Mask","No Gloves","No Hard Hat","No Safety Attire","No Safety Boots","No Safety Vest","Pants","Persons","Safety Boots","Safety Vests","Soft Hat")
COCO_IDS=tuple(range(1,18))

def validate_gt(gt):
    cats={c["id"]:c["name"] for c in gt["categories"]}
    expected={i+1:n for i,n in enumerate(NAMES)}
    if cats!={0:"objects",**expected}: raise ValueError("GT category map must be exact COCO IDs 0..17; objects unused")
    image_ids=[x["id"] for x in gt["images"]]
    if len(image_ids)!=len(set(image_ids)): raise ValueError("duplicate image IDs")
    if any(x["width"]!=640 or x["height"]!=640 for x in gt["images"]): raise ValueError("non-canonical image geometry")
    ann_ids=[a["id"] for a in gt["annotations"]]
    if len(ann_ids)!=len(set(ann_ids)): raise ValueError("duplicate annotation IDs")
    known=set(image_ids)
    for a in gt["annotations"]:
        if a["image_id"] not in known or a["category_id"] not in COCO_IDS: raise ValueError("orphan annotation or unknown category")
        b=a["bbox"]
        if len(b)!=4 or any(not math.isfinite(float(v)) for v in b): raise ValueError("invalid bbox")
        x,y,w,h=b
        if w<=0 or h<=0 or x<0 or y<0 or x+w>640+1e-8 or y+h>640+1e-8: raise ValueError("bbox outside canonical bounds")
        if a.get("iscrowd",0)!=0: raise ValueError("crowd annotations require separate approved policy")
        if a.get("ignore",0)!=0: raise ValueError("ignore annotations require separate approved policy")

def evaluate(gt, detections, image_ids=None):
    validate_gt(gt)
    all_ids=[x["id"] for x in gt["images"]]
    ids=all_ids if image_ids is None else list(image_ids)
    if len(ids)!=len(set(ids)) or set(ids)!=set(all_ids): raise ValueError("evaluation image roster must exactly equal GT roster")
    for d in detections:
        if d["image_id"] not in set(ids) or d["category_id"] not in COCO_IDS: raise ValueError("detection has unknown image/category")
        if len(d["bbox"])!=4 or any(not math.isfinite(float(v)) for v in d["bbox"]): raise ValueError("invalid detection bbox")
        x,y,w,h=d["bbox"]
        if w<=0 or h<=0 or x<0 or y<0 or x+w>640+1e-8 or y+h>640+1e-8: raise ValueError("detection bbox outside canonical bounds")
        if not math.isfinite(float(d["score"])) or not 0<=d["score"]<=1: raise ValueError("invalid detection score")
    g=copy.deepcopy(gt)
    g["images"]=[x for x in g["images"] if x["id"] in set(ids)]
    g.setdefault("info",{"description":"Y-PPE synthetic COCO AP evaluation"})
    g.setdefault("licenses",[])
    g["annotations"]=[a for a in g["annotations"] if a["image_id"] in set(ids)]
    coco=COCO()
    coco.dataset=g
    coco.createIndex()
    if detections:
        dt=coco.loadRes(copy.deepcopy(detections))
    else:
        dt=COCO()
        dt.dataset={"images":g["images"],"categories":g["categories"],"annotations":[]}
        dt.createIndex()
    ev=COCOeval(coco,dt,"bbox")
    ev.params.imgIds=ids
    ev.params.catIds=list(COCO_IDS)
    ev.params.iouThrs=np.array([x/100 for x in range(50,100,5)],dtype=float)
    ev.params.maxDets=[1,10,100]
    ev.params.useCats=1
    ev.evaluate();ev.accumulate();ev.summarize()
    return {"AP":float(ev.stats[0]),"AP50":float(ev.stats[1]),"AP75":float(ev.stats[2]),
            "AP_small":float(ev.stats[3]),"AP_medium":float(ev.stats[4]),"AP_large":float(ev.stats[5]),
            "AR1":float(ev.stats[6]),"AR10":float(ev.stats[7]),"AR100":float(ev.stats[8]),
            "image_count":len(ids),"annotation_count":len(g["annotations"]),"detection_count":len(detections),
            "category_ids":list(COCO_IDS),"iou_thresholds":[float(x) for x in ev.params.iouThrs.tolist()],"max_dets":[int(x) for x in ev.params.maxDets]}

def fixture():
    images=[{"id":1,"width":640,"height":640},{"id":2,"width":640,"height":640}]
    cats=[{"id":0,"name":"objects"}]+[{"id":i+1,"name":n} for i,n in enumerate(NAMES)]
    anns=[];dets=[]
    for i in COCO_IDS:
        box=[float((i%5)*30),float((i%4)*35),20.0,24.0]
        anns.append({"id":i,"image_id":1,"category_id":i,"bbox":box,"area":480.0,"iscrowd":0})
        dets.append({"image_id":1,"category_id":i,"bbox":box,"score":0.99})
    return {"images":images,"categories":cats,"annotations":anns},dets

def selftest():
    import contextlib,io
    gt,dt=fixture()
    def run(g,d):
        with contextlib.redirect_stdout(io.StringIO()): return evaluate(g,d)
    checks=[]
    def ok(name,cond):
        if not cond: raise AssertionError(name)
        checks.append(name)
    def fail(name,fn):
        try: fn()
        except (ValueError,KeyError,TypeError): checks.append(name);return
        raise AssertionError(name+" should fail")
    perfect=run(gt,dt)
    ok("perfect detections yield AP/AP50/AP75=1",all(abs(perfect[k]-1.0)<1e-12 for k in ("AP","AP50","AP75")))
    ok("negative image retained in denominator",perfect["image_count"]==2)
    ok("all 17 category IDs evaluated",perfect["category_ids"]==list(range(1,18)))
    empty=run(gt,[])
    ok("no detections yields AP=0 with GT support",empty["AP"]==0.0)
    missing=run(gt,dt[:-1])
    ok("one missed category reduces AP",missing["AP"]<1.0)
    wrong=copy.deepcopy(dt);wrong[-1]["category_id"]=1
    wrongm=run(gt,wrong)
    ok("wrong class is not a true positive",wrongm["AP"]<1.0)
    duplicate=copy.deepcopy(gt);duplicate["images"].append(copy.deepcopy(duplicate["images"][0]))
    fail("duplicate image IDs rejected",lambda:run(duplicate,dt))
    bad=copy.deepcopy(gt);bad["annotations"][0]["bbox"]=[0,0,-1,4]
    fail("invalid GT geometry rejected",lambda:run(bad,dt))
    bad=copy.deepcopy(gt);bad["categories"][1]["name"]="wrong"
    fail("class-map drift rejected",lambda:run(bad,dt))
    fail("unknown prediction category rejected",lambda:run(gt,dt+[{"image_id":1,"category_id":18,"bbox":[0,0,2,2],"score":.5}]))
    fail("unknown prediction image rejected",lambda:run(gt,dt+[{"image_id":3,"category_id":1,"bbox":[0,0,2,2],"score":.5}]))
    fail("partial evaluation roster rejected",lambda:evaluate(gt,dt,[1]))
    fail("crowd GT rejected pending policy",lambda:run({**gt,"annotations":[{**gt["annotations"][0],"iscrowd":1},*gt["annotations"][1:]]},dt))
    fail("score outside [0,1] rejected",lambda:run(gt,[{**dt[0],"score":1.2},*dt[1:]]))
    return {"status":"SYNTHETIC_ONLY","passed":len(checks),"checks":checks,
            "limits":["No real V4.4 predictions or native model integration.","Crowd/ignore annotations rejected pending approved policy.","AP is standard pycocotools COCO bbox AP over 17 classes and all supplied images; not a model comparison."]}
if __name__=="__main__": print(json.dumps(selftest(),indent=2))
