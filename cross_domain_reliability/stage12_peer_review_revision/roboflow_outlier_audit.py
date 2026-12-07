#!/usr/bin/env python3
"""Stage 12D-R2b quantitative transformation audit; read-only, no training."""
import argparse,csv,hashlib,json,math,os
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.optimize import linear_sum_assignment
from skimage.metrics import structural_similarity
import yaml
from roboflow import Roboflow
from recovery_probe import rebuild_y,IMG
from cpu_preflight import CLASSES,SPECS,require,sha
from roboflow_roundtrip import boxes,same

DEST="softyyemen/y-ppe-h9-v2-research"
NAME="Y-PPE-h9-v2"
TOP=8
# Prospectively fixed diagnostic screening thresholds, not validated performance-equivalence criteria.
ID_PSNR=25.; ID_SSIM=.90; ID_MARGIN_DB=3.
QUALITY_PSNR=30.; QUALITY_SSIM=.95; QUALITY_IOU=.90; QUALITY_CORNER_PX=1.

@lru_cache(maxsize=64)
def rgb(p):
    with Image.open(p) as im:return np.asarray(im.convert("RGB"),dtype=np.uint8)
def pixel_hash(a):
    return hashlib.sha256(str(a.shape).encode()+a.tobytes()).hexdigest()
def thumb(a):
    return np.asarray(Image.fromarray(a).resize((32,32),Image.Resampling.BOX),dtype=np.float32).ravel()/255.
def mse(a,b):
    if a.shape!=b.shape:return math.inf
    d=a.astype(np.float32)-b.astype(np.float32)
    return float(np.mean(d*d,dtype=np.float64))
def psnr(m):
    return math.inf if m==0 else 10*math.log10(255.**2/m) if math.isfinite(m) else -math.inf
def corners(b):
    x,y,w,h=b
    return np.array([x-w/2,y-h/2,x+w/2,y+h/2],dtype=float)
def iou(a,b):
    lo=np.maximum(a[:2],b[:2]);hi=np.minimum(a[2:],b[2:])
    inter=float(np.prod(np.maximum(hi-lo,0)))
    union=float(np.prod(a[2:]-a[:2])+np.prod(b[2:]-b[:2])-inter)
    return min(1.,max(0.,inter/union)) if union>0 else 0.
def geometry(a,b,w,h):
    rows=[];missing=Counter();extra=Counter()
    for c in CLASSES:
        x=[v for d,v in a if d==c];y=[v for d,v in b if d==c]
        missing[c]+=max(0,len(x)-len(y));extra[c]+=max(0,len(y)-len(x))
        if not x or not y:continue
        mat=np.array([[iou(corners(v),corners(z)) for z in y] for v in x])
        ii,jj=linear_sum_assignment(-mat)
        for i,j in zip(ii,jj):
            d=np.abs(np.asarray(x[i])-np.asarray(y[j]))
            dc=np.abs(corners(x[i])-corners(y[j]))
            rows.append(dict(category=c,iou=float(mat[i,j]),max_normalized_xywh_error=float(d.max()),
                max_corner_px=float((dc*np.array([w,h,w,h])).max()),
                source_area=float(x[i][2]*x[i][3])))
    return rows,missing,extra
def stats(v):
    a=np.asarray(v,dtype=float);finite=a[np.isfinite(a)]
    q=lambda p:float(np.quantile(finite,p)) if len(finite) else None
    return dict(n=len(a),finite_n=len(finite),positive_infinity_n=int(np.isposinf(a).sum()),negative_infinity_n=int(np.isneginf(a).sum()),
       min=q(0),p01=q(.01),p05=q(.05),median=q(.5),p95=q(.95),p99=q(.99),max=q(1),mean=float(finite.mean()) if len(finite) else None)
def dump_csv(path,rows,fields):
    with path.open("w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)
def safe_num(x):return x if math.isfinite(x) else ("inf" if x>0 else "-inf")
def selftest():
    a=np.zeros((16,16,3),dtype=np.uint8);b=a.copy();b[:]=1
    require(mse(a,a)==0 and math.isinf(psnr(0)) and abs(psnr(mse(a,b))-48.1308036087)<1e-8,"PSNR test")
    require(structural_similarity(a,a,data_range=255,channel_axis=-1)==1,"SSIM test")
    x=[("boots",(.5,.5,.2,.2)),("boots",(.2,.2,.1,.1))]
    g,m,e=geometry(x,list(reversed(x)),640,640)
    require(len(g)==2 and all(z["iou"]==1 and z["max_corner_px"]==0 for z in g) and sum(m.values())==sum(e.values())==0,"geometry permutation test")
    g,m,e=geometry(x,x[:1],640,640);require(len(g)==1 and m["boots"]==1,"missing box test")
    require(abs(iou(np.array([0.,0.,1.,1.]),np.array([.5,0.,1.5,1.]))-1/3)<1e-12,"IoU test")
def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    report=dict(status="PREFLIGHT",destination=DEST,version=1,training_started=False,upload_started=False,
      historical_exact_gate="BLOCKED_UNCHANGED",identity_thresholds=dict(psnr_db=ID_PSNR,ssim=ID_SSIM,runner_up_psnr_margin_db=ID_MARGIN_DB,top_thumbnail_candidates=TOP),
      supplementary_screen_thresholds=dict(psnr_db=QUALITY_PSNR,ssim=QUALITY_SSIM,min_box_iou=QUALITY_IOU,max_corner_shift_px=QUALITY_CORNER_PX))
    def save():(a.out/"transformation_audit.json").write_text(json.dumps(report,indent=2,allow_nan=False))
    save()
    try:
        selftest();report["synthetic_metric_selftest"]="PASS";save()
        rebuild_y(a.work,a.out)
        root=a.work/"h9_v2"/NAME
        groups=defaultdict(list)
        for r in map(json.loads,(root/"manifest.jsonl").read_text().splitlines()):
            s=r["split"];ip=root/"images"/s/r["image"];lp=root/"labels"/s/r["label"]
            arr=rgb(ip);h=pixel_hash(arr)
            groups[h].append(dict(split=s,path=ip,sha=r["image_sha256"],boxes=boxes(lp,CLASSES)))
        require(sum(map(len,groups.values()))==1778,"source membership")
        keys=list(groups); representatives=[groups[h][0]["path"] for h in keys]
        features=np.stack([thumb(rgb(x)) for x in representatives])
        norms=np.sum(features*features,axis=1)
        index={h:i for i,h in enumerate(keys)}
        rf=Roboflow(api_key=os.environ["ROBOFLOW_API_KEY"])
        project=rf.workspace("softyyemen").project("y-ppe-h9-v2-research")
        require(project.id==DEST and project.annotation=="yppe-h9-v2-stage12dr-frozen","project identity")
        v=project.version(1)
        require(str(v.id).endswith("/1") and int(v.images)==1591 and v.splits.get("train")==1235 and v.splits.get("valid")==356 and not v.splits.get("test",0),"version drift")
        export=Path(v.download("yolov11",location=str(a.work/"remote_export")).location)
        names=yaml.safe_load((export/"data.yaml").read_text())["names"]
        if isinstance(names,dict):names=[names[k] if k in names else names[str(k)] for k in range(len(names))]
        require(len(names)==9 and set(names)==set(CLASSES),"ontology drift")
        require(not any(f.is_file() and f.suffix.lower() in IMG for f in (export/"test").rglob("*")),"unexpected test export")
        images=[];all_boxes=[];used=Counter();cross=0;ambig=0;missing=Counter();extra=Counter();split_counts=Counter()
        support=Counter();quality=0;image_id=0; ambiguous_details=[]; duplicate_details=[]
        for folder,s in (("train","train"),("valid","val")):
            ips=sorted(f for f in (export/folder/"images").iterdir() if f.is_file() and f.suffix.lower() in IMG)
            require(len({f.stem for f in ips})==len(ips) and {f.stem for f in ips}=={f.stem for f in (export/folder/"labels").glob("*.txt")},"pairing drift")
            for ip in ips:
                image_id+=1;split_counts[s]+=1
                arr=rgb(ip);h=pixel_hash(arr);q=thumb(arr)
                distances=norms+float(q@q)-2*(features@q)
                inds=np.argsort(distances,kind="stable")[:TOP].tolist()
                if h in index and index[h] not in inds:inds.append(index[h])
                scores=sorted((mse(arr,rgb(representatives[i])),i) for i in inds)
                best,idx=scores[0];second=scores[1][0]
                gp=groups[keys[idx]];p1=psnr(best);p2=psnr(second)
                margin=p1-p2 if math.isfinite(p1) and math.isfinite(p2) else (math.inf if best<second else 0.)
                ss=float(structural_similarity(arr,rgb(representatives[idx]),data_range=255,channel_axis=-1)) if math.isfinite(best) else -math.inf
                ident=(best==0 or (p1>=ID_PSNR and ss>=ID_SSIM and margin>=ID_MARGIN_DB))
                possible={r["split"] for r in gp}
                # Class data never enters image identity selection; cross-split identical groups are ambiguous.
                status="confirmed"
                if not ident or len(possible)!=1:status="ambiguous";ambig+=1
                elif s not in possible:status="cross_split";cross+=1
                elif used[keys[idx]]>=len(gp):status="repeated_identity";ambig+=1
                b=boxes(export/folder/"labels"/(ip.stem+".txt"),names)
                for c,_ in b:support[s,c]+=1
                row=dict(image_id=image_id,split=s,identity_status=status,psnr_db=safe_num(p1),ssim=safe_num(ss),runner_up_margin_db=safe_num(margin),
                    exact_pixels=best==0,exact_bytes=False,matched_boxes=0,missing_boxes=0,extra_boxes=0)
                if status=="confirmed":
                    used[keys[idx]]+=1
                    # Multiple original copies may have distinct annotations. Do not silently select by box fit.
                    chosen=gp[0]
                    duplicate_label_agreement=all(same(chosen["boxes"],r["boxes"]) for r in gp)
                    if not duplicate_label_agreement:
                        row["identity_status"]="duplicate_label_ambiguity";ambig+=1
                        pair_g,pair_m,pair_e=geometry(gp[0]["boxes"],gp[1]["boxes"],arr.shape[1],arr.shape[0])
                        duplicate_details.append(dict(image_id=image_id,split=s,source_pixel_group=keys[idx],source_records=len(gp),
                            source_image_sha256=[r["sha"] for r in gp],source_label_pair_metrics=pair_g,
                            source_label_missing=dict(pair_m),source_label_extra=dict(pair_e),
                            original_alternatives=[dict(alternative=i+1,metrics=geometry(r["boxes"],b,arr.shape[1],arr.shape[0])[0],
                                missing=dict(geometry(r["boxes"],b,arr.shape[1],arr.shape[0])[1]),extra=dict(geometry(r["boxes"],b,arr.shape[1],arr.shape[0])[2])) for i,r in enumerate(gp)],
                            psnr_db=safe_num(p1),ssim=safe_num(ss),source_labels_equal_at_original_tolerance=False,
                            decision="NO_ALTERNATIVE_SELECTED"))
                    else:
                        row["exact_bytes"]=any(sha(ip)==r["sha"] for r in gp)
                        g,m,e=geometry(chosen["boxes"],b,arr.shape[1],arr.shape[0])
                        row.update(matched_boxes=len(g),missing_boxes=sum(m.values()),extra_boxes=sum(e.values()))
                        missing.update(m);extra.update(e)
                        for z in g:all_boxes.append(dict(image_id=image_id,split=s,**z))
                        if p1>=QUALITY_PSNR and ss>=QUALITY_SSIM:quality+=1
                if row["identity_status"]!="confirmed":ambiguous_details.append(row.copy())
                images.append(row)
        require(dict(split_counts)=={"train":1235,"val":356},"export counts drift")
        confirmed=[r for r in images if r["identity_status"]=="confirmed"]
        leftovers=[(k,len(g)-used[k]) for k,g in groups.items() if any(r["split"]!="test" for r in g) and len(g)>used[k]]
        sole_dup=(len(leftovers)==1 and leftovers[0][1]==1 and len(groups[leftovers[0][0]])==2 and
            all(r["split"]=="train" for r in groups[leftovers[0][0]]) and
            len({r["sha"] for r in groups[leftovers[0][0]]})==1 and
            same(groups[leftovers[0][0]][0]["boxes"],groups[leftovers[0][0]][1]["boxes"]))
        box_screen=sum(z["iou"]>=QUALITY_IOU and z["max_corner_px"]<=QUALITY_CORNER_PX for z in all_boxes)
        identity_ok=len(confirmed)==1591 and cross==0 and ambig==0 and sole_dup
        geometry_ok=len(all_boxes)==8776 and not sum(missing.values()) and not sum(extra.values())
        screen=identity_ok and geometry_ok and quality==1591 and box_screen==8776
        # A screening pass is not proof of model-performance equivalence or authorization to train.
        report.update(status="AUDIT_COMPLETE",source_manifest_sha256=SPECS[NAME][0],source_images=1778,source_unique_decoded_images=len(groups),
            export_counts=dict(split_counts),identity_confirmed=len(confirmed),identity_ambiguous=ambig,cross_split_matches=cross,
            sole_remaining_identical_train_duplicate=sole_dup,unmatched_source_non_test_records=sum(n for _,n in leftovers),
            exact_pixel_matches=sum(r["exact_pixels"] for r in confirmed),exact_byte_matches=sum(r["exact_bytes"] for r in confirmed),
            image_psnr_db=stats([float(r["psnr_db"]) for r in confirmed]),image_ssim=stats([float(r["ssim"]) for r in confirmed]),
            image_quality_screen_pass_count=quality,matched_boxes=len(all_boxes),missing_boxes_by_class=dict(missing),extra_boxes_by_class=dict(extra),
            box_iou=stats([r["iou"] for r in all_boxes]),box_max_normalized_xywh_error=stats([r["max_normalized_xywh_error"] for r in all_boxes]),
            box_max_corner_shift_px=stats([r["max_corner_px"] for r in all_boxes]),box_screen_pass_count=box_screen,
            box_by_class={c:dict(iou=stats([r["iou"] for r in all_boxes if r["category"]==c]),corner_px=stats([r["max_corner_px"] for r in all_boxes if r["category"]==c])) for c in CLASSES},
            box_by_split={s:dict(iou=stats([r["iou"] for r in all_boxes if r["split"]==s]),corner_px=stats([r["max_corner_px"] for r in all_boxes if r["split"]==s])) for s in split_counts},
            export_support={s:{c:support[s,c] for c in CLASSES} for s in split_counts},
            identity_screen_pass=identity_ok,geometry_cardinality_pass=geometry_ok,supplementary_conservative_screen_pass=screen,
            recommendation="ELIGIBLE_FOR_SUPPLEMENTARY_PROTOCOL_REVIEW_ONLY" if screen else "HOLD_FOR_REVIEW_OF_TRANSFORMATION_OUTLIERS",
            full_historical_equivalence=False,training_authorized=False)
        # Disaggregate low-IoU outliers by source area and split, without altering the previous gate.
        def size(z):
            a=z["source_area"]*640*640
            return "lt_16_px2" if a<16 else "16_to_lt_256_px2" if a<256 else "256_to_lt_1024_px2" if a<1024 else "ge_1024_px2"
        rows=[]
        for s in ("train","val"):
            for c in CLASSES:
                for k in ("lt_16_px2","16_to_lt_256_px2","256_to_lt_1024_px2","ge_1024_px2"):
                    sub=[z for z in all_boxes if z["split"]==s and z["category"]==c and size(z)==k]
                    if sub:rows.append(dict(split=s,category=c,area_bin_at_640=k,n=len(sub),
                        iou_below_090=sum(z["iou"]<.9 for z in sub),iou_below_075=sum(z["iou"]<.75 for z in sub),
                        minimum_iou=min(z["iou"] for z in sub),maximum_corner_px=max(z["max_corner_px"] for z in sub)))
        outliers=[dict(z,area_bin_at_640=size(z)) for z in all_boxes if z["iou"]<QUALITY_IOU or z["max_corner_px"]>QUALITY_CORNER_PX]
        report.update(duplicate_annotation_diagnostics=duplicate_details,ambiguous_image_diagnostics=ambiguous_details,
            outlier_count=len(outliers),outlier_image_count=len({z["image_id"] for z in outliers}),
            outlier_by_class=dict(Counter(z["category"] for z in outliers)),
            outlier_by_split=dict(Counter(z["split"] for z in outliers)),
            outlier_by_area_bin=dict(Counter(size(z) for z in outliers)),
            outlier_source_area_px2=stats([z["source_area"]*640*640 for z in outliers]),
            all_source_area_px2=stats([z["source_area"]*640*640 for z in all_boxes]),
            alternative_selection_performed=False,prior_gate_relaxed=False)
        dump_csv(a.out/"outlier_strata.csv",rows,list(rows[0]))
        dump_csv(a.out/"outliers.csv",outliers,["image_id","split","category","iou","max_normalized_xywh_error","max_corner_px","source_area","area_bin_at_640"])
        dump_csv(a.out/"image_metrics.csv",images,list(images[0]))
        dump_csv(a.out/"box_metrics.csv",all_boxes,["image_id","split","category","iou","max_normalized_xywh_error","max_corner_px","source_area"])
        save()
    except Exception as e:
        report["error_type"]=type(e).__name__;save();raise SystemExit(1)
if __name__=="__main__":main()
