#!/usr/bin/env python3
"""Build exact V4.3 then bounded V4.4; no training."""
import argparse,json,os,re,shutil,tempfile,zipfile
from pathlib import Path
from collections import Counter
from audit_historical_coco import fetch,audit,canonical,digest,file_hash,require,CLASSES
from audit_historical_coco_v2 import read_rows,analyze
from audit_historical_source_bridge_v2_1 import REFS,REF_EXPECTED
from e1_candidate_review_pilot_v3 import REF_SHA,ROOT
from e1_deterministic_rebuild_v4 import REG,reconstruct,write_zip
from e1_direct_coco_review_candidate_v4_2 import scan
SPLITS=('train','valid','test')
V42='a55f19b0c573589bd5473160140dc171814e6cd654d245e2e74a459a002149b9'
REG_SHA='4fe0af9db75f51d06546d239bbf017ee70b6a7277083c06a99d8c05c255ac283'
EX={41:11,975:4,1010:5,1068:10,1304:11,1318:1,577:1,803:5,417:1}
V43_MANIFEST='10b40ed9b231603dcd00c875882c20a0bd7567156de774be1471c6a2d554e7e1'
SEER=ROOT/'research/seer-ppe'
ENDPOINTS={'No Hard Hat','No Gloves','No Face Mask','No Safety Boots','No Safety Vest','No Safety Attire'}
def norm(s):return re.sub(r'[^a-z0-9]','',s.lower())
def token(s):return norm(s.split('.rf.')[0])
def load(z):return {s:json.loads(z.read(s+'/_annotations.coco.json')) for s in SPLITS}
def mapping(docs,split,name):
    return sorted(i['id'] for i in docs[split]['images'] if token(i['file_name'])==norm(name))
def provenance(docs):
    prev=json.loads((SEER/'ORIGINAL_99_VALID_SOURCE_FAMILY_PAIRS_2026-11-21_V14.json').read_text())
    rows=[]
    for p in prev['pair_rows']:
        a=mapping(docs,'train',p['original_train_filename']);b=mapping(docs,'valid',p['original_valid_filename'])
        rows.append(dict(train_native_id=p['train_id'],valid_native_id=p['valid_id'],train_name=p['original_train_filename'],valid_name=p['original_valid_filename'],train_ids=a,valid_ids=b,prior_high=p['technical_high_same_frame_candidate'],ssim=p['gray_ssim'],prior_hold=p['prior_specific_valid_hold'],both_retained=bool(a and b)))
    require(len(rows)==280 and sum(r['prior_high'] for r in rows)==12,'prior evidence mismatch')
    sites=json.loads((SEER/'SOURCE_FAMILY_EXPANSION_2026-11-18_V03.json').read_text())
    sr=[]
    for g in sites['confirmed_named_site_groups']:
        members=[dict(split=x['split'],name=x['filename'],native_id=x['image_id'],ids=mapping(docs,x['split'],x['filename'])) for x in sites['images'] if x.get('site_id')==g['site_id']]
        sr.append(dict(site=g['site_id'],members=members,retained_splits=sorted({m['split'] for m in members if m['ids']})))
    prior=json.loads((SEER/'SOURCE_FAMILY_EVIDENCE_PRIORITY_11_2026-11-21_V15.json').read_text())
    pr=[]
    for p in prior['review_packets']:
        a=mapping(docs,'train',p['nearest_direct_train_filename'])
        b=[i['id'] for i in docs['valid']['images'] if i['file_name']==p['verified_clean17_valid_filename']]
        pr.append(dict(valid_native_id=p['source_id'],valid_name=p['original_valid_filename'],valid_ids=b,train_name=p['nearest_direct_train_filename'],train_ids=a,flags=p['prior_screening_indicators'],status=p['research_status'],both_retained=bool(a and b)))
    return dict(pair_rows=rows,sites=sr,priority=pr,summary=dict(total_pairs=len(rows),both_retained=sum(r['both_retained'] for r in rows),high_both_retained=sum(r['both_retained'] and r['prior_high'] for r in rows),prior_hold_both_retained=sum(r['both_retained'] and r['prior_hold'] for r in rows),site_crossings=sum(len(g['retained_splits'])>1 for g in sr),priority_both_retained=sum(r['both_retained'] for r in pr),priority_valid_retained=sum(bool(r['valid_ids']) for r in pr)))
def support(docs):
    out={}
    for s,d in docs.items():
        names={c['id']:c['name'] for c in d['categories']}
        count=Counter();positive={}
        for a in d['annotations']:
            n=names[a['category_id']];count[n]+=1;positive.setdefault(n,set()).add(a['image_id'])
        out[s]={n:dict(boxes=count[n],positive_images=len(positive.get(n,set()))) for n in sorted(CLASSES)}
        require(all(v['boxes']>0 for v in out[s].values()),'class absent')
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);args=p.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
    report={'status':'INCOMPLETE'}
    try:
        key=os.environ.get('ROBOFLOW_API_KEY');require(bool(key),'missing secret')
        require(file_hash(REG)==REG_SHA,'register drift')
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);ref=root/'reference.zip';fetch(REFS['yolo_ref_v2'],ref,key);require(file_hash(ref)==REF_SHA,'reference drift');audit(ref,REF_EXPECTED)
            reconstruct(ref,json.loads(REG.read_text()),root)
            with zipfile.ZipFile(root/'v4a.zip') as z:
                docs=load(z);raw_test=z.read('test/_annotations.coco.json')
                require(sum(a['id']==11740 and a['image_id']==1601 for a in docs['train']['annotations'])==1,'V4.2 correction mismatch')
                docs['train']['annotations']=[a for a in docs['train']['annotations'] if a['id']!=11740]
                write_zip(z,root/'v42.zip',docs,raw_test)
            require(file_hash(root/'v42.zip')==V42,'V4.2 archive drift')
            with zipfile.ZipFile(root/'v42.zip') as z:
                docs=load(z);raw_test=z.read('test/_annotations.coco.json')
                before=provenance(docs);support_before=support(docs)
                d=docs['train'];counts=Counter(a['image_id'] for a in d['annotations'])
                require(all(counts[i]==n for i,n in EX.items()) and set(EX)<=set(i['id'] for i in d['images']),'quarantine identity/count mismatch')
                removed=[dict(id=i['id'],file=i['file_name'],sha256=digest(z.read('train/'+i['file_name'])),annotations=counts[i['id']]) for i in d['images'] if i['id'] in EX]
                d['images']=[i for i in d['images'] if i['id'] not in EX];d['annotations']=[a for a in d['annotations'] if a['image_id'] not in EX]
                f=root/'v43.zip';write_zip(z,f,docs,raw_test)
                with zipfile.ZipFile(f) as dst:
                    for s in ('valid','test'):
                        ns={n for n in z.namelist() if n.startswith(s+'/')}
                        require(ns=={n for n in dst.namelist() if n.startswith(s+'/')} and all(z.read(n)==dst.read(n) for n in ns),'held-out change')
            post,_=audit(f,None);rows,_,_=read_rows(f);cross=analyze(rows);after=provenance(docs);sup=support(docs)
            require(all(v['duplicate_pixel_excess']==v['duplicate_byte_excess']==v['invalid_boxes']==v['dimension_mismatch']==v['unreferenced_images']==v['outside_boxes']==0 and set(v['class_counts'])==CLASSES for v in post['splits'].values()),'integrity failed')
            require(all(v['exact_byte_groups']==v['exact_rgb_groups']==v['near_candidate_pairs']==0 for v in cross['summary'].values()),'cross screen failed')
            require(all(not v for v in scan(docs).values()),'near box failed')
            require(all(sum(n>0 for n in v.values())<=1 for v in cross['lineage']['video_counts'].values()),'video prefix crossing')
            manifest=[{k:r[k] for k in ('split','coco_id','file','byte_sha256','rgb_sha256','annotation_count')} for s in SPLITS for r in sorted(rows[s],key=lambda r:r['coco_id'])]
            require(digest(canonical(manifest))==V43_MANIFEST,'manifest differs from predeclared projection')
            expected={'train':(1546,11527),'valid':(455,3458),'test':(234,1131)}
            require(all((post['splits'][s]['images'],post['splits'][s]['annotations'])==expected[s] for s in SPLITS),'count mismatch')
            # V4.3 is verified before any additional membership changes.
            require(file_hash(f)=='fb922f03a2f9e3ffd3ba769bd2307fa880f4133fc5f7571cc62b979ead0269cd','V4.3 drift')
            parent_support=sup
            parent_source=after['summary']
            expected_ids={'train':{256,258,270,280,358,390,430,610,625,780,799,800,879,913,1003,1014,1044,1079,1081,1099,1237,1323,1340,1401,1436,1458,1464,1507,1535,1541,1586,1623},'valid':{14,35,62,82,139,350,351,419,423,443},'test':set()}
            specific={1458:'POSSIBLE_SHARED_EXCAVATION',430:'POSSIBLE_NAMED_SITE_AND_PRIOR_HOLD',258:'PROBABLE_EDITED_TRAIN_DERIVATIVE',1014:'PRECAUTION_PRIOR_HOLD_EDGE',270:'PRECAUTION_PRIOR_HOLD_EDGE',780:'PRECAUTION_PRIOR_HOLD_EDGE',1535:'PRECAUTION_PRIOR_HOLD_EDGE'}
            ledger=[]
            for s in SPLITS:
                d=docs[s]; cnt=Counter(a['image_id'] for a in d['annotations'])
                ex={i['id'] for i in d['images'] if (s!='test' and i['file_name'].startswith('TimePhoto_-_-_jpg.rf.')) or (s=='train' and i['id'] in specific)}
                require(ex==expected_ids[s],'V4.4 exact exclusion IDs mismatch')
                for i in d['images']:
                    if i['id'] in ex:
                        r=next(r for r in manifest if r['split']==s and r['coco_id']==i['id'])
                        ledger.append(dict(**r,reason=specific.get(i['id'],'UNRESOLVED_TIMEPHOTO_COLLISION') if s=='train' else 'UNRESOLVED_TIMEPHOTO_COLLISION'))
                d['images']=[i for i in d['images'] if i['id'] not in ex]
                d['annotations']=[a for a in d['annotations'] if a['image_id'] not in ex]
            require(len(ledger)==42 and sum(r['annotation_count'] for r in ledger)==741,'exclusion count mismatch')
            final=root/'v44.zip'
            with zipfile.ZipFile(f) as src:
                write_zip(src,final,docs,src.read('test/_annotations.coco.json'))
                with zipfile.ZipFile(final) as dst:
                    ns={n for n in src.namelist() if n.startswith('test/')}
                    require(ns=={n for n in dst.namelist() if n.startswith('test/')} and all(src.read(n)==dst.read(n) for n in ns),'Test changed')
            post,_=audit(final,None);rows,_,_=read_rows(final);cross=analyze(rows);after=provenance(docs);sup=support(docs)
            require(all(v['duplicate_pixel_excess']==v['duplicate_byte_excess']==v['invalid_boxes']==v['dimension_mismatch']==v['unreferenced_images']==v['outside_boxes']==0 and set(v['class_counts'])==CLASSES for v in post['splits'].values()),'V4.4 integrity failed')
            require(all(v['exact_byte_groups']==v['exact_rgb_groups']==v['near_candidate_pairs']==0 for v in cross['summary'].values()),'V4.4 cross screen failed')
            require(all(not v for v in scan(docs).values()),'V4.4 near box failed')
            require(all(sum(n>0 for n in v.values())<=1 for v in cross['lineage']['video_counts'].values()),'video crossing')
            manifest44=[{k:r[k] for k in ('split','coco_id','file','byte_sha256','rgb_sha256','annotation_count')} for s in SPLITS for r in sorted(rows[s],key=lambda r:r['coco_id'])]
            require(digest(canonical(manifest44))=='593a3cb1c09b1593cd2eb9b83ee74bc82f7437004cb67523b7f391aa3a9f6012','V4.4 projection mismatch')
            expected={'train':(1514,10958),'valid':(445,3286),'test':(234,1131)}
            require(all((post['splits'][s]['images'],post['splits'][s]['annotations'])==expected[s] for s in SPLITS),'V4.4 count mismatch')
            require(all(after['summary'][k]==0 for k in ('high_both_retained','prior_hold_both_retained','site_crossings','priority_both_retained')),'targeted risk residual')
            taxonomy={s:sorted([[c['id'],c['name']] for c in d['categories']]) for s,d in docs.items()}
            require(taxonomy['train']==taxonomy['valid']==taxonomy['test'],'taxonomy mismatch')
            require(sum(n=='No Safety Attire' for i,n in taxonomy['train'])==1 and not any(n.lower()=='abaya' for i,n in taxonomy['train']),'taxonomy legacy conflict')
            timephoto={s:[i['id'] for i in docs[s]['images'] if i['file_name'].startswith('TimePhoto_-_-_jpg.rf.')] for s in SPLITS}
            require(not timephoto['train'] and not timephoto['valid'] and set(timephoto['test'])=={14,30,226},'TimePhoto containment failed')
            (out/'membership_manifest.json').write_bytes(canonical(manifest44))
            (out/'source_reconciliation.json').write_bytes(canonical(after))
            (out/'exclusion_ledger.json').write_bytes(canonical(ledger))
            report=dict(status='TECHNICAL_V44_BUILT_NOT_SCIENTIFIC_GATE_DECISION',zip_sha256=file_hash(final),manifest_sha256=digest(canonical(manifest44)),parent_v43_sha256=file_hash(f),source_before=parent_source,source_after=after['summary'],integrity=post['splits'],cross=cross['summary'],video_counts=cross['lineage']['video_counts'],near_boxes=scan(docs),class_support=sup,parent_class_support=parent_support,taxonomy=taxonomy,timephoto=timephoto,test_unchanged=True,exclusions=len(ledger),excluded_annotations=sum(r['annotation_count'] for r in ledger),limitations=['Targeted risks conservatively contained, not independently authenticated source groups.','Legacy No Safety Attire label identity verified; semantics not inferred.','No new human adjudication, model training, inference, or original mutation.'])
            # Preserve the exact validated archive in the caller's temporary output directory for downstream read-only E2 checks.
            # Existing E1 workflows still upload JSON metadata only; this does not publish raw dataset bytes.
            shutil.copyfile(final,out/'v44.zip')
    except Exception as e:
        report['failure_type']=type(e).__name__
        raise SystemExit('V4.4 audit incomplete: '+type(e).__name__) from None
    finally:
        (out/'report.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
