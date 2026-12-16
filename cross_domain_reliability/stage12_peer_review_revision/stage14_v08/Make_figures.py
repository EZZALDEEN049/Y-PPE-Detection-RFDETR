"""Regenerate Figures 1–6 from validation summaries or the enclosed aggregate file.
Usage: python Make_figures.py Figure_data.json OUTPUT_DIRECTORY
No individual images, inference or re-training are required.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np, json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.2,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#7a8b91','text.color':'#172f43','axes.labelcolor':'#172f43','xtick.color':'#172f43','ytick.color':'#172f43'})
teal='#147268';navy='#24577c';rust='#b65a20';palette=[navy,rust,teal];gray='#415669'
def save(i):
 for ext in ('pdf','png'):
  fig.savefig(out/f'Figure_{i}.{ext}',dpi=600,facecolor='white',bbox_inches='tight',pad_inches=.08)
 plt.close(fig)
def plain(h):
 f,a=plt.subplots(figsize=(7.6,h));a.set_xlim(0,1);a.set_ylim(0,1);a.axis('off');return f,a
fig,ax=plain(3.34)
for j,(key,cap) in enumerate([
 ('Source audits','Y-PPE   2,327 → 2,288 images     |     Construction-PPE   1,416 → 1,352'),
 ('Harmonization','Nine shared classes. Annotation-only filtering retained 1,778 and 1,316 images.'),
 ('Model fitting','YOLO11m   •   Two training domains × three seeds   •   100 epochs per run'),
 ('Held-out evaluation','Each fixed final checkpoint tested on both domains. Twelve evaluations in total.'),
 ('Diagnostics','Checkpoint, image sampling, class, resolution and source-similarity analyses')]):
 y=.89-j*.196
 ax.add_patch(FancyBboxPatch((.005,y-.067),.99,.14,boxstyle='round,pad=0.004,rounding_size=.012',facecolor='#edf3f6' if j!=3 else '#ddf0ed',edgecolor='#a4bec5',linewidth=.7))
 ax.text(.022,y+.002,key,fontsize=8.2,weight='bold',va='center',color=navy);ax.text(.293,y+.002,cap,fontsize=7.55,va='center')
 if j<4:ax.annotate('',(.5,y-.122),(.5,y-.069),arrowprops={'arrowstyle':'->','color':navy,'lw':.9,'shrinkA':0,'shrinkB':0})
save(1)
fig,ax=plain(3.5)
xs=[.022,.32,.678]
for i,row in enumerate([['Canonical label','Y-PPE','Construction-PPE']]+d["ontology"]):
 y=.94-i*.078
 if i%2==0:ax.add_patch(plt.Rectangle((0,y-.036),1,.077,fc='#dce9ee' if i==0 else '#f0f5f7',ec='none'))
 for j,w in enumerate(row):ax.text(xs[j],y,w,fontsize=8.9,va='center',weight='bold' if i==0 else 'normal',color=navy if i==0 else '#172f43')
ax.text(.01,.14,'Excluded from Y-PPE: No Face Mask, Pants, No Safety Vest, No Safety Attire, Animal,',fontsize=8.5)
ax.text(.01,.075,'Child, Face Masks and Soft Hat. Excluded from Construction-PPE: no_goggle and none.',fontsize=8.5)
save(2)
def grid(h=3.05):
 f,a=plt.subplots(figsize=(7.5,h));a.grid(axis='y',color='#dee7e9',lw=.7);a.tick_params(axis='both',length=0,pad=6);a.set_axisbelow(True);return f,a
def legend(k):ax.legend(loc='lower center',bbox_to_anchor=(.5,1.015),ncol=k,frameon=False,fontsize=9)
fig,ax=grid()
for j,name in enumerate(['In-domain','Cross-domain']):
 t=np.array(d["map"])[j::2];x=np.arange(2)+.31*(j-.5)
 ax.bar(x,t[:,0],.295,label=name,color=palette[j],yerr=t[:,1],capsize=3,error_kw={'elinewidth':1})
 for a,(v,sd) in zip(x,t):ax.text(a,v+sd+.01,f'{v:.3f}',ha='center',fontsize=9)
ax.set(xticks=[0,1],xticklabels=['Y-PPE training','Construction-PPE training'],ylim=(0,.35),ylabel='mAP50:95')
legend(2);save(3)
fig,ax=grid(2.55)
for j,name in enumerate(['Y-PPE training','Construction-PPE training']):
 x=np.arange(3)+.12*(j-.5);y=d['gaps'][j]
 ax.scatter(x,y,label=name,color=palette[j],marker=['o','D'][j],s=47,zorder=4)
 for u,v in zip(x,y):ax.text(u+(-.06 if j==0 else .06),v+.00115,f'{v:.4f}',ha='right' if j==0 else 'left',fontsize=8.7)
ax.set(xlim=(-.57,2.57),xticks=[0,1,2],xticklabels=['Seed 17','Seed 42','Seed 2026'],ylim=(.154,.183),ylabel='In-domain minus cross-domain\nmAP50:95')
legend(2);save(4)
fig,ax=grid(3.15)
for j,cat in enumerate(d["labels"]):
 x=np.arange(4)+.259*(j-1);y=np.array(d["recall"])[:,j]
 ax.bar(x,y,.24,label=cat,color=palette[j])
 for a,v in zip(x,y):ax.text(a,v+.009,f'{v:.3f}',fontsize=8.2,ha='center')
ax.set(ylim=(0,.425),xticks=range(4),xticklabels=['Y → Y','Y → C','C → C','C → Y'],ylabel='Recall at confidence 0.25',xlabel='Training → test domain')
legend(3);save(5)
fig,ax=grid(2.98)
for j,name in enumerate(['Y → C','C → Y']):
 x=np.arange(3)+.325*(j-.5);z=d['miss'][j];y=[v/n for v,n in z]
 ax.bar(x,y,.31,label=name,color=palette[j])
 for a,v,(m,n) in zip(x,y,z):ax.text(a,v+.028,f'{m}/{n}',fontsize=9,ha='center')
ax.set(ylim=(0,1.12),yticks=np.arange(0,1.1,.2),xticks=range(3),xticklabels=d['labels'],ylabel='Fraction missed by all three models')
legend(2);save(6)
