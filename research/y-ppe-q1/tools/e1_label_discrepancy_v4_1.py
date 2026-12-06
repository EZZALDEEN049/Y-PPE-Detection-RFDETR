#!/usr/bin/env python3
"""Targeted read-only discrepancy inspection; no automatic correction."""
import argparse,io,json,os,sys,tempfile,zipfile
from pathlib import Path
from collections import Counter
from PIL import Image,ImageOps,ImageChops,ImageStat
from audit_historical_coco import fetch,audit,canonical,digest,file_hash,require
from audit_historical_source_bridge_v2_1 import REFS,REF_EXPECTED
from e1_candidate_review_pilot_v3 import REF_SHA,ROOT
from e1_deterministic_rebuild_v4 import REG
sys.path.insert(0,str(ROOT/'research/seer-ppe/tools'))
from source_original_acquire_pilot import download
NATIVE=ROOT/'research/y-ppe-q1/correction_candidates/E1_CURRENT_RF_TRAIN_CORRECTION_CANDIDATES_2026-12-07.json'
GROUPS=((308,1314),(556,1457))
def clean(a):return {k:v for k,v in a.items() if k not in ('id','image_id')}
def iou(a,b):
    x,y,w,h=a;X,Y,W,H=b
    z=max(0,min(x+w,X+W)-max(x,X))*max(0,min(y+h,Y+H)-max(y,Y))
    return z/(w*h+W*H-z)
def run():
    key=os.environ.get('ROBOFLOW_API_KEY');require(bool(key),'missing secret')
    reg=json.loads(REG.read_text());old_ex={(s,i) for s,i,_ in reg['quarantine_rows']}
    old_ann={d for _,d,k in reg['annotation_rows']}
    out={'scope':'targeted reference annotation comparison; no edits','duplicate_groups':[],'native_near_boxes':[]}
    with tempfile.TemporaryDirectory() as t:
        path=Path(t)/'ref.zip';fetch(REFS['yolo_ref_v2'],path,key);require(file_hash(path)==REF_SHA,'reference drift');audit(path,REF_EXPECTED)
        with zipfile.ZipFile(path) as z:
            d=json.loads(z.read('train/_annotations.coco.json'))
            names={c['id']:c['name'] for c in d['categories']}
            images={i['id']:i for i in d['images']}
            def anns(i):return [a for a in d['annotations'] if a['image_id']==i and a['id'] not in old_ann]
            for l,r in GROUPS:
                aa,bb=anns(l),anns(r)
                fields=sorted(set().union(*(set(clean(a)) for a in aa+bb)))
                different=[]
                for field in fields:
                    if Counter(canonical(a.get(field)) for a in aa)!=Counter(canonical(a.get(field)) for a in bb):different.append(field)
                def tup(a):return [names[a['category_id']],a['bbox'],a.get('iscrowd',0),a.get('segmentation')]
                def items(xs):return [{'annotation_id':a['id'],'class':names[a['category_id']],'bbox':a['bbox']} for a in xs]
                out['duplicate_groups'].append(dict(ids=[l,r],different_field_multisets=different,
                    class_and_bbox_equal=Counter(canonical([names[a['category_id']],a['bbox']]) for a in aa)==Counter(canonical([names[a['category_id']],a['bbox']]) for a in bb),
                    comparison_tuple_equal=Counter(canonical(tup(a)) for a in aa)==Counter(canonical(tup(a)) for a in bb),
                    left=items(aa),right=items(bb),
                    max_same_class_iou_each_left=[max((iou(a['bbox'],b['bbox']) for b in bb if a['category_id']==b['category_id']),default=0) for a in aa]))
            from roboflow import Roboflow
            proj=Roboflow(api_key=key).workspace('softyyemen').project('altayyar-0oflt-lafos-qqauz')
            for c in json.loads(NATIVE.read_text())['near']:
                item=dict(native_id=c['image_id'],filename=c['filename'],mapping_status='UNVERIFIED',candidates=[])
                try:
                    raw=download(proj,c['image_id'])
                    with Image.open(io.BytesIO(raw)) as im: original=im.convert('RGB');oriented=ImageOps.exif_transpose(im).convert('RGB')
                    require(list(original.size)==c['dimensions'],'native dimension drift')
                    prefix=c['filename'].replace('.','_').lower()+'.rf.'
                    for i in images.values():
                        if not i['file_name'].lower().startswith(prefix):continue
                        data=z.read('train/'+i['file_name'])
                        with Image.open(io.BytesIO(data)) as im: exported=im.convert('RGB')
                        direct=original.size==exported.size and original.tobytes()==exported.tobytes()
                        oriented_eq=oriented.size==exported.size and oriented.tobytes()==exported.tobytes()
                        w,h=exported.size;ow,oh=original.size
                        # Similarity of resize is diagnostic, not authentication or a proven transform.
                        resized=original.resize((w,h),Image.Resampling.BILINEAR)
                        mae=sum(ImageStat.Stat(ImageChops.difference(resized,exported)).mean)/3
                        pairs=[]
                        for side in ('a','b'):
                            label,x,y,bw,bh=c[side]['t'];b=[(x-bw/2)*w/ow,(y-bh/2)*h/oh,bw*w/ow,bh*h/oh]
                            matches=sorted([dict(id=a['id'],bbox=a['bbox'],iou=iou(b,a['bbox']),already_removed=a['id'] in old_ann) for a in d['annotations'] if a['image_id']==i['id'] and names[a['category_id']]==label],key=lambda r:(-r['iou'],r['id']))
                            pairs.append(dict(side=side,native_box=c[side]['t'],scaled_box=b,best_matches=matches[:4]))
                        item['candidates'].append(dict(coco_id=i['id'],file=i['file_name'],excluded_v3=('train',i['id']) in old_ex,bytes_equal=digest(raw)==digest(data),rgb_equal=direct,exif_oriented_rgb_equal=oriented_eq,native_size=[ow,oh],export_size=[w,h],resize_mae=mae,box_candidates=pairs))
                    if len(item['candidates'])==1:
                        a=item['candidates'][0]
                        item['mapping_status']='EXACT_CONTENT' if (a['bytes_equal'] or a['rgb_equal'] or a['exif_oriented_rgb_equal']) else 'UNIQUE_FILENAME_ONLY_WITH_RESIZE_DIAGNOSTIC'
                except Exception as e:
                    item['failure_type']=type(e).__name__
                out['native_near_boxes'].append(item)
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True)
    try:r=run()
    except Exception as e:r={'status':'INCOMPLETE','failure_type':type(e).__name__}
    a.out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
    if r.get('status')=='INCOMPLETE':raise SystemExit('Targeted audit incomplete')
if __name__=='__main__':main()
