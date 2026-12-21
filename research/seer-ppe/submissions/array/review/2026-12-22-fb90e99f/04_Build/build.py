from docx import Document
from docx.shared import Pt, Inches, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as A, WD_TAB_ALIGNMENT as T
from docx.oxml import OxmlElement as O
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from pathlib import Path
from copy import deepcopy
import re,io,subprocess,fitz,os,json,sys
P=Path
def node(tag,**attrs):
 x=O(tag)
 for k,v in attrs.items():x.set(qn('w:'+k),str(v))
 return x
blue='193E55';teal='185E66';grey='495E69'
width=170
def font(r,sz,color='151D22',b=False,it=False,face='Liberation Serif'):
 r.font.name=face;r.font.size=Pt(sz);r.font.color.rgb=RGBColor.from_string(color);r.bold=b;r.italic=it;return r
def fmt(p,pre=0,post=5,lead=1.1,next=False,whole=False):
 f=p.paragraph_format;f.space_before=Pt(pre);f.space_after=Pt(post);f.line_spacing=lead;f.keep_with_next=next;f.keep_together=whole;f.widow_control=True;return p
def url(p,s,sz):
 href=s.rstrip('.,');x=O('w:hyperlink');x.set(qn('r:id'),p.part.relate_to(href,RT.HYPERLINK,is_external=True))
 r=font(p.add_run(href),sz,teal);x.append(r._r);p._p.append(x)
 if s.endswith('.'):font(p.add_run('.'),sz)
def rich(p,s,sz=11.5,color='151D22',bold=False):
 for a in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*|\$[^$]+\$|`[^`]+`|https?://[^\s]+)',s):
  if not a:continue
  if a.startswith('$'):p._p.append(deepcopy(eq[a[1:-1]]))
  elif a.startswith('http'):url(p,a,sz-0.5)
  else:
   b=a.startswith('**');it=a.startswith('*') and not b
   font(p.add_run(a.strip('*').strip('`')),sz if not a.startswith('`') else sz-1,color,bold or b,it)
 return p
def field(p,n):
 x=O('w:fldSimple');x.set(qn('w:instr'),n);p._p.append(x)
def start(k):
 d=Document();sec=d.sections[0];sec.page_width=Mm(210);sec.page_height=Mm(297);sec.left_margin=sec.right_margin=Mm(20);sec.top_margin=Mm(20);sec.bottom_margin=Mm(20);sec.header_distance=sec.footer_distance=Mm(10)
 d.styles['Normal'].font.name='Liberation Serif';d.styles['Normal'].font.size=Pt(11.5)
 d.core_properties.author='Ezzaldeen Al-Tayar';d.core_properties.title=src[k].splitlines()[0][2:];d.core_properties.comments=''
 for typ,label,end in [(sec.header,'PPE DETECTION     /     CROSS-RESOLUTION CONSISTENCY',{'main':'MANUSCRIPT','s1':'SUPPLEMENT  S1','s2':'SUPPLEMENT  S2'}[k]),(sec.footer,'Array    /    E. Al-Tayar','')]:
  p=fmt(typ.paragraphs[0],0,0,1);p.style='Normal';p.paragraph_format.tab_stops.add_tab_stop(Mm(width),T.RIGHT)
  font(p.add_run(label+'\t'+end),8,grey,False,False,'Liberation Sans')
  if not end:field(p,'PAGE');font(p.add_run('  /  '),9,grey);field(p,'NUMPAGES')
 return d
def hd(t,lv,br=False):
 p=fmt(doc.add_paragraph(style=['Title','Heading 1','Heading 2'][lv]),[0,9,7][lv],[8,5,4][lv],1.04,True,True)
 if br:p.paragraph_format.page_break_before=True
 font(p.add_run(t),[18,14,12.3][lv],blue if lv<2 else teal,True);return p
def cap(label,txt):
 p=fmt(doc.add_paragraph(),6,5,1.04,True,True);font(p.add_run(label+'. '),10.3,teal,True);rich(p,txt,10.3);return p
def table(rows,weights,sz=9.5,keep=True,pad=43):
 n=len(rows[0]);assert all(len(r)==n for r in rows) and len(weights)==n,(n,weights,rows[:1])
 t=doc.add_table(rows=len(rows),cols=n);t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
 mar=O('w:tblCellMar')
 for side,v in [('top',pad),('bottom',pad),('left',70),('right',70)]:mar.append(node('w:'+side,w=v,type='dxa'))
 t._tbl.tblPr.append(mar)
 cols=[Mm(width*a/sum(weights)) for a in weights]
 for c,v in zip(t.columns,cols):c.width=v
 for y,(row,data) in enumerate(zip(t.rows,rows)):
  tr=row._tr.get_or_add_trPr();tr.append(O('w:cantSplit'))
  if not y:tr.append(O('w:tblHeader'))
  for j,(cell,s) in enumerate(zip(row.cells,data)):
   cell.width=cols[j];cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   cell._tc.get_or_add_tcPr().append(node('w:shd',fill=('DBE9ED' if not y else 'F0F5F6' if y%2 else 'FFFFFF')))
   p=fmt(cell.paragraphs[0],0,0,1.01,(keep and y<len(rows)-1) or not y,True)
   if (n>=5 and j>0 and (len(s)<13 or not y) and not (j==1 and 'class' in rows[0][1])) or (n==3 and j>0 and len(s)<11):p.alignment=A.CENTER
   rich(p,s,sz,blue if not y else '151D22',not y)
 return t
def picture(n,caption):
 fn='Figure_'+n
 if not P(fn+'.png').exists():
  pdf=fitz.open(fn+'.pdf');pdf[0].get_pixmap(dpi=500,alpha=False).save(fn+'.png')
 p=fmt(doc.add_paragraph(),6,3,1,True,True);p.alignment=A.CENTER
 shape=p.add_run().add_picture(fn+'.png',width=Mm(170 if n in ('S1','S10') else 142 if n.startswith('S') else 170));shape._inline.docPr.set('descr',caption.replace('**',''))
 p=fmt(doc.add_paragraph(),0,7,1.04,False,True)
 title,desc=caption.replace('**','').split('. ',1);font(p.add_run(title+'. '),10,teal,True);rich(p,desc,10.1)
 if n!='4':font(p.add_run(' Plotting code was prepared with OpenAI ChatGPT assistance.'),9.4,grey,it=True)
def index():
 hd('Guide to the supplementary material',1)
 rich(fmt(doc.add_paragraph()),'The historical analysis and the later extension use different target sets. The tables and figures below identify which observations support each result.',11)
 rows=[['Location','Contents','Items','Pages']]
 for key,subject,ids in [('Main','Study scope, detection, curves and map agreement','Tables 1–6'),('Main','Agreement, fill controls and conceptual workflow','Figures 1–4'),('S1.1–S1.3','Historical targets and validation counts','Tables S1.1–S1.2'),('S1.4','Paired maps for H01–H10','Figures S1–S10'),('S1.5','Provenance and missing outcomes','Data notes'),('S2.1–S2.5','Extension, missing maps and class summaries','Tables S2.1–S2.4'),('S2.6–S2.7','Fill comparison and randomized orders','Table S2.5'),('S2.8–S2.11','Influence, detection and image groups','Tables S2.6–S2.7'),('S2.12','Deletion-curve floor','Audit'),('S2.13','Exploratory non-additivity of raw scores','Tables S2.8–S2.9')]:
  rows.append([key,subject,ids,pages[len(rows)-1]])
 table(rows,[16,42,24,18],9.5)
 rich(fmt(doc.add_paragraph(),5,4),'Page numbers are local to each file. Table S1.1 links every historical target to its paired map. The separate 48-target extension retains T05, T30 and T47 as undefined.',10,grey)
src={n:P(n+'.md').read_text() for n in ['main','s1','s2']}
math=[]
for v in src.values():
 for tok in re.findall(r'\$\$(.*?)\$\$|\$([^$]+?)\$',v,re.S):
  s=(tok[0] or tok[1]).strip().replace('\n',' ');s=s.replace(r'\mathcal C',r'\mathcal{C}');s=re.sub(r'\\qquad \([S.0-9]+\)$','',s)
  if s not in math:math.append(s)
tmp=Document(io.BytesIO(subprocess.check_output(['pandoc','-f','markdown','-t','docx'],input='\n\n'.join('$'+s+'$' for s in math).encode())))
eq=dict(zip(math,tmp._element.xpath('.//m:oMath')));assert len(eq)==len(math)
for kk in list(eq):eq[kk.replace(r'\mathcal{C}',r'\mathcal C')]=eq[kk]
pages=json.load(open('pages.json')) if P('pages.json').exists() else ['1–99']*10
tc={'s1':['Historical target identifiers, source groups and agreement statistics.','Reference boxes and detection counts by class. GT, ground truth. TP, true positives. FP, false positives. FN, false negatives.'],'s2':['Cross-resolution outcomes for the prespecified extension.','Target-level agreement, ambiguous cells and progressive-curve status. NA indicates undefined agreement.','Targets with ambiguity in at least one region.','Category-level agreement and ambiguous target-cell counts.','AUCs for the sensitivity ranking and seeded random permutations.','Detection metrics for all 17 classes in the M0 validation cohort.','Image groups and estimable targets by category.','Raw-score residuals for the available targets under each fill operator.','Matched comparison of 14 targets from eight images.']}
ws={'main':[[17,40,43],[14,31,24,31],[17,29,29,25],[65,35],[37,23,40],[40,25,35]],'s1':[[14,35,16,16,19],[36,12,13,13,13,13]],'s2':[[45,19,36],[8,18,14,9,10,11,8,8,14],[12,25,22,23,18],[22,13,16,13,18,18],[10,14,15,12,17,16,16],[20,7,12,7,7,7,14,13,13],[34,22,22,22],[54,23,23],[48,19,33]]}
for k,v in src.items():
 if len(sys.argv)>1 and k not in sys.argv:continue
 doc=start(k);tcount=0;blocks=v.strip().split('\n\n');skip=set()
 for ix,b in enumerate(blocks):
  if ix in skip:continue
  b=b.strip()
  if b.startswith('#'):
   marker,label=b.split(' ',1)
   if label.startswith('Supplementary Figure'):continue
   if len(marker)==1 and k!='main':
    hd('Supplementary File '+k.upper(),0);rich(fmt(doc.add_paragraph(),0,8,1.05,True),label.split(' — ')[1],13,teal,True);continue
   hd(label,len(marker)-1,label in ['References'] or label.startswith(('S2.13.',)));continue
  if b.startswith('|'):
   rows=[[x.strip() for x in l[1:-1].split('|')] for l in b.splitlines()];del rows[1];tcount+=1
   if k=='main':
    tt,desc=blocks[ix+1].strip('*').split('. ',1);skip.add(ix+1)
   else:tt='Table '+k.upper()+'.'+str(tcount);desc=tc[k][tcount-1]
   if k=='s2' and tcount==2:
    rows[0]=['ID','PPE category','Map status','ρ','τ-b','Top four','Fine¹','Coarse¹','Curves']
    desc+=' ¹ Counts of ambiguous cells. Top four denotes the fraction of shared regions.'
   if k=='s2' and tcount in [2,3]:
    rows=[[{'AMBIGUOUS_REGION':'Ambiguous','AVAILABLE':'Available','NOT_SELECTED':'Not selected','EXECUTED':'Executed','NOT_RUN':'Not run'}.get(x,x) for x in row] for row in rows]
   if k=='s2' and tcount==5:rows[0]=['Target','Direction','8×8 ranked AUC','Random orders','Mean random AUC','Ranked − random','4×4 ranked AUC']
   if k=='s2' and tcount==6:rows[0][2]='Predicted'
   cap(tt,desc)
   table(rows,ws[k][tcount-1],8.8 if len(rows[0])>=7 else 9.6 if k!='main' or tcount==1 else 10,not (k=='s2' and tcount==2),36 if len(rows)>15 else 48)
   continue
  if b.startswith('!'):
   n=re.search('Figure_(S?[0-9]+)',b)[1];c=b.split('](')[0][2:]
   if not c:c=blocks[ix+1].strip('*');skip.add(ix+1)
   picture(n,c);continue
  if b.startswith('$$'):
   s=b.strip('$\n').replace('\n',' ');s,no=s.rsplit(r'\qquad ',1)
   p=fmt(doc.add_paragraph(),5,7,1,False,True);p.paragraph_format.tab_stops.add_tab_stop(Mm(width/2),T.CENTER);p.paragraph_format.tab_stops.add_tab_stop(Mm(width),T.RIGHT)
   p.add_run('\t');p._p.append(deepcopy(eq[s]));font(p.add_run('\t'+no),11,blue);continue
  if b.startswith('['):
   p=fmt(doc.add_paragraph(),0,6,1.05,False,True);p.paragraph_format.left_indent=Mm(9);p.paragraph_format.first_line_indent=Mm(-9)
   num,rest=b.split(' ',1);font(p.add_run(num+'\t'),10.5,blue,True);rich(p,rest,10.5);continue
  for l in b.splitlines():
   sz=11.5
   if ix<4:sz=12 if 'Ezzaldeen' in l else 10.5
   if l.startswith(('Source:','**Source integrity')):sz=10
   p=fmt(doc.add_paragraph(),3,5,1.10,False,False)
   if re.match(r'^\d\. ',l):p.paragraph_format.left_indent=Mm(6);p.paragraph_format.first_line_indent=Mm(-6)
   rich(p,l,sz)
  if k=='s1' and ix==1:index()
 doc.save({'main':'Manuscript','s1':'Supplementary_S1','s2':'Supplementary_S2'}[k]+'.docx')
