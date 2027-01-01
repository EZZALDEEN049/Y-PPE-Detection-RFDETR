"""Usage: python verify_evidence_bundle.py ARCHIVE_DIRECTORY [REGISTER.md]"""
import hashlib,json,sys,zipfile
from pathlib import Path

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def audit(folder,register):
    artifacts={}
    for line in register.read_text().splitlines():
        if not line.startswith('| E'):
            continue
        name,aid,run,size,digest,crc=[x.strip() for x in line.strip('|').split('|')]
        path=folder/name
        require(path.stat().st_size==int(size.replace(',','')),name)
        require(hashlib.sha256(path.read_bytes()).hexdigest()==digest.strip(chr(96)),name)
        with zipfile.ZipFile(path) as z:
            require(z.testzip() is None and len(set(z.namelist()))==len(z.namelist()),name)
            artifacts[int(run),aid]={p:z.read(p) for p in z.namelist()}
    require(len(artifacts)==14,'archive count')
    def get(run):
        return [v for (r,_),v in artifacts.items() if r==run]
    def read(run,p):
        return json.loads(get(run)[0][p])
    a,b=get(47729039417)
    c,d=get(47718754124)
    require(a==b and c==d,'E1 replica')
    for run in [52644267325,52649767755,52649791765,52651540427,52652696857,52652740093,52654956644]:
        require(all(get(run)[0]['e1-v44/'+k]==v for k,v in a.items()),str(run))
    x,y=[read(r,'e2-native/native_adapter_report.json') for r in (52649767755,52649791765)]
    for k in ('torch_version','torchvision_version','torch_jit_script_available'):
        y['rfdetr'].pop(k)
    require(x==y,'loader discrepancies')
    require(get(52652696857)==get(52652740093),'metric discrepancies')
    m=read(52652740093,'e2-metrics/real_data_metric_contract.json')
    h=read(52651540427,'e2-head/native_head_report.json')
    o=read(52654956644,'e2-output/prediction_output_contract.json')
    for record in (x,m,h,o):
        require(record['status'].endswith('PASS_NOT_E2_PASS') and not record.get('blockers'),'contract')
        require(not any(record[k] for k in ('model_weights_loaded','training_invoked','inference_invoked','test_split_accessed')),'scope')
    require(h['ultralytics_yolo11m']['head_class_outputs']==17 and h['rfdetr_small']['class_embed_outputs_including_no_object']==18,'head')
    require(o['max_detection_cap_contract']['both_caps_equal_300'],'output')
    for split,n,count in [('train',1514,10958),('valid',445,3286)]:
        u,v=[x[k]['splits'][split] for k in ('ultralytics','rfdetr')]
        for loader in (u,v):
            require(loader['images_loaded']==loader['exact_class_box_roundtrip_checks']==n and loader['annotations_loaded']==count,'adapter')
        require(u['class_counts_zero_based']==v['class_counts_zero_based'],'classes')
        s=m['splits'][split]
        require(s['perfect_gt_derived_bbox_ap']['AP']==1 and s['perfect_fppi']==0,'perfect fixture')
        require(s['one_false_positive_observed_fppi']==1/n,'FPPI')
        require(s['one_miss_observed_fnr']==1/u['class_counts_zero_based'][str(s['one_missed_target_class_index'])],'FNR')
    print('PASS: 14 evidence ZIPs, E1 replicas, 7 metadata replays, native loader, head, metric and cap records. No gate release.')

if __name__=='__main__':
    audit(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'E1_EVIDENCE_ARCHIVE_REGISTER_2026-12-30.md')
