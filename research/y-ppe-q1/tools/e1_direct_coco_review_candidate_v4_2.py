#!/usr/bin/env python3
"""Direct COCO visual review + conditional deterministic candidate; no original changes."""
import argparse,io,json,os,tempfile,zipfile
from pathlib import Path
from collections import defaultdict
from itertools import combinations
from PIL import Image,ImageDraw,ImageOps
from audit_historical_coco import fetch,audit,canonical,digest,file_hash,require,CLASSES
from audit_historical_coco_v2 import read_rows,analyze
from audit_historical_source_bridge_v2_1 import REFS,REF_EXPECTED
from e1_candidate_review_pilot_v3 import REF_SHA,seal
from e1_deterministic_rebuild_v4 import REG,reconstruct,write_zip
V4_SHA='3356330fa238e0489fd311b9dc7a8bedb3513d041dd5949e895c69c070bc8a5f'
SPLITS=('train','valid','test')
KEEP=11739
DROP=11740
IMAGE=1601

def iou(a,b):
    x,y,w,h=a;X,Y,W,H=b
    z=max(0,min(x+w,X+W)-max(x,X))*max(0,min(y+h,Y+H)-max(y,Y))
    return z/(w*h+W*H-z)

def scan(docs):
    result={}
    for s,d in docs.items():
        by=defaultdict(list)
        for a in d['annotations']:by[(a['image_id'],a['category_id'])].append(a)
        rows=[]
        for k,v in by.items():
            for a,b in combinations(v,2):
                score=iou(a['bbox'],b['bbox'])
                if score>=.995:
                    rows.append(dict(image_id=k[0],category_id=k[1],annotation_ids=[a['id'],b['id']],iou=score,exact_bbox=a['bbox']==b['bbox']))
        result[s]=rows
    return result

def sheet(raw,a,b,out):
    im=Image.open(io.BytesIO(raw)).convert('RGB')
    canvas=Image.new('RGB',(1200,490),'white')
    dr=ImageDraw.Draw(canvas)
    dr.text((8,8),'COCO Train image 1601 | direct exported image review',fill='black')
    for j,(ann,col,title) in enumerate(((None,'black','Unannotated'),(a,'red','Keep candidate 11739'),(b,'cyan','Remove candidate 11740'))):
        tmp=im.copy()
        if ann:
            x,y,w,h=ann['bbox'];ImageDraw.Draw(tmp).rectangle((x,y,x+w,y+h),outline=col,width=3)
        dr.text((j*400+5,35),title,fill='black')
        t=ImageOps.contain(tmp,(390,430));canvas.paste(t,(j*400+(400-t.width)//2,60))
    buf=io.BytesIO();canvas.save(buf,format='JPEG',quality=94)
    payload=io.BytesIO()
    with zipfile.ZipFile(payload,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('coco_1601_review.jpg',buf.getvalue())
        z.writestr('index.json',canonical({'image_id':IMAGE,'source_byte_sha256':digest(raw),'keep':a,'drop':b}))
    seal(payload.getvalue(),out)

def run(out):
    key=os.environ.get('ROBOFLOW_API_KEY');require(bool(key),'missing secret')
    reg=json.loads(REG.read_text())
    with tempfile.TemporaryDirectory() as t:
        root=Path(t);ref=root/'ref.zip';fetch(REFS['yolo_ref_v2'],ref,key)
        require(file_hash(ref)==REF_SHA,'reference drift');audit(ref,REF_EXPECTED)
        reconstruct(ref,reg,root)
        v4=root/'v4a.zip';require(file_hash(v4)==V4_SHA,'V4 drift')
        with zipfile.ZipFile(v4) as src:
            docs={s:json.loads(src.read(s+'/_annotations.coco.json')) for s in SPLITS}
            raw_test=src.read('test/_annotations.coco.json')
            before=scan(docs);d=docs['train'];aa={a['id']:a for a in d['annotations']}
            a,b=aa[KEEP],aa[DROP]
            require(a['image_id']==b['image_id']==IMAGE and a['category_id']==b['category_id'],'identity conflict')
            require(a['bbox']==[133,44,388,548] and b['bbox']==[132.25,44,389.5,548],'geometry drift')
            require(iou(a['bbox'],b['bbox'])>=.995,'near pair drift')
            names={c['id']:c['name'] for c in d['categories']}
            require(names[a['category_id']]=='Safety Vests','class mismatch')
            im=next(i for i in d['images'] if i['id']==IMAGE)
            raw=src.read('train/'+im['file_name'])
            sheet(raw,a,b,out)
            d['annotations']=[x for x in d['annotations'] if x['id']!=DROP]
            after=scan(docs)
            first=root/'candidate42a.zip';second=root/'candidate42b.zip'
            write_zip(src,first,docs,raw_test);write_zip(src,second,docs,raw_test)
            require(file_hash(first)==file_hash(second),'determinism failure')
            with zipfile.ZipFile(first) as dst:
                orig={n for n in src.namelist() if n.startswith('test/')}
                require(orig=={n for n in dst.namelist() if n.startswith('test/')} and all(src.read(n)==dst.read(n) for n in orig),'Test changed')
        post,_=audit(first,None);rows,_,_=read_rows(first);cross=analyze(rows)
        require(all(v['exact_byte_groups']==v['exact_rgb_groups']==v['near_candidate_pairs']==0 for v in cross['summary'].values()),'cross split screen')
        require(all(v['duplicate_pixel_excess']==v['duplicate_byte_excess']==v['invalid_boxes']==v['dimension_mismatch']==v['unreferenced_images']==v['outside_boxes']==0 and set(v['class_counts'])==CLASSES for v in post['splits'].values()),'integrity failure')
        manifest=[{k:r[k] for k in ('split','coco_id','file','byte_sha256','rgb_sha256','annotation_count')} for s in SPLITS for r in sorted(rows[s],key=lambda x:x['coco_id'])]
        (out/'membership_manifest.json').write_bytes(canonical(manifest))
        report=dict(status='CONDITIONAL_CANDIDATE_PENDING_DIRECT_VISUAL_ADJUDICATION_NOT_E1_PASS',
            v4_sha256=V4_SHA,image_id=IMAGE,file=im['file_name'],image_byte_sha256=digest(raw),
            keep_annotation=a,drop_annotation=b,iou=iou(a['bbox'],b['bbox']),
            correction_policy='If direct visual review supports same object, keep lowest COCO ID; no geometry edited. Candidate materialization is not a visual verdict.',
            near_box_pairs_before=before,near_box_pairs_after=after,
            final_integrity=post['splits'],final_screen=cross['summary'],video_counts=cross['lineage']['video_counts'],
            test_unchanged=True,zip_sha256=file_hash(first),second_zip_sha256=file_hash(second),
            deterministic_zip_equal=True,manifest_sha256=digest(canonical(manifest)),manifest_rows=len(manifest),
            limitations=['Candidate only until direct visual review; no original source changed.','No claim of site/source-family independence or semantic relabeling.','Raw ZIP stays ephemeral; image review is encrypted.'])
        (out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    try:run(a.out)
    except Exception as e:
        (a.out/'failure.json').write_text(json.dumps({'status':'INCOMPLETE','failure_type':type(e).__name__}))
        raise SystemExit('V4.2 incomplete: '+type(e).__name__) from None
if __name__=='__main__':main()
