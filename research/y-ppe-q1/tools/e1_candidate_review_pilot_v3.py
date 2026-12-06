#!/usr/bin/env python3
"""Provisional quarantine sensitivity dataset and encrypted visual review handoff.
No source changes, no new labels, no training, no scientific gate pass.
"""
import argparse,csv,io,json,os,re,struct,tempfile,zipfile
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations
from PIL import Image,ImageOps,ImageDraw
from cryptography.hazmat.primitives import serialization,hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from audit_historical_coco import TARGETS,EXPECTED,fetch,audit,require,canonical,digest
from audit_historical_coco_v2 import V1_SHA,SPLITS,read_rows,analyze,ref,group_by,GROUPS
from audit_historical_source_bridge_v2_1 import REFS,REF_EXPECTED

REF_SHA='da96b70a95f527d3e3168d31358f093a74a5d5df5de72b9e3e8e494890c26543'
PUBLIC_KEY=b"""-----BEGIN PUBLIC KEY-----
MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEAsMn/LA7giDPqHK3G5vKT
/9A1B7wwhWorM2xhbevHt8XKQdLmhDiKTI5/S8I+o8sfwJsmsF23msgKNSdWsdTf
wsa+37a7AfaP4WbPgluzg+8Wp0z/ouOifnuNnNkoFdSm3OI5keLBkWOx9aPoe6rh
aE1BGrlKoGKg0nneK5RuwcGP6qZxXVHlGifwhtVXz/Hs4V4JahmfK8dHBIOHnI6D
pnhUjNN3Xr2H+/S2COMukCPMSZaRSWxUw+qfZYZRBo0k5ZlrQaFGOWzwfvE0xm2B
t32Zdvve6x1tyTjvKa+D1gDUPHUHcMbUQM18BEvxvRJh/DMj+1uoTuC4Ie9bXttr
9uc0RVcEd3kVJ8Y4lVOtUoOsUGNNCRPC2XgmPj1nzRQIwd2MHouGEvpsK5tIVbL4
HTpUehSjbrGX+ldOCpeZPdt9+ezMivtaSBF3EOmaUDIjXKJxpxX2N9+iQSCz+lMs
pNpO77Rs8eQfmJ7GtX9aDiTdL64E3DAPQ9LOGAVDnE5rAgMBAAE=
-----END PUBLIC KEY-----"""
ROOT=Path(__file__).resolve().parents[3]
PRIOR=ROOT/'cross_domain_reliability/stage2_data_audit/results/Y-PPE_v2_conservative_file_correction_manifest_2026-09-19.csv'
RANK={'train':0,'valid':1,'test':2}
AAD=b'Y-PPE-E1-V3-visual-review'

def key(r):
    return (r['split'],r['coco_id'])

def seal(payload,out):
    pub=serialization.load_pem_public_key(PUBLIC_KEY)
    aes=AESGCM.generate_key(bit_length=256)
    nonce=os.urandom(12)
    wrapped=pub.encrypt(aes,padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
    (out/'review.enc').write_bytes(nonce+AESGCM(aes).encrypt(nonce,payload,AAD))
    (out/'review.key.enc').write_bytes(wrapped)

def make_sheets(pairs,archives,out):
    """Reduced resolution visual aids; only encrypted payload leaves runner."""
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED) as z:
        for start in range(0,len(pairs),6):
            batch=pairs[start:start+6]
            canvas=Image.new('RGB',(840,len(batch)*330),'white')
            draw=ImageDraw.Draw(canvas)
            for j,p in enumerate(batch):
                row=p['historical'][0]
                y=j*330
                draw.text((10,y+5),f"{p['pair_id']} | {p['split_pair']} | Hamming {p['distance']}",fill='black')
                for side,x in [('left',10),('right',425)]:
                    r=row[side]
                    data=archives[row['archive']].read(r['split']+'/'+r['file'])
                    require(digest(data)==r['byte_sha256'],'visual source hash mismatch')
                    with Image.open(io.BytesIO(data)) as im:
                        rgb=im.convert('RGB')
                        require(digest(struct.pack('>II',*rgb.size)+rgb.tobytes())==r['rgb_sha256'],'visual RGB hash mismatch')
                        thumb=ImageOps.contain(rgb,(400,290))
                        canvas.paste(thumb,(x+(400-thumb.width)//2,y+30+(290-thumb.height)//2))
                draw.line((0,y+328,840,y+328),fill='gray',width=2)
            img=io.BytesIO();canvas.save(img,format='JPEG',quality=88)
            z.writestr(f'pairs_{start+1:03d}_{start+len(batch):03d}.jpg',img.getvalue())
        z.writestr('pair_index.json',canonical(pairs))
    seal(b.getvalue(),out)

def run(args,out):
    key_api=os.environ.get('ROBOFLOW_API_KEY')
    require(bool(key_api),'missing secret')
    with tempfile.TemporaryDirectory() as td:
        root=Path(td)
        allpaths={};hist_results={}
        for label,target in TARGETS.items():
            path=root/(label+'.zip');fetch(target,path,key_api);s,_=audit(path,EXPECTED)
            require(s['archive_sha256']==V1_SHA[label],'historical archive drift')
            rows,_,_=read_rows(path)
            hist_results[label]=analyze(rows)
            allpaths[label]=path
        rp=root/'ref.zip';fetch(REFS['yolo_ref_v2'],rp,key_api)
        base,_=audit(rp,REF_EXPECTED)
        require(base['archive_sha256']==REF_SHA,'reference archive drift')
        rows,_,_=read_rows(rp);ra=analyze(rows)
        rowmap={key(r):r for s in SPLITS for r in rows[s]}
        byr={s:group_by(rows[s],'rgb_sha256') for s in SPLITS}
        byfile={(s,r['file']):r for s in SPLITS for r in rows[s]}
        require(len(byfile)==len(rowmap)==2327,'reference roster mismatch')
        pairs={}
        for label,h in hist_results.items():
            for split,entries in h['near'].items():
                for e in entries:
                    k=(split,e['left']['rgb_sha256'],e['right']['rgb_sha256'])
                    p=pairs.setdefault(k,dict(split_pair=split,distance=e['distance'],historical=[]))
                    require(p['distance']==e['distance'],'distance inconsistency')
                    p['historical'].append(dict(archive=label,left=e['left'],right=e['right']))
        pairs=sorted(pairs.values(),key=lambda p:(p['distance'],p['split_pair'],p['historical'][0]['left']['rgb_sha256'],p['historical'][0]['right']['rgb_sha256']))
        require(len(pairs)==77 and sum(p['distance']<=2 for p in pairs)==22,'historical candidate count changed')
        parent={k:k for k in rowmap}
        reasons=defaultdict(set)
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]];x=parent[x]
            return x
        def union(a,b,reason):
            a,b=key(a),key(b)
            reasons[a].add(reason);reasons[b].add(reason)
            x,y=find(a),find(b)
            if x!=y:parent[y]=x
        def join(rs,reason):
            if rs:
                for r in rs[1:]:union(rs[0],r,reason)
        # Direct reference screening. Quarantine is a sensitivity rule, not adjudication.
        for split,e in ra['exact'].items():
            for g in e['rgb_sha256']:join(g['left']+g['right'],'REFERENCE_EXACT_RGB')
        for split,es in ra['near'].items():
            for e in es:union(e['left'],e['right'],'REFERENCE_DHASH_LE8_UNADJUDICATED')
        # Historical pairs bridged by exact RGB only, including all ambiguous matches.
        for i,p in enumerate(pairs,1):
            p['pair_id']=f'VP{i:03d}'
            e=p['historical'][0]
            p['reference']={s:[ref(r) for r in byr[e[s]['split']].get(e[s]['rgb_sha256'],[])] for s in ('left','right')}
            a,b=p['reference']['left'],p['reference']['right']
            if a and b:
                join(a+b,'HISTORICAL_DHASH_LE8_BRIDGED')
            p['prior_component']=None
            p['visual_status']='REVIEW_PENDING'
        # Reconcile previous frozen correction manifest by exact split+export name.
        manifest=list(csv.DictReader(PRIOR.open(encoding='utf-8')))
        components=defaultdict(list);prior_byfile={};missing=[]
        prior_exclusions=set()
        for m in manifest:
            f=(m['split'],m['file'])
            r=byfile.get(f)
            if r is None:missing.append(f);continue
            components[m['component_id']].append(r);prior_byfile[f]=m
            if m['action']=='exclude':prior_exclusions.add(key(r))
        require(not missing and len(manifest)==65 and len(prior_exclusions)==39,'prior manifest identity/count mismatch')
        for cid,rs in components.items():join(rs,'PRIOR_CORRECTION_COMPONENT_'+cid)
        for p in pairs:
            a,b=p['reference']['left'],p['reference']['right']
            if len(a)==len(b)==1:
                am=prior_byfile.get((a[0]['split'],a[0]['file']));bm=prior_byfile.get((b[0]['split'],b[0]['file']))
                if am and bm and am['component_id']==bm['component_id']:
                    p['prior_component']={'id':am['component_id'],'left_reason':am['reason'],'right_reason':bm['reason']}
        for g,ss in ra['video'].items():join([r for v in ss.values() for r in v],'VIDEO_PREFIX_'+g)
        groups=defaultdict(list)
        for k,r in rowmap.items():groups[find(k)].append(r)
        exclude=set(prior_exclusions)
        for rs in groups.values():
            hi=max(RANK[r['split']] for r in rs)
            for r in rs:
                if RANK[r['split']]<hi:exclude.add(key(r))
        require(all(s!='test' for s,i in exclude),'test exclusion forbidden')
        ledger=[dict(**ref(rowmap[k]),reasons=sorted(reasons[k]),action='QUARANTINE_PILOT_NOT_FINAL',prior_exclusion=k in prior_exclusions) for k in sorted(exclude)]
        # Materialize an ephemeral reference derivative. Exact full annotation semantics excluding ID
        # collapsed only in Train. No near-row deletion, clipping or relabeling.
        derivative=root/'pilot.zip';removed=[];counts={}
        with zipfile.ZipFile(rp) as src,zipfile.ZipFile(derivative,'w',zipfile.ZIP_DEFLATED) as dst:
            for s in SPLITS:
                jf=s+'/_annotations.coco.json';raw=src.read(jf);d=json.loads(raw)
                retained=[i for i in d['images'] if (s,i['id']) not in exclude]
                ids={i['id'] for i in retained};anns=[];seen={}
                for a in d['annotations']:
                    if a['image_id'] not in ids:continue
                    if s=='train':
                        k=canonical({k:v for k,v in a.items() if k!='id'})
                        if k in seen:
                            removed.append(dict(split=s,image_id=a['image_id'],exclude_annotation_id=a['id'],keep_annotation_id=seen[k],signature_sha256=digest(k)))
                            continue
                        seen[k]=a['id']
                    anns.append(a)
                d['images']=retained;d['annotations']=anns
                dst.writestr(jf,raw if s=='test' else canonical(d))
                for i in retained:dst.writestr(s+'/'+i['file_name'],src.read(s+'/'+i['file_name']))
                counts[s]={'images':len(retained),'annotations':len(anns)}
        post,_=audit(derivative,None);pr,_,_=read_rows(derivative);pa=analyze(pr)
        with zipfile.ZipFile(rp) as src,zipfile.ZipFile(derivative) as dst:
            testfiles=[n for n in dst.namelist() if n.startswith('test/')]
            original=[n for n in src.namelist() if n.startswith('test/') and not n.endswith('/')]
            test_unchanged=set(testfiles)==set(original) and all(src.read(n)==dst.read(n) for n in testfiles)
        require(test_unchanged,'test changed')
        require(all(v['exact_rgb_groups']==0 and v['near_candidate_pairs']==0 for v in pa['summary'].values()),'residual screen failed')
        require(all(sum(n>0 for n in ss.values())<=1 for ss in pa['lineage']['video_counts'].values()),'residual named video group')
        with zipfile.ZipFile(allpaths['yolo_v1']) as y,zipfile.ZipFile(allpaths['rf_v2']) as r:
            make_sheets(pairs,{'yolo_v1':y,'rf_v2':r},out)
        (out/'candidate_ledger.json').write_bytes(canonical(pairs))
        (out/'quarantine_ledger.json').write_bytes(canonical(ledger))
        (out/'annotation_correction_ledger.json').write_bytes(canonical(removed))
        report=dict(status='PILOT_MATERIALIZED_NOT_FROZEN_NOT_E1_PASS',reference_sha256=REF_SHA,
            candidate_pairs=len(pairs),priority_pairs=sum(p['distance']<=2 for p in pairs),
            historical_pair_mapping_counts=dict(Counter('both' if p['reference']['left'] and p['reference']['right'] else 'one' if p['reference']['left'] or p['reference']['right'] else 'none' for p in pairs)),
            prior_component_pairs=sum(p['prior_component'] is not None for p in pairs),
            prior_manifest_rows=len(manifest),prior_exclusions=len(prior_exclusions),
            excluded_images=dict(Counter(s for s,i in exclude)),counts=counts,exact_annotation_rows_removed=len(removed),
            reference_screen=ra['summary'],post_screen=pa['summary'],post_video_counts=pa['lineage']['video_counts'],
            test_unchanged=test_unchanged,derivative_sha256=post['archive_sha256'],post_integrity=post['splits'],
            encrypted_visual_review=True,limitations=['Quarantine all direct dHash candidates and bridged groups as a conservative sensitivity pilot, not confirmed leakage.',
            'No new source/session/site authentication. Not eligible for training or scoring.',
            'Exact annotation collapse on full COCO rows excluding ID in retained Train only; distinct from native 65 and previous YOLO export 68.',
            'Derivative ZIP ephemeral; only metadata and encrypted reduced-resolution review sheets uploaded.'])
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    try:run(a,a.out)
    except Exception as e:
        (a.out/'failure.json').write_text(json.dumps({'status':'INCOMPLETE','failure_type':type(e).__name__}))
        raise SystemExit('E1 pilot incomplete: '+type(e).__name__) from None
if __name__=='__main__':main()
