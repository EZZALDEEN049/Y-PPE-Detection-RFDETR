#!/usr/bin/env python3
"""Reconstruct V3 from frozen reference and verified ledgers; audit V4.
No original mutation, inference, training, or automatic E1 pass."""
import argparse,io,json,os,tempfile,zipfile
from pathlib import Path
from collections import Counter,defaultdict
from audit_historical_coco import fetch,audit,canonical,digest,file_hash,require,CLASSES
from audit_historical_coco_v2 import read_rows,analyze,group_by
from audit_historical_source_bridge_v2_1 import REFS,REF_EXPECTED
from e1_candidate_review_pilot_v3 import REF_SHA,ROOT

REG=ROOT/'research/y-ppe-q1/E1_V3_UNIFIED_ADJUDICATION_CORRECTION_REGISTER_2026-12-07.json'
V3_COCO={'train':'3d9136d9408f73203094af5a44d208c64cd98c6b236e0237513516b93452e06c',
         'valid':'287e5b1d82c45a573dade4e6cc7d54b546781e61320ec9032bb4a12e48073d16',
         'test':'40c82d4dc0d61a8657251b0a20bbb9b2cae3214d530794eabe3b89117959b627'}
SPLITS=('train','valid','test')

def ann_payload(a,drop_image=False):
    return canonical({k:v for k,v in a.items() if k!='id' and (not drop_image or k!='image_id')})

def write_member(z,name,data):
    i=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0))
    i.create_system=3
    i.external_attr=0o100644<<16
    i.compress_type=zipfile.ZIP_STORED
    z.writestr(i,data)

def write_zip(src,out,docs,raw_test):
    with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_STORED) as dst:
        for s in SPLITS:
            d=docs[s]
            write_member(dst,s+'/_annotations.coco.json',raw_test if s=='test' else canonical(d))
            for im in sorted(d['images'],key=lambda x:x['file_name']):
                name=s+'/'+im['file_name']
                write_member(dst,name,src.read(name))

def choose_duplicate_groups(rows,doc):
    # Exact decoded content. Compare entire annotation payload except image/annotation IDs.
    by=defaultdict(list)
    for a in doc['annotations']:by[a['image_id']].append(a)
    result=[];excluded=set()
    for ph,rs in sorted(group_by(rows,'rgb_sha256').items()):
        if len(rs)<2:continue
        ids=sorted(r['coco_id'] for r in rs)
        signatures={i:Counter(ann_payload(a,True) for a in by[i]) for i in ids}
        equal=all(signatures[ids[0]]==signatures[i] for i in ids)
        keep=ids[0] if equal else None
        drop=[i for i in ids if i!=keep]
        excluded.update(drop)
        members=[]
        for r in sorted(rs,key=lambda x:x['coco_id']):
            i=r['coco_id']
            members.append(dict(coco_id=i,file=r['file'],byte_sha256=r['byte_sha256'],
                label_count=len(by[i]),label_payload_sha256=digest(canonical(sorted(ann_payload(a,True).decode() for a in by[i]))),
                class_counts=dict(Counter(a['category_id'] for a in by[i]))))
        result.append(dict(rgb_sha256=ph,members=members,all_bytes_equal=len({r['byte_sha256'] for r in rs})==1,
            annotation_multisets_equal=equal,keep=keep,exclude=drop,
            disposition='KEEP_LOWEST_COCO_ID' if equal else 'QUARANTINE_ALL_LABEL_CONFLICT'))
    return result,excluded

def verify_reg(reg):
    q=reg['quarantine_rows']; a=reg['annotation_rows']
    require(len(q)==79 and sum(bool(x[2]) for x in q)==39,'V3 quarantine count')
    require(len({(s,i) for s,i,_ in q})==79 and all(s in ('train','valid') for s,i,_ in q),'V3 invalid quarantine')
    require(len(a)==67 and len({x[1] for x in a})==67,'V3 annotation count')
    uncertain=[p for p in reg['visual'] if p['verdict']=='UNCERTAIN_SOURCE_FAMILY']
    ex={(s,i) for s,i,_ in q}
    u=[]
    for p in uncertain:
        s,t=p['split_pair'].split('_')
        l=(s,p['reference_left']);r=(t,p['reference_right'])
        require(l[1] is not None and r[1] is not None,'missing uncertain endpoint')
        require(l in ex or r in ex,'uncontained uncertain edge')
        u.append(dict(pair_id=p['pair_id'],left=list(l),right=list(r),left_quarantined=l in ex,
                      right_quarantined=r in ex,prior_component=p['prior_component'],
                      disposition='CONSERVATIVE_CONTAINMENT_NOT_SOURCE_AUTHENTICATION'))
    require(len(u)==21,'uncertain count')
    return ex,a,u

def reconstruct(ref,reg,root):
    ex,arows,uncertain=verify_reg(reg)
    with zipfile.ZipFile(ref) as src:
        docs={s:json.loads(src.read(s+'/_annotations.coco.json')) for s in SPLITS}
        raw_test=src.read('test/_annotations.coco.json')
        old_train=docs['train']
        ann_by_id={a['id']:a for a in old_train['annotations']}
        require(len(ann_by_id)==len(old_train['annotations']),'duplicate original ann IDs')
        dropids=set()
        for i,d,k in arows:
            require(d in ann_by_id and k in ann_by_id,'missing V3 ann')
            aa,bb=ann_by_id[d],ann_by_id[k]
            require(aa['image_id']==bb['image_id']==i and ('train',i) not in ex and ann_payload(aa)==ann_payload(bb),'V3 correction identity mismatch')
            require(d!=k,'self exclusion')
            dropids.add(d)
        require(not dropids.intersection({k for _,_,k in arows}),'retained annotation removed')
        for s,d in docs.items():
            ids={i['id'] for i in d['images']}
            require(all(i in ids for ss,i in ex if ss==s),'missing exclusion image')
            d['images']=[i for i in d['images'] if (s,i['id']) not in ex]
            keep={i['id'] for i in d['images']}
            d['annotations']=[a for a in d['annotations'] if a['image_id'] in keep and (s!='train' or a['id'] not in dropids)]
            require(digest(raw_test if s=='test' else canonical(d))==V3_COCO[s],'V3 canonical COCO differs')
        prior=root/'v3.zip'
        write_zip(src,prior,docs,raw_test)
        base,_=audit(prior,None)
        require(base['splits']['train']['duplicate_pixel_excess']==2,'V3 duplicate excess changed')
        rows,_,_=read_rows(prior)
        groups,extra=choose_duplicate_groups(rows['train'],docs['train'])
        require(sum(len(g['members'])-1 for g in groups)==2,'duplicate group count mismatch')
        docs['train']['images']=[i for i in docs['train']['images'] if i['id'] not in extra]
        docs['train']['annotations']=[a for a in docs['train']['annotations'] if a['image_id'] not in extra]
        f1,f2=root/'v4a.zip',root/'v4b.zip'
        write_zip(src,f1,docs,raw_test)
        write_zip(src,f2,docs,raw_test)
        require(file_hash(f1)==file_hash(f2),'deterministic rebuild mismatch')
        with zipfile.ZipFile(f1) as z:
            test_names={n for n in z.namelist() if n.startswith('test/')}
            ref_names={n for n in src.namelist() if n.startswith('test/') and not n.endswith('/')}
            require(test_names==ref_names and all(z.read(n)==src.read(n) for n in test_names),'Test changed')
        post,_=audit(f1,None)
        pr,_,_=read_rows(f1)
        pa=analyze(pr)
        require(all(v['exact_byte_groups']==v['exact_rgb_groups']==v['near_candidate_pairs']==0 for v in pa['summary'].values()),'cross-split screen failed')
        require(all(v['duplicate_pixel_excess']==v['duplicate_byte_excess']==0 and v['invalid_boxes']==v['dimension_mismatch']==v['unreferenced_images']==0 and set(v['class_counts'])==CLASSES for v in post['splits'].values()),'integrity/coverage failed')
        require(all(sum(n>0 for n in ss.values())<=1 for ss in pa['lineage']['video_counts'].values()),'named video group crossed')
        manifest=[]
        for s in SPLITS:
            for r in sorted(pr[s],key=lambda x:x['coco_id']):
                manifest.append({k:r[k] for k in ('split','coco_id','file','byte_sha256','rgb_sha256','annotation_count')})
        return dict(status='DETERMINISTIC_CANDIDATE_NOT_FROZEN_NOT_E1_PASS',
            reference_sha256=REF_SHA,register_sha256=digest(REG.read_bytes()),
            v3_coco_sha256_reproduced=V3_COCO,v3_counts={s:{'images':base['splits'][s]['images'],'annotations':base['splits'][s]['annotations']} for s in SPLITS},
            duplicate_groups=groups,additional_train_quarantine_ids=sorted(extra),
            uncertain=uncertain,final_screen=pa['summary'],video_counts=pa['lineage']['video_counts'],
            final_integrity=post['splits'],test_unchanged=True,zip_sha256=post['archive_sha256'],
            second_zip_sha256=file_hash(f2),deterministic_zip_equal=True,manifest_sha256=digest(canonical(manifest)),
            manifest_rows=len(manifest),limitations=['This is a deterministic conservative candidate, not a certified final cohort.',
            'No additional near-box row removal; original data unchanged. No source-family or site independence claim.',
            'All screened V3 exclusions retained. Conflicting-label duplicate groups quarantined rather than relabeled.',
            'Two builds within the same run use stable member order, ZIP_STORED, fixed timestamps and permissions.',
            'No augmentation, training or inference. Raw derivative stays ephemeral.']),manifest

def self_test():
    import copy
    r=lambda i:dict(coco_id=i,file=str(i)+'.jpg',rgb_sha256='x',byte_sha256='b')
    rows=[r(3),r(1)]
    d={'annotations':[dict(id=5,image_id=1,category_id=1,bbox=[0,0,2,2]),dict(id=9,image_id=3,category_id=1,bbox=[0,0,2,2])]}
    g,e=choose_duplicate_groups(rows,d);assert e=={3} and g[0]['keep']==1
    d['annotations'][1]['category_id']=2
    g,e=choose_duplicate_groups(rows,d);assert e=={1,3} and g[0]['keep'] is None
    with tempfile.TemporaryDirectory() as t:
        a,b=Path(t)/'a.zip',Path(t)/'b.zip'
        for p in (a,b):
            with zipfile.ZipFile(p,'w') as z:write_member(z,'a',b'abc')
        assert file_hash(a)==file_hash(b)
    print('V4 synthetic equality, conflict quarantine and ZIP determinism tests passed.')

def main():
    p=argparse.ArgumentParser();p.add_argument('--self-test',action='store_true');p.add_argument('--out',type=Path);a=p.parse_args()
    if a.self_test:self_test();return
    require(a.out is not None,'out required');a.out.mkdir(parents=True,exist_ok=True)
    report={'status':'INCOMPLETE'}
    try:
        k=os.environ.get('ROBOFLOW_API_KEY');require(bool(k),'missing secret')
        reg=json.loads(REG.read_text())
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);ref=root/'reference.zip'
            identity=fetch(REFS['yolo_ref_v2'],ref,k)
            require(file_hash(ref)==REF_SHA,'reference drift')
            audit(ref,REF_EXPECTED)
            report,manifest=reconstruct(ref,reg,root)
            report['identity']=identity
            (a.out/'membership_manifest.json').write_bytes(canonical(manifest))
    except Exception as exc:
        report['failure_type']=type(exc).__name__
        raise SystemExit('V4 incomplete: '+type(exc).__name__) from None
    finally:
        (a.out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
