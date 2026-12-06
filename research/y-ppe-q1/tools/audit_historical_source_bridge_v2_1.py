#!/usr/bin/env python3
"""Read-only bridge to later unaugmented reference exports; no lineage inference."""
import argparse
import json
import os
import tempfile
import zipfile
from collections import Counter
from pathlib import Path

from audit_historical_coco import TARGETS, EXPECTED, audit, compare, fetch, require
from audit_historical_coco_v2 import V1_SHA, SPLITS, group_by, read_rows, stem

REFS = {
    'yolo_ref_v2':'master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh/2',
    'rf_ref_v3':'softyyemen/altayyar-0oflt-lafos-qqauz/3',
}
REF_EXPECTED={'train':1625,'valid':468,'test':234}


def nested_paths(value, prefix='extra', depth=0):
    if depth>8:
        return set()
    out=set()
    if isinstance(value,dict):
        for k,v in value.items():
            # Report only ordinary schema keys, not arbitrary text or IDs.
            key=str(k)
            if not key.isascii() or not key.replace('_','').replace('-','').isalnum() or len(key)>48:
                key='<redacted_key>'
            p=prefix+'.'+key
            out.add(p)
            out.update(nested_paths(v,p,depth+1))
    elif isinstance(value,list):
        for v in value:
            out.update(nested_paths(v,prefix+'[]',depth+1))
    return out


def schema_audit(path):
    result={}
    with zipfile.ZipFile(path) as z:
        for s in SPLITS:
            d=json.loads(z.read(s+'/_annotations.coco.json'))
            paths=Counter()
            extra_types=Counter()
            date=Counter()
            for i in d['images']:
                extra=i.get('extra')
                extra_types[type(extra).__name__]+=1
                paths.update(nested_paths(extra))
                if i.get('date_captured') not in (None,''):
                    date[str(i['date_captured'])]+=1
            result[s]=dict(extra_types=dict(extra_types),extra_schema_path_counts=dict(sorted(paths.items())),
                nonempty_date_captured=sum(date.values()),distinct_nonempty_date_values=len(date),
                lineage_like_schema_paths=sorted(k for k in paths if any(w in k.lower()
                    for w in ('parent','source','mosaic','augment','original','session','scene','site','video'))))
    return result


def bridge(hist,ref):
    out={}
    for s in SPLITS:
        h,r=hist[s],ref[s]
        fields={}
        for field in ('byte_sha256','rgb_sha256','name_token'):
            a,b=group_by(h,field),group_by(r,field)
            common=set(a)&set(b)
            fields[field]=dict(common_distinct=len(common),
                common_multiplicity=sum(min(len(a[k]),len(b[k])) for k in common),
                hist_rows_with_any_reference_match=sum(len(a[k]) for k in common),
                ref_rows_with_any_historical_match=sum(len(b[k]) for k in common),
                hist_rows_with_unique_reference_candidate=sum(len(a[k]) for k in common if len(b[k])==1),
                hist_rows_with_multiple_reference_candidates=sum(len(a[k]) for k in common if len(b[k])>1))
        out[s]=fields
    return out


def self_test():
    def row(token,sha):
        return dict(name_token=token,byte_sha256=sha,rgb_sha256=sha)
    h={s:[row('x','a'),row('x','b')] for s in SPLITS}
    r={s:[row('x','a')] for s in SPLITS}
    b=bridge(h,r)['train']
    assert b['rgb_sha256']['common_multiplicity']==1
    assert b['name_token']['hist_rows_with_any_reference_match']==2
    assert nested_paths({'parents':[{'source_id':'not output'}]})=={'extra.parents','extra.parents[].source_id'}
    print('Source bridge synthetic test passed.')


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--self-test',action='store_true')
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.self_test:
        self_test();return
    require(a.out is not None,'out required')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    report=dict(schema='y-ppe/e1-source-bridge-v2.1',status='INCOMPLETE',archives={},
        limitations=['Later unaugmented exports are reference datasets, not proof of historical pre-augmentation membership.',
        'Filename tokens, schema key presence and byte/RGB matching do not authenticate mosaic parents.',
        'Date-captured values are not independently authenticated acquisition times; no raw values published.',
        'No source-group independence, training or inference claim.'])
    try:
        key=os.environ.get('ROBOFLOW_API_KEY')
        require(bool(key),'missing secret')
        rows,idx={},{}
        with tempfile.TemporaryDirectory() as t:
            for label,target in {**TARGETS,**REFS}.items():
                path=Path(t)/(label+'.zip')
                identity=fetch(target,path,key)
                expected=EXPECTED if label in TARGETS else REF_EXPECTED
                summary,idx[label]=audit(path,expected)
                require(all(x['expected_count_match'] for x in summary['splits'].values()),'unexpected split count')
                if label in TARGETS:
                    require(summary['archive_sha256']==V1_SHA[label],'historical archive drift')
                rows[label],_,_=read_rows(path)
                report['archives'][label]=dict(identity=identity,sha256=summary['archive_sha256'],
                    bytes=summary['archive_bytes'],splits={s:{'images':x['images'],'annotations':x['annotations']} for s,x in summary['splits'].items()},
                    metadata_schema=schema_audit(path))
                path.unlink()
            report['later_reference_parity']=compare(idx['yolo_ref_v2'],idx['rf_ref_v3'])
            report['bridges']={
                'yolo_v1_to_yolo_ref_v2':bridge(rows['yolo_v1'],rows['yolo_ref_v2']),
                'rf_v2_to_rf_ref_v3':bridge(rows['rf_v2'],rows['rf_ref_v3'])}
            report['status']='AUDIT_EXECUTED_NOT_E1_PASS'
    except Exception as e:
        report['failure_type']=type(e).__name__
        raise SystemExit('Source bridge incomplete: '+type(e).__name__) from None
    finally:
        a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
