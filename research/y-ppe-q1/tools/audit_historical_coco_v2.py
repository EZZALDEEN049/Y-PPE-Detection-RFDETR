#!/usr/bin/env python3
"""Historical export identity, candidate lineage and cross-split dHash screening.
No training, inference, image export, original mutation or scientific pass claim.
"""
import argparse
import io
import json
import os
import re
import struct
import tempfile
import zipfile
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from PIL import Image
from audit_historical_coco import TARGETS, EXPECTED, audit, canonical, compare, digest, fetch, require

V1_SHA = {
    'yolo_v1': 'f07e4ac3651a96ab54eabe968bcc397157a6e3c86bd7d0e1f7fe8ecb03e22eb0',
    'rf_v2': 'd0cce7cc974314b40f444734e4d4ce911950d2f416a64e869fec335f83cccc91',
}
D = 8
SPLITS = tuple(EXPECTED)
GROUPS = ('Sapi-7_mp4', 'RPReplay_Final1667001201_MP4', '43_MOV')


def stem(name):
    """Export-name token, NOT a verified original ID or mosaic parent."""
    base = Path(name).name
    m = re.fullmatch(r'(.+)\.rf\.[0-9a-fA-F]{32}\.[^.]+', base)
    return m.group(1) if m else None


def dhash(image):
    a = list(image.convert('L').resize((9, 8), Image.Resampling.LANCZOS).getdata())
    return sum(int(a[y*9+x] > a[y*9+x+1]) << (y*8+x)
               for y in range(8) for x in range(8))


def read_rows(path):
    rows = {s: [] for s in SPLITS}
    box_stats, metadata = {}, {}
    with zipfile.ZipFile(path) as z:
        for s in SPLITS:
            d = json.loads(z.read(s+'/_annotations.coco.json'))
            imap = {i['id']: i for i in d['images']}
            boxes = defaultdict(list)
            excess = []
            for a in d['annotations']:
                boxes[a['image_id']].append(a)
                x,y,w,h = a['bbox']
                im = imap[a['image_id']]
                e = max(0,-x,-y,x+w-im['width'],y+h-im['height'])
                if e > 1e-6:
                    excess.append(e)
            box_stats[s] = dict(flags=len(excess), over_1px=sum(x>1 for x in excess),
                                max_excess_px=max(excess, default=0))
            metadata[s] = dict(top_level_keys=sorted(d),
                image_keys=sorted(set().union(*(set(i) for i in d['images']))),
                annotation_keys=sorted(set().union(*(set(a) for a in d['annotations']))),
                # No arbitrary metadata values, URLs or EXIF published.
                potential_lineage_fields=sorted({k for i in d['images'] for k in i
                    if any(t in k.lower() for t in ('parent','source','augment','mosaic','original'))}))
            for im in d['images']:
                name = im['file_name']
                raw = z.read(s+'/'+name)
                with Image.open(io.BytesIO(raw)) as image:
                    rgb = image.convert('RGB')
                    ph = digest(struct.pack('>II', *rgb.size)+rgb.tobytes())
                    dh = dhash(rgb)
                rows[s].append(dict(split=s, coco_id=im['id'], file=name,
                    byte_sha256=digest(raw), rgb_sha256=ph,
                    name_token=stem(name), dhash64=f'{dh:016x}',
                    annotation_count=len(boxes[im['id']])))
    return rows, box_stats, metadata


def group_by(rows, key):
    out = defaultdict(list)
    for r in rows:
        if r[key] is not None:
            out[r[key]].append(r)
    return out


def ref(r):
    return {k:r[k] for k in ('split','coco_id','file','byte_sha256','rgb_sha256','name_token')}


def analyze(rows):
    exact, near, summary = {}, {}, {}
    for a,b in combinations(SPLITS,2):
        k = a+'_'+b
        ex = {}
        for field in ('byte_sha256','rgb_sha256'):
            aa,bb=group_by(rows[a],field),group_by(rows[b],field)
            ex[field]=[dict(hash=h, left=[ref(r) for r in aa[h]], right=[ref(r) for r in bb[h]])
                       for h in sorted(set(aa)&set(bb))]
        exact[k]=ex
        n=[]
        histogram=Counter()
        a_hash=[(r,int(r['dhash64'],16)) for r in rows[a]]
        b_hash=[(r,int(r['dhash64'],16)) for r in rows[b]]
        exact_pairs=0
        for r,x in a_hash:
            for q,y in b_hash:
                if r['rgb_sha256']==q['rgb_sha256']:
                    exact_pairs+=1
                    continue
                dist=(x^y).bit_count()
                if dist<=D:
                    histogram[dist]+=1
                    n.append(dict(left=ref(r),right=ref(q),distance=dist))
        near[k]=n
        summary[k]=dict(comparisons=len(a_hash)*len(b_hash), exact_rgb_pairs=exact_pairs,
            exact_byte_groups=len(ex['byte_sha256']), exact_rgb_groups=len(ex['rgb_sha256']),
            near_candidate_pairs=len(n), near_distance_histogram=dict(sorted(histogram.items())),
            distinct_left_candidates=len({r['left']['coco_id'] for r in n}),
            distinct_right_candidates=len({r['right']['coco_id'] for r in n}))
    allrows=[r for s in SPLITS for r in rows[s]]
    name_groups=group_by(allrows,'name_token')
    cross_names=[dict(token=k,counts=dict(Counter(r['split'] for r in v)))
                 for k,v in sorted(name_groups.items()) if len({r['split'] for r in v})>1]
    # Prefix matching is documentary screening, not authenticated group membership.
    normalize=lambda x: re.sub('[^a-z0-9]','',x.lower())
    video={g:{s:[ref(r) for r in rows[s] if normalize(r['file']).startswith(normalize(g))]
              for s in SPLITS} for g in GROUPS}
    token_hist=Counter(len(v) for v in group_by(rows['train'],'name_token').values())
    lineage=dict(train_name_tokens=len(group_by(rows['train'],'name_token')),
        train_token_multiplicity_histogram=dict(sorted(token_hist.items())),
        train_missing_token=sum(r['name_token'] is None for r in rows['train']),
        cross_split_token_groups=len(cross_names),
        video_counts={g:{s:len(v) for s,v in ss.items()} for g,ss in video.items()},
        authenticated_mosaic_parent_ids=0)
    return dict(exact=exact, near=near, summary=summary, cross_names=cross_names,
                video=video, lineage=lineage)


def paired_train(a,b):
    aa,bb=group_by(a,'rgb_sha256'),group_by(b,'rgb_sha256')
    matches=sum(min(len(aa[h]),len(bb[h])) for h in aa.keys()&bb.keys())
    token_a=group_by(a,'name_token');token_b=group_by(b,'name_token')
    common=set(token_a)&set(token_b)
    return dict(rgb_matched_multiplicity=matches,
        common_name_tokens=len(common),
        left_only_name_tokens=len(set(token_a)-set(token_b)),
        right_only_name_tokens=len(set(token_b)-set(token_a)),
        same_token_multiplicity=sum(len(token_a[t])==len(token_b[t]) for t in common),
        cross_version_common_rgb_with_same_name_token=sum(
            sum((Counter(r['name_token'] for r in aa[h]) &
                 Counter(r['name_token'] for r in bb[h])).values()) for h in aa.keys()&bb.keys()),
        note='Name tokens and RGB match do not establish original source or mosaic parentage.')


def self_test():
    from PIL import Image
    im=Image.new('RGB',(9,8))
    for y in range(8):
        for x in range(9): im.putpixel((x,y),(255-20*x,)*3)
    assert dhash(im)==2**64-1
    assert stem('ppe_0466_jpg.rf.'+'a'*32+'.jpg')=='ppe_0466_jpg'
    assert stem('other.jpg') is None
    def r(s,i,ph,dh,token):
        return dict(split=s,coco_id=i,file=token+'.jpg',byte_sha256=ph,rgb_sha256=ph,
                    name_token=token,dhash64=f'{dh:016x}',annotation_count=1)
    rows={'train':[r('train',1,'a',0,'x'),r('train',2,'b',1,'y')],
          'valid':[r('valid',1,'c',2**64-1,'z')],
          'test':[r('test',1,'a',0,'x')]}
    a=analyze(rows)
    assert a['summary']['train_test']['exact_rgb_pairs']==1
    assert a['summary']['train_test']['near_candidate_pairs']==1
    assert a['near']['train_test'][0]['distance']==1
    assert a['lineage']['cross_split_token_groups']==1
    assert paired_train(rows['train'],rows['train'])['rgb_matched_multiplicity']==2
    print('V2 synthetic identity/lineage/near-candidate tests passed.')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--self-test',action='store_true')
    p.add_argument('--out',type=Path)
    args=p.parse_args()
    if args.self_test:
        self_test();return
    require(args.out is not None,'output directory required')
    args.out.mkdir(parents=True,exist_ok=True)
    report={'schema':'y-ppe/e1-historical-v2','status':'INCOMPLETE','dhash_threshold':D,
        'archives':{},'limitations':[
        'Fresh historical-version exports, not authenticated training-time files.',
        'dHash is exhaustive over cross-split pairs but not exhaustive over visual similarity; no source-family adjudication.',
        'Export filename token is a candidate anchor, not a source identifier or mosaic parent list.',
        'No training, inference, or originals modified.']}
    try:
        key=os.environ.get('ROBOFLOW_API_KEY')
        require(bool(key),'missing secret')
        with tempfile.TemporaryDirectory() as temp:
            allrows,indices,details={},{},{}
            for label,target in TARGETS.items():
                path=Path(temp)/(label+'.zip')
                identity=fetch(target,path,key)
                base,idx=audit(path,EXPECTED)
                require(base['archive_sha256']==V1_SHA[label],'archive differs from V1; stop before pooling')
                require(all(v['expected_count_match'] for v in base['splits'].values()),'split count changed')
                rows,boxes,metadata=read_rows(path)
                out=analyze(rows)
                allrows[label]=rows;indices[label]=idx;details[label]=out
                report['archives'][label]=dict(identity=identity,archive_sha256=base['archive_sha256'],
                    archive_bytes=base['archive_bytes'],v1_sha_match=True,
                    exact=out['exact'],cross_split=out['summary'],lineage=out['lineage'],
                    box_boundary=boxes,metadata=metadata)
                # Only metadata, not raw images; no URLs or key.
                (args.out/(label+'_candidates.json')).write_bytes(canonical(
                    dict(near=out['near'],cross_names=out['cross_names'],video=out['video'])))
            report['comparison']=compare(indices['yolo_v1'],indices['rf_v2'])
            report['train_lineage_comparison']=paired_train(allrows['yolo_v1']['train'],allrows['rf_v2']['train'])
            report['status']='AUDIT_EXECUTED_NOT_E1_PASS'
    except Exception as exc:
        report['failure_type']=type(exc).__name__
        raise SystemExit('V2 audit incomplete: '+type(exc).__name__) from None
    finally:
        (args.out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
