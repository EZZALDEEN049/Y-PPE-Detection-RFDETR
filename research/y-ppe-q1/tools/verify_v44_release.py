"""Read-only V4.4 replay audit. Python 3 + Pillow. No model execution."""
import hashlib, io, json, math, struct, sys, zipfile
from collections import Counter
from pathlib import Path
from PIL import Image

PIN = '626afb5754576a2f7f31e606fa25d05f7f0dc788dfa9b32288fa7b4cb6993272'
def check(ok, label):
    if not ok:
        raise ValueError(label)
def sha(data):
    return hashlib.sha256(data).hexdigest()
def index(rows):
    result = {(r['split'],r['coco_id']):r for r in rows}
    check(len(result)==len(rows),'duplicate split/id')
    return result

def verify(dataset, evidence, parent):
    check(sha(Path(dataset).read_bytes())==PIN,'dataset digest')
    with zipfile.ZipFile(evidence) as z, zipfile.ZipFile(parent) as old:
        report=json.loads(z.read('report.json'))
        rows=index(json.loads(z.read('membership_manifest.json')))
        before=index(json.loads(old.read('membership_manifest.json')))
        removed=index(json.loads(z.read('exclusion_ledger.json')))
    check(len(removed)==42 and sum(r['annotation_count'] for r in removed.values())==741,'ledger')
    check(before.keys()-rows.keys()==removed.keys() and rows.keys()<=before.keys(),'membership')
    check(all(r==before[k] for k,r in rows.items()),'retained records')
    check(all(k[0]!='test' and before[k]=={f:v for f,v in r.items() if f!='reason'} for k,r in removed.items()),'exclusions')
    result={'sha256':PIN,'excluded_images':dict(Counter(k[0] for k in removed))}
    seen=set()
    with zipfile.ZipFile(dataset) as z:
        check(z.testzip() is None and len(set(z.namelist()))==len(z.namelist()),'CRC or duplicate paths')
        for s,counts in [('train',(1514,10958)),('valid',(445,3286)),('test',(234,1131))]:
            d=json.loads(z.read(s+'/_annotations.coco.json'))
            images={i['id']:i for i in d['images']}
            anns=d['annotations']
            check((len(images),len(anns))==counts and len(images)==len(d['images']),'counts')
            check(len({a['id'] for a in anns})==len(anns),'annotation id')
            categories={c['id']:c['name'] for c in d['categories']}
            check(categories==dict(report['taxonomy'][s]),'taxonomy')
            by_image=Counter(a['image_id'] for a in anns)
            support=Counter()
            positives=set()
            worst=0
            for a in anns:
                i=images[a['image_id']]
                w,h=i['width'],i['height']
                x,y,b,c=a['bbox']
                cl=a['category_id']
                check(1<=cl<=17 and all(map(math.isfinite,[x,y,b,c])) and min(b,c)>0,'class or box')
                check(min(x,y)>=-1e-6 and x+b<=w+1e-6 and y+c<=h+1e-6,'bounds')
                support[categories[cl]]+=1
                positives.add((categories[cl],a['image_id']))
                cx,cy,bw,bh=[float(format(v,'.9f')) for v in ((x+b/2)/w,(y+c/2)/h,b/w,c/h)]
                restored=((cx-bw/2)*w,(cy-bh/2)*h,bw*w,bh*h)
                worst=max(worst,max(abs(u-v) for u,v in zip(restored,a['bbox'])))
            check(worst<=1e-5,'normalized XYWH round trip')
            pos=Counter(c for c,_ in positives)
            check({c:dict(boxes=n,positive_images=pos[c]) for c,n in support.items()}==report['class_support'][s],'support')
            for key,i in images.items():
                r=rows[s,key]
                check(i['file_name']==r['file'] and by_image[key]==r['annotation_count'],'file/count')
                raw=z.read(s+'/'+r['file'])
                check(sha(raw)==r['byte_sha256'],'encoded hash')
                with Image.open(io.BytesIO(raw)) as im:
                    rgb=im.convert('RGB')
                    check(rgb.size==(i['width'],i['height']),'dimensions')
                    h=sha(struct.pack('>II',*rgb.size)+rgb.tobytes())
                    check(h==r['rgb_sha256'] and h not in seen,'RGB identity')
                    seen.add(h)
            result[s]=dict(images=len(images),annotations=len(anns),max_roundtrip_error_px=worst,
                           missing_ppe={c:[support[c],pos[c]] for c in sorted(support) if c.startswith('No ')})
    check(len(seen)==len(rows)==2193,'image roster')
    return result

if __name__=='__main__':
    if len(sys.argv)!=4:
        sys.exit('Usage: python verify_v44_release.py v44.zip E1_V44_A_2026-12-07.zip E1_V43_A_2026-12-06.zip')
    print(json.dumps(verify(*sys.argv[1:]),indent=2))
