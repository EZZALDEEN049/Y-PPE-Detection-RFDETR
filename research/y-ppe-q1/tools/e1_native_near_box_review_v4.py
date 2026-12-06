#!/usr/bin/env python3
"""Read-only retrieval of three native images; encrypted visual review handoff."""
import argparse,io,json,os,sys,zipfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageOps
from audit_historical_coco import canonical,digest,require
from e1_candidate_review_pilot_v3 import ROOT,seal
sys.path.insert(0,str(ROOT/'research/seer-ppe/tools'))
from source_original_acquire_pilot import download
REG=ROOT/'research/y-ppe-q1/correction_candidates/E1_CURRENT_RF_TRAIN_CORRECTION_CANDIDATES_2026-12-07.json'

def box(t):
    _,x,y,w,h=t
    return (x-w/2,y-h/2,x+w/2,y+h/2)

def panel(im,rect,color):
    out=im.copy()
    ImageDraw.Draw(out).rectangle(rect,outline=color,width=max(2,round(min(im.size)/300)))
    return out

def run(out):
    from roboflow import Roboflow
    key=os.environ.get('ROBOFLOW_API_KEY');require(bool(key),'missing secret')
    project=Roboflow(api_key=key).workspace('softyyemen').project('altayyar-0oflt-lafos-qqauz')
    cases=json.loads(REG.read_text())['near']
    require(len(cases)==3,'unexpected case count')
    rows=[];payload=io.BytesIO()
    with zipfile.ZipFile(payload,'w',zipfile.ZIP_DEFLATED) as z:
        for j,c in enumerate(cases,1):
            raw=download(project,c['image_id'])
            with Image.open(io.BytesIO(raw)) as orig:
                im=orig.convert('RGB')
            require(list(im.size)==c['dimensions'],'native geometry/dimension mismatch')
            ra,rb=box(c['a']['t']),box(c['b']['t'])
            x1,y1=min(ra[0],rb[0]),min(ra[1],rb[1])
            x2,y2=max(ra[2],rb[2]),max(ra[3],rb[3])
            pad=.25*max(x2-x1,y2-y1)
            crop=(max(0,int(x1-pad)),max(0,int(y1-pad)),min(im.width,int(x2+pad+1)),min(im.height,int(y2+pad+1)))
            canvas=Image.new('RGB',(1200,860),'white')
            d=ImageDraw.Draw(canvas)
            d.text((15,10),f"Case {j} | {c['filename']} | {c['a']['t'][0]} | IoU {c['iou']:.8f}",fill='black')
            d.text((10,40),'Original / context',fill='black')
            d.text((410,40),'Box A (red)',fill='black')
            d.text((810,40),'Box B (cyan)',fill='black')
            for x,view in ((0,im),(400,panel(im,ra,'red')),(800,panel(im,rb,'cyan'))):
                t=ImageOps.contain(view,(390,420));canvas.paste(t,(x+(400-t.width)//2,65))
            for x,view,label in ((0,im.crop(crop),'Region without overlay'),(400,panel(im,ra,'red').crop(crop),'Region A'),(800,panel(im,rb,'cyan').crop(crop),'Region B')):
                d.text((x+10,495),label,fill='black')
                t=ImageOps.contain(view,(390,330));canvas.paste(t,(x+(400-t.width)//2,520))
            b=io.BytesIO();canvas.save(b,format='JPEG',quality=94)
            z.writestr(f'near_box_{j}.jpg',b.getvalue())
            rows.append(dict(case=j,image_id=c['image_id'],filename=c['filename'],dimensions=list(im.size),source_byte_sha256=digest(raw),
                box_a=c['a'],box_b=c['b'],iou=c['iou'],revision_from_candidate_register=c['revision'],
                limitation='Current geometry verified separately by connector; original image read only; no COCO crosswalk implied.'))
        z.writestr('index.json',canonical(rows))
    seal(payload.getvalue(),out)
    (out/'native_box_report.json').write_text(json.dumps(dict(status='REVIEW_MATERIALS_ONLY',cases=rows,clear_images_uploaded=False),indent=2)+'\n')

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    try:run(a.out)
    except Exception as exc:
        (a.out/'native_failure.json').write_text(json.dumps({'status':'INCOMPLETE','failure_type':type(exc).__name__}))
        raise SystemExit('Native visual review preparation incomplete: '+type(exc).__name__) from None
if __name__=='__main__':main()
