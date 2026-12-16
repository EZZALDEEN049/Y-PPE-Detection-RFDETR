"""Post hoc class-specific image matching. NumPy 2.3.5.
Usage: python size_matching.py PRIVATE_ARCHIVE_DIR FROZEN_H9_V2_ROOT OUTPUT
The trusted original NumPy archives contain object arrays. Check hashes BEFORE loading.
Only aggregate results and class supports are exported.
"""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, sys
import numpy as np
N=500
seeds=[17,42,2026]
classes='person helmet gloves vest boots goggles no_helmet no_gloves no_boots'.split()
sets={'Y':'Y-PPE-h9-v2','C':'Construction-PPE-h9-v2'}
checks={
  "C_YOLO_s17__TEST_C.npz": "e05878784cab04ed865be2849808aa9f2bb1c26e486885f658514147af833bdf",
  "C_YOLO_s17__TEST_Y.npz": "7cb3fbe611b0ab9940a5748404d709b4a09dfe098e53159de42ea17d92c4f5d3",
  "C_YOLO_s2026__TEST_C.npz": "2fc9b0eb9b1d80b2f9f8c49d960b45f472cfba588bbbf6279cf4974b527c6b42",
  "C_YOLO_s2026__TEST_Y.npz": "807f821290f8a5b51c65c671c59e3a29c856c7eaf7717c026350fca0acaf9a32",
  "C_YOLO_s42__TEST_C.npz": "881ee767d5400f461e6b78904d126351e02c9b34298f74c90e6a3613dad54e5c",
  "C_YOLO_s42__TEST_Y.npz": "079011d061f2536b557ee5b3e728bbeee6c64732f3af99afa96b161ea960ce86",
  "Y_YOLO_s17__TEST_C.npz": "5d9c9d3a037551be1bc9ab818690e43ce97a738e76d258e3f5f1fefd23fc3691",
  "Y_YOLO_s17__TEST_Y.npz": "a9744244508f8ed9cf745dbc25b52544e7786188e70776062a35c510ae780c18",
  "Y_YOLO_s2026__TEST_C.npz": "dcf8bbf58fe6b9ea9ee94560a10ad00594e87a26ef99e2f07137f0f35ff16219",
  "Y_YOLO_s2026__TEST_Y.npz": "82c80bbfb974281983d6d12e85fd80bc7420af4fdf090612c177ce60862eefeb",
  "Y_YOLO_s42__TEST_C.npz": "b594c7417635b2d8d3913ccd8d1dfff2cde1ecc7e8c1508f3d569967a0490099",
  "Y_YOLO_s42__TEST_Y.npz": "aec2cb9b5d3073ccc1ad2f2376d5cdae7f1e55ee42100dbb3a01bd3dcdacaac9",
  "Y": "82c08766d5c5e50e93d41d21c4751fd686a3932ea6a8cb24ffd2838d9e30fba8",
  "C": "59469299ba67355dbcb0e725851f73d244a7ad6e93522d44601be3c8323d3c14"
}
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def save(f,data):
    with f.open('w',newline='',encoding='utf-8') as out:
        csv.writer(out,lineterminator='\n').writerows(data)
grid=np.linspace(0.,1.,101)
def metric(record,mask):
    owner,flags,num=record
    total=num[mask].sum()
    assert total>0
    active=flags[mask[owner]]
    if not len(active):return 0.
    hits=active.cumsum(0)
    rec=hits/total
    prec=hits/np.arange(1,len(hits)+1)[:,None]
    env=np.maximum.accumulate(prec[::-1],axis=0)[::-1]
    results=[]
    for x,y in zip(rec.T,env.T):
        interp=np.interp(grid,np.r_[0.,x,x[-1],1.],np.r_[1.,y,0.,0.])
        results.append(np.trapezoid(interp,grid))
    return np.mean(results)
def main(root,base,out):
    out.mkdir(exist_ok=True,parents=True)
    ref={r['eval_id']:float(r['validator_map50_95']) for r in csv.DictReader((root/'stage11e2_archive_validation.csv').open())}
    assert len(ref)==12
    names,areas,db={},{},{}
    full=np.empty((2,2,3,9))
    for d,domain in enumerate(sets):
        loc=base/sets[domain]
        manifest=loc/'manifest.jsonl'
        assert sha(manifest)==checks[domain]
        ann={}
        for line in manifest.read_text().splitlines():
            r=json.loads(line)
            if r['split']!='test':continue
            f=loc/'labels'/'test'/r['label']
            assert sha(f)==r['label_sha256']
            ann[r['image']]=[(int(k),float(w)*float(h)) for k,_,_,w,h in (v.split() for v in f.read_text().splitlines() if v.strip())]
        assert len(ann)==[186,138][d]
        for t,source in enumerate(sets):
            for j,seed in enumerate(seeds):
                eid=f'{source}_YOLO_s{seed}__TEST_{domain}'
                f=root/(eid+'.npz')
                if sha(f)!=checks[f.name]:raise ValueError('archive hash mismatch')
                with np.load(f,allow_pickle=True) as z:
                    nm=list(map(str,z['im_name']))
                    assert names.setdefault(d,nm)==nm and len(nm)==len(ann) and set(nm)==set(ann)
                    counts=np.array([[sum(k==c for k,_ in ann[n]) for c in range(9)] for n in nm])
                    areas[d]=np.array([[max([a for k,a in ann[n] if k==c],default=0) for c in range(9)] for n in nm])
                    for i,ts in enumerate(z['target_cls']):
                        assert Counter(map(int,np.ravel(ts)))==Counter(k for k,_ in ann[nm[i]])
                    owner=np.concatenate([np.full(np.size(x),i) for i,x in enumerate(z['conf'])])
                    order=np.argsort(-np.concatenate(z['conf']).astype(float).ravel())
                    cl=np.concatenate(z['pred_cls']).astype(int).ravel()[order]
                    flags=np.concatenate(z['tp']).astype(bool).reshape(-1,10)[order]
                    for c in range(9):
                        rec=owner[order][cl==c],flags[cl==c],counts[:,c]
                        db[d,t,j,c]=rec
                        full[d,t,j,c]=metric(rec,np.ones(len(nm),bool))
                    assert abs(full[d,t,j].mean()-ref[eid])<1.e-10,eid
    print('All 12 reference metrics reproduced',flush=True)
    rng=np.random.default_rng(20261217)
    scores=np.empty((9,N,2,2,2,3))
    support=[['Class','Y pos.','C pos.','Absent','Small','Medium','Large','Pos. used']]
    for c in range(9):
        bins=[np.digitize(areas[d][:,c],[1.e-15,.01,.10]) for d in range(2)]
        ct=np.array([np.bincount(g,minlength=4) for g in bins])
        take=ct.min(0)
        m=take[1:].sum()
        assert m>0
        support.append([classes[c],*ct[:,1:].sum(1),*take,m])
        print(support[-1],flush=True)
        for i in range(N):
            for d,g in enumerate(bins):
                ix=rng.permutation(len(g))
                groups=[ix[g[ix]==k][:take[k]] for k in range(4)]
                for arm,sel in enumerate([np.r_[groups[0],ix[g[ix]>0][:m]],np.concatenate(groups)]):
                    use=np.zeros(len(g),bool)
                    use[sel]=True
                    assert use.sum()==take.sum() and (g[use]>0).sum()==m
                    if arm:assert np.array_equal(np.bincount(g[use],minlength=4),take)
                    for t in range(2):
                        for j in range(3):
                            scores[c,i,arm,d,t,j]=metric(db[d,t,j,c],use)
    save(out/'Table_S14.csv',support)
    summary=[['Train','Seed','Full','Presence','Presence + size','Change','5th to 95th']]
    raw=[['Train','Draw','Presence','Presence_size','Difference']]
    for t,label in enumerate(sets):
        delta=scores[:,:,:,t,t,:]-scores[:,:,:,1-t,t,:]
        gap=delta.mean(0)
        baseline=(full[t,t]-full[1-t,t]).mean(-1)
        for j,s in enumerate(seeds+['Mean']):
            b=baseline[j] if j<3 else baseline.mean()
            a=gap[:,:,j] if j<3 else gap.mean(-1)
            changes=a[:,1]-a[:,0]
            lo,hi=np.quantile(changes,[.05,.95])
            summary.append([label,s,*[f'{x:.5f}' for x in [b,*a.mean(0),changes.mean()]],f'{lo:.5f} to {hi:.5f}'])
            if j==3:
                print(summary[-1],flush=True)
                for i,x in enumerate(a):raw.append([label,i+1,*x,changes[i]])
    save(out/'Table_S15.csv',summary)
    save(out/'Matched_draws.csv',raw)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
