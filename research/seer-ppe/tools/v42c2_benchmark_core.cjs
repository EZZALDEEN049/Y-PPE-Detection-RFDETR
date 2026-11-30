// V42-C2 offline prototype: scalar score adapter, not original D-RISE. No network or model calls.
function benchmarkCore(){
const assert=(x,m)=>{if(!x)throw Error(m)};
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
function rng(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;}}
function grid(w,h,n){assert(Number.isInteger(w)&&Number.isInteger(h)&&Number.isInteger(n)&&n>0&&w>=n&&h>=n,"geometry");return Array.from({length:n*n},(_,i)=>{const r=Math.floor(i/n),c=i%n,x0=Math.floor(c*w/n),x1=Math.floor((c+1)*w/n),y0=Math.floor(r*h/n),y1=Math.floor((r+1)*h/n);return {i,x0,x1,y0,y1,area:(x1-x0)*(y1-y0)/(w*h)};});}
function iou(a,b){for(const x of [a,b])assert([x.x0,x.y0,x.x1,x.y1].every(Number.isFinite)&&x.x1>x.x0&&x.y1>x.y0,"invalid box");const z=Math.max(0,Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0))*Math.max(0,Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0));return z/((a.x1-a.x0)*(a.y1-a.y0)+(b.x1-b.x0)*(b.y1-b.y0)-z);}
function match(target,predictions,{minIoU=.5,minConfidence=.2,margin=.05}={}){
assert(Number.isFinite(minIoU)&&minIoU>=0&&minIoU<=1&&minConfidence>=0&&minConfidence<=1&&margin>=0,"invalid matching settings");
const candidates=predictions.filter(p=>{assert(Number.isFinite(p.confidence)&&p.confidence>=0&&p.confidence<=1,"confidence");return p.category===target.category&&p.confidence>=minConfidence;}).map(p=>({overlap:iou(target,p),confidence:p.confidence})).filter(p=>p.overlap>=minIoU).sort((a,b)=>b.overlap-a.overlap||b.confidence-a.confidence);
if(!candidates.length)return {status:"LOST",score:0};
if(candidates.length>1&&candidates[0].overlap-candidates[1].overlap<=margin)return {status:"AMBIGUOUS",score:null};
return {status:"MATCHED",score:candidates[0].confidence*candidates[0].overlap};
}
function randomMasks(seed,n=80,cells=64,p=.5){assert(Number.isInteger(n)&&n>0&&Number.isInteger(cells)&&cells>0&&p>0&&p<1,"mask config");const r=rng(seed);return Array.from({length:n},()=>Array.from({length:cells},()=>+(r()<p)));}
function randomSaliency(masks,scores,p=.5){assert(masks.length===scores.length&&masks.length&&p>0&&p<1,"mask lengths");const n=masks[0].length;assert(n>0&&masks.every(m=>m.length===n&&m.every(x=>x===0||x===1)),"mask values");if(scores.some(x=>x===null))return null;assert(scores.every(x=>Number.isFinite(x)&&x>=0&&x<=1),"scores");return Array.from({length:n},(_,j)=>masks.reduce((s,m,i)=>s+m[j]*scores[i],0)/(masks.length*p));}
function aggregate(fine,w,h){const f=grid(w,h,8),g=grid(w,h,4);assert(fine.length===64&&fine.every(Number.isFinite),"fine map");return g.map((c,k)=>{const r=Math.floor(k/4),q=k%4,idx=[0,1].flatMap(i=>[0,1].map(j=>(2*r+i)*8+2*q+j));const area=idx.reduce((s,i)=>s+f[i].area,0);assert(Math.abs(area-c.area)<1e-12,"area mismatch");return idx.reduce((s,i)=>s+fine[i]*f[i].area,0)/area;});}
function order(values){assert(values.length===16&&values.every(Number.isFinite),"ranking");return values.map((_,i)=>i).sort((a,b)=>values[b]-values[a]||a-b);}
function boxOrder(target,w,h){return order(grid(w,h,4).map(c=>Math.max(0,Math.min(c.x1,target.x1)-Math.max(c.x0,target.x0))*Math.max(0,Math.min(c.y1,target.y1)-Math.max(c.y0,target.y0))/((c.x1-c.x0)*(c.y1-c.y0))));}
function randomOrder(seed){const a=Array.from({length:16},(_,i)=>i),r=rng(seed);for(let i=15;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function curvePlan(ranking,w,h){assert(ranking.length===16&&new Set(ranking).size===16&&ranking.every(i=>Number.isInteger(i)&&i>=0&&i<16),"permutation");const g=grid(w,h,4);return Array.from({length:11},(_,i)=>{const k=Math.floor(i*16/10+.5),cells=ranking.slice(0,k);return {k,cells,fraction:cells.reduce((s,j)=>s+g[j].area,0)};});}
function auc(points){assert(points.length===11&&Math.abs(points[0].fraction)<1e-12&&Math.abs(points[10].fraction-1)<1e-12&&points.every((x,i)=>Number.isFinite(x.fraction)&&(!i||x.fraction>points[i-1].fraction)),"curve geometry");if(points.some(x=>x.score===null))return null;assert(points.every(x=>Number.isFinite(x.score)&&x.score>=0&&x.score<=1),"curve score");return points.slice(1).reduce((s,x,i)=>s+(x.fraction-points[i].fraction)*(x.score+points[i].score)/2,0);}
function residual(rows){assert(rows.length===16&&new Set(rows.map(x=>x.region)).size===16&&rows.every(x=>Number.isInteger(x.region)&&x.region>=0&&x.region<16&&Number.isFinite(x.coarse)&&Number.isFinite(x.fine)),"region records");const num=rows.reduce((s,x)=>s+Math.abs(x.coarse-x.fine),0),den=rows.reduce((s,x)=>s+Math.abs(x.coarse)+Math.abs(x.fine),0);return {mae:num/16,normalized:den>1e-12?num/den:null};}
function select(rows,k,key){assert(Number.isInteger(k)&&k>=0&&new Set(rows.map(x=>x.target)).size===rows.length,"selection");const eligible=rows.filter(x=>Number.isFinite(key(x)));assert(k<=eligible.length,"insufficient eligible");return [...eligible].sort((a,b)=>key(b)-key(a)||a.target.localeCompare(b.target)).slice(0,k);}
function ledger(cap){assert(Number.isInteger(cap)&&cap>0,"cap");let n=0;const events=[];return {attempt(phase){assert(["baseline","endpoint","generation","evaluation"].includes(phase),"phase");assert(n<cap,"budget exceeded");const id=++n;events.push({id,phase,status:"RESERVED"});return id;},finish(id,status){assert(["SUCCEEDED","FAILED"].includes(status)&&events[id-1]?.status==="RESERVED","invalid finish");events[id-1].status=status;},snapshot(){return events.map(e=>({...e}));}};}
return {grid,iou,match,randomMasks,randomSaliency,aggregate,order,boxOrder,randomOrder,curvePlan,auc,residual,select,ledger};
}
function selfTest(core,archive){
const c=core(),test=[],ok=(name,fn)=>{try{if(!fn())throw Error("assertion false");test.push({name,pass:true});}catch(e){test.push({name,pass:false,error:String(e)});}},near=(a,b)=>Math.abs(a-b)<1e-10,throws=f=>{try{f();return false}catch{return true}},t={x0:0,y0:0,x1:10,y1:10,category:"hat"};
ok("uneven-grid area conservation",()=>near(c.grid(23,19,8).reduce((s,x)=>s+x.area,0),1));
ok("registered weighted aggregation constant",()=>c.aggregate(Array(64).fill(3),23,19).every(x=>near(x,3)));
ok("IoU identical and disjoint",()=>c.iou(t,t)===1&&c.iou(t,{x0:20,y0:20,x1:30,y1:30})===0);
ok("matched score",()=>near(c.match(t,[{...t,confidence:.8}]).score,.8));
ok("wrong category lost",()=>c.match(t,[{...t,category:"glove",confidence:.8}]).status==="LOST");
ok("below floor lost",()=>c.match(t,[{...t,confidence:.1}]).score===0);
ok("ambiguous not zero",()=>c.match(t,[{...t,confidence:.8},{...t,confidence:.7}]).score===null);
ok("invalid confidence rejected",()=>throws(()=>c.match(t,[{...t,confidence:2}])));
ok("mask count and deterministic replay",()=>{const a=c.randomMasks(42);return a.length===80&&a.every(x=>x.length===64)&&JSON.stringify(a)===JSON.stringify(c.randomMasks(42));});
ok("random mask weighted arithmetic",()=>JSON.stringify(c.randomSaliency([[1,0],[0,1]],[.8,.2]))===JSON.stringify([.8,.2]));
ok("undefined mask score retained",()=>c.randomSaliency([[1],[0]],[null,.2])===null);
ok("stable tie breaking",()=>c.order(Array(16).fill(1)).every((x,i)=>x===i));
ok("box overlap prioritization",()=>c.boxOrder(t,40,40)[0]===0);
ok("seeded random permutation",()=>new Set(c.randomOrder(42)).size===16&&JSON.stringify(c.randomOrder(42))===JSON.stringify(c.randomOrder(42)));
ok("curve plan 9 interiors and area endpoints",()=>{const p=c.curvePlan(c.randomOrder(42),23,19);return p.length===11&&near(p[10].fraction,1)&&p.every((x,i)=>!i||x.fraction>p[i-1].fraction);});
ok("invalid ranking rejected",()=>throws(()=>c.curvePlan(Array(16).fill(0),40,40)));
ok("linear AUC actual area",()=>near(c.auc(c.curvePlan(c.randomOrder(42),23,19).map(x=>({...x,score:1-x.fraction}))),.5));
ok("ambiguous curve undefined",()=>c.auc(c.curvePlan(c.randomOrder(42),23,19).map((x,i)=>({...x,score:i===5?null:.5})))===null);
ok("zero amplitude not perfect reliability",()=>c.residual(Array.from({length:16},(_,region)=>({region,coarse:0,fine:0}))).normalized===null);
ok("nonzero additive response",()=>c.residual(Array.from({length:16},(_,region)=>({region,coarse:.1,fine:.1}))).normalized===0);
ok("opposite response maximal normalized residual",()=>near(c.residual(Array.from({length:16},(_,region)=>({region,coarse:.1,fine:-.1}))).normalized,1));
ok("abstention excludes unavailable",()=>c.select([{target:"A",v:null},{target:"B",v:.7}],1,x=>x.v)[0].target==="B");
ok("budget reserves before call and counts failure",()=>{const l=c.ledger(2);l.finish(l.attempt("baseline"),"FAILED");l.finish(l.attempt("generation"),"SUCCEEDED");return throws(()=>l.attempt("evaluation"))&&l.snapshot().length===2;});
ok("budget duplicate finish rejected",()=>{const l=c.ledger(1),id=l.attempt("baseline");l.finish(id,"SUCCEEDED");return throws(()=>l.finish(id,"SUCCEEDED"));});
ok("synthetic deletion/insertion endpoints and shared area",()=>{let p=c.curvePlan(c.boxOrder(t,40,40),40,40);let d=c.auc(p.map(x=>({...x,score:x.cells.includes(0)?0:1}))),i=c.auc(p.map(x=>({...x,score:x.cells.includes(0)?1:0})));return d<.1&&i>.9&&near(d+i,1);});
const rr=archive.regionRows;let groups=new Map();for(const r of rr){const k=r.target+"/"+r.fill;if(!groups.has(k))groups.set(k,[]);groups.get(k).push(r);}
const rows=archive.targets.map(t=>{let a={target:t.target,image:t.image,confidence:t.confidence};for(const fill of ["gray","blur"]){const r=groups.get(t.target+"/"+fill);if(r){a[fill]={...c.residual(r),rho:t[fill].rho};}}return a;});
ok("archive 960 regions and 60 estimable maps",()=>rr.length===960&&groups.size===60);
ok("archive MAE reproduces stored targets",()=>rows.every((r,i)=>["gray","blur"].every(f=>!r[f]||near(r[f].mae,archive.targets[i][f].mae))));
ok("normalized residual bounded",()=>rows.every(r=>["gray","blur"].every(f=>!r[f]||r[f].normalized===null||r[f].normalized>=0&&r[f].normalized<=1+1e-12)));
const paired=rows.filter(r=>r.gray&&r.blur);ok("archive paired 14 across eight images",()=>paired.length===14&&new Set(paired.map(x=>x.image)).size===8);
const avg=a=>a.reduce((s,x)=>s+x,0)/a.length;
const retention=[7,10,14].map(k=>{const out={k,conditional_total:14,all_operator_targets:16};for(const [name,key] of [["confidence",r=>r.confidence],["rank",r=>r.gray.rho],["raw_residual",r=>-r.gray.mae],["normalized_residual",r=>r.gray.normalized===null?null:-r.gray.normalized],["equal_weight_candidate",r=>r.gray.normalized===null?null:((r.gray.rho+1)/2+1-r.gray.normalized)/2]]){const selected=c.select(paired,k,key);out[name]={mean_blur_rho:avg(selected.map(r=>r.blur.rho)),mean_blur_normalized_residual:avg(selected.map(r=>r.blur.normalized))};}return out;});
return {tests:test,passed:test.filter(x=>x.pass).length,total:test.length,normalized:{paired_gray_mean:avg(paired.map(x=>x.gray.normalized)),paired_blur_mean:avg(paired.map(x=>x.blur.normalized)),pairs:paired.length,all_gray_mean:avg(rows.filter(x=>x.gray).map(x=>x.gray.normalized)),all_blur_mean:avg(rows.filter(x=>x.blur).map(x=>x.blur.normalized))},retention,model_calls:0};
}
module.exports={benchmarkCore,selfTest};
if(require.main===module){const fs=require('node:fs');const path=require('node:path');const archive=JSON.parse(fs.readFileSync(path.resolve(__dirname,'../submissions/array/V42_C_RESPONSE_RESIDUAL_RESULTS_2026-11-30.json'),'utf8'));const out=selfTest(benchmarkCore,archive);console.log(JSON.stringify(out,null,2));if(out.passed!==out.total)process.exitCode=1;}
