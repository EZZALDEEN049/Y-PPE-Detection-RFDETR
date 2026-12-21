from pathlib import Path as P
import re,hashlib,fitz,json,zipfile,csv,statistics,subprocess,unicodedata,collections
from docx import Document
from lxml import etree as E
def norm(s):
 return re.sub(r'\s+','',unicodedata.normalize('NFKC',s)).replace('−','-').replace('‐','-').replace('‑','-').replace('–','-').replace('’',"'")
def dig(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
def blob(p):
 b=P(p).read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(t):return [[x.text for x in row.cells] for row in t.rows[1:]]
m,a,b=[Document(x+'.docx') for x in ['Manuscript','Supplementary_S1','Supplementary_S2']]
assert [len(d.tables) for d in [m,a,b]]==[6,3,9]
d=json.loads(P('res.json').read_text());assert blob('res.json')=='c3190fa6d4f729115fc043b108e6ada8e22a16b8'
assert len(d['regionRows'])==960 and len(d['targets'])==48
for r in d['regionRows']:assert abs(r['coarse']-r['fine']-r['residual'])<1e-12
for j,x in enumerate(['gray','blur']):
 t=d[x];c=[q[j+1] for q in rows(b.tables[7])]
 rr=[r for r in d['regionRows'] if r['fill']==x];assert len(rr)==t['regions']
 def ratio(y):return str(y['opposite'])+'/'+str(y['comparable'])
 expected=[str(t['targets']),str(t['regions']),f"{t['target_mean_absolute_residual']:.8f}",str(t['abs_residual_ge_0_05']),ratio(t['sign_disagreement_exact_nonzero']),ratio(t['sign_disagreement_both_gt_0_01']),str(t['all_five_matched_regions']),f"{t['all_five_matched_region_mae']:.8f}",f"{t['rank_vs_mae_spearman']:.6f}"]
 assert [norm(x) for x in c]==[norm(x) for x in expected],(c,expected)
 assert abs(statistics.mean(abs(r['residual']) for r in rr)-t['target_mean_absolute_residual'])<1e-12
 assert sum(abs(r['residual'])>=0.05 for r in rr)==t['abs_residual_ge_0_05']
 assert sum(r['all_matched'] for r in rr)==t['all_five_matched_regions']
 for cut,ky in [(0,'sign_disagreement_exact_nonzero'),(.01,'sign_disagreement_both_gt_0_01')]:
  cc=[r for r in rr if min(abs(r['coarse']),abs(r['fine']))>cut]
  assert len(cc)==t[ky]['comparable'] and sum(r['coarse']*r['fine']<0 for r in cc)==t[ky]['opposite']
p=d['paired'];two=rows(b.tables[8]);lo,hi=p['cluster_bootstrap_95_descriptive']
assert two[0][1:]==[f"{d['paired_'+x]['target_mean_absolute_residual']:.8f}" for x in ['gray','blur']]
assert [norm(q[2]) for q in two[1:]]==[str(p['blur_mae_lower'])+'/'+str(d['paired_gray']['targets']),f"{p['mean_target_delta_mae']:.8f}",f"{p['mean_image_delta_mae']:.8f}",f"[{lo:.8f},{hi:.8f}]"]
tt=rows(b.tables[1]);assert len(tt)==48
for k,r in enumerate(tt):
 y=d['targets'][k];assert (r[0],r[1])==(y['target'],y['category'])
 if r[3]!='NA':assert abs(float(r[3])-y['gray']['rho'])<=.00005
assert [r[0] for r in tt if r[3]=='NA']==['T05','T30','T47']
assert len(rows(b.tables[4]))==22 and sum(r[-1]=='Executed' for r in tt)==11
t1=rows(a.tables[2]);t2=rows(b.tables[5]);assert len(t1)==len(t2)==17
for x,y in zip(t1,t2):
 assert x[:5]==[y[k] for k in [0,1,3,4,5]],(x,y)
 gt,pr,tp,fp,fn=map(int,y[1:6]);assert gt==tp+fn and pr==tp+fp
 for v,u in zip(y[6:],[tp/pr,tp/gt,2*tp/(gt+pr)]):assert abs(float(v)-u)<.000051,(u,v)
assert [sum(int(q[i]) for q in t2) for i in range(1,6)]==[3471,4103,3297,806,174]
for r in rows(m.tables[1]):
 tp,fp,fn=map(int,r[2].replace(',','').split('/'))
 for val,num in zip(r[3].split('/'),[tp/(tp+fp),tp/(tp+fn),2*tp/(2*tp+fp+fn)]):assert abs(float(val)-num)<.000051,(val,num)
refs=P('main.md').read_text().split('## References')[1].strip().split('\n\n')
assert len(refs)==24
nums=[]
for hit in re.findall(r'\[([1-9][0-9,–]*)\]',P('main.md').read_text().split('## References')[0]):
 for token in hit.split(','):
  rng=list(map(int,token.split('–')))
  for num in range(rng[0],rng[-1]+1):
   if num not in nums:nums.append(num)
assert nums==list(range(1,25)),nums
urls=[x.split(' ')[-1][:-1] for x in refs];assert len(set(urls))==24 and sum('doi.org/' in x for x in urls)==20
qa={}
for name,doc,nfig,nt,ne in [('Manuscript',m,4,20,7),('Supplementary_S1',a,10,8,0),('Supplementary_S2',b,0,7,1)]:
 pdf=fitz.open(name+'.pdf');assert len(pdf)==nt
 assert sum(len(p.get_image_info()) for p in pdf)==len(doc.inline_shapes)==nfig
 texts=[p.get_text() for p in pdf];alltxt=norm(' '.join(' '.join(s.splitlines()[4:]) for s in texts));assert '\ufffd' not in alltxt
 para=doc._element.xpath('./w:body/w:p')
 missing=[]
 for pp in para:
  if pp.xpath('.//m:oMath'):continue
  u=norm(''.join(el.text or '' for el in pp.xpath('.//w:t')))
  if u and u not in alltxt:missing.append(u[:38])
 print(name,'paragraph discrepancies',len(missing),missing[:5])
 tabmiss=[c.text for t in doc.tables for r in t.rows for c in r.cells if norm(c.text) not in alltxt]
 print('cells',len(tabmiss),tabmiss[:4])
 assert not tabmiss
 for p in pdf:
  for x0,y0,x1,y1,*_ in p.get_text('words'):assert x0>=0 and y0>=0 and x1<p.rect.width+.05 and y1<p.rect.height+.05
  assert all(pdf.extract_font(f[0])[3] for f in p.get_fonts())
 assert len([p for p in para if p.xpath('.//m:oMath') and p.xpath('.//w:tab')])==ne
 if doc==m:
  assert set(urls)=={u['uri'] for p in pdf for u in p.get_links() if 'uri' in u}
  assert all(norm(ref) in alltxt for ref in refs)
  assert [next(k+1 for k,q in enumerate(texts) if re.search(r'^Table '+str(j)+r'\.',q,re.M)) for j in range(1,7)]==[3,8,8,9,10,12]
  assert [k+1 for k,p in enumerate(pdf) if p.get_image_info()]==[10,11,13,15]
 if doc==b:assert 'S2.13.' in texts[-1] and 'Table S2.9.' in texts[-1]
 qa[name]={'pages':len(pdf),'editable_tables':len(doc.tables),'display_equations':ne,'pictures':nfig,'body_paragraphs_unmatched':len(missing),'table_cells_unmatched':len(tabmiss),'all_fonts_embedded':True,'out_of_bounds_words':0,'links':len({l.get('uri') for p in pdf for l in p.get_links()})}
for fn,item in json.load(open('old.json'))['figures'].items():
 assert dig(fn+'.pdf')==item['sha256']
 v=fitz.open(fn+'.pdf');assert all(v.extract_font(f[0])[3] for f in v[0].get_fonts())
qa.update({'reference_order':nums,'unique_reference_links':24,'doi_links_including_v1':20,'abstract_whitespace_words':len(P('main.md').read_text().split('## Abstract')[1].split('**Keywords')[0].split()),'original_artwork_SHA256_matches':14,'S2.13':{'rows_compared':[9,5],'archived_region_identities_checked':960,'target_rows':48,'new_inferences':0,'bootstrap_rerun':False},'counts_checked_across_supplements':17,'new_model_calls':0})
P('QA.json').write_text(json.dumps(qa,indent=2))
