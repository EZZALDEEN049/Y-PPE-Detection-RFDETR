// Offline synthetic integration harness. No network, real images or model APIs.
function integrated(){
 const check=(x,m)=>{if(!x)throw Error(m)}, mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
 const rng=seed=>()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const grid=(w,h,n)=>Array.from({length:n*n},(_,k)=>({k,x0:Math.floor((k%n)*w/n),x1:Math.floor((k%n+1)*w/n),y0:Math.floor(Math.floor(k/n)*h/n),y1:Math.floor((Math.floor(k/n)+1)*h/n)}));
 const area=c=>(c.x1-c.x0)*(c.y1-c.y0);
 const intersection=(a,b)=>Math.max(0,Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0))*Math.max(0,Math.min(a.y1,b.y1)-Math.max(a.y0,b.y0));
 const iou=(a,b)=>intersection(a,b)/(area(a)+area(b)-intersection(a,b));
 const order=v=>v.map((_,i)=>i).sort((a,b)=>v[b]-v[a]||a-b);
 const shuffle=seed=>{let a=Array.from({length:16},(_,i)=>i),r=rng(seed);for(let i=15;i>0;i--){let j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
 const validBox=b=>[b.x0,b.x1,b.y0,b.y1].every(Number.isFinite)&&area(b)>0&&b.x1>b.x0&&b.y1>b.y0&&typeof b.category==="string";
 function score(targets,preds){
   check(Array.isArray(preds)&&preds.every(p=>validBox(p)&&Number.isFinite(p.confidence)&&p.confidence>=0&&p.confidence<=1),"invalid prediction");
   const r=targets.map(t=>{const c=preds.map((p,i)=>({p,i,o:iou(t,p)})).filter(x=>x.p.category===t.category&&x.p.confidence>=.2&&x.o>=.5).sort((a,b)=>b.o-a.o||b.p.confidence-a.p.confidence||a.i-b.i);return !c.length?{status:"LOST",score:0}:c.length>1&&c[0].o-c[1].o<=.05?{status:"AMBIGUOUS",score:null}:{status:"MATCHED",score:c[0].p.confidence*c[0].o,index:c[0].i};});
   for(const i of new Set(r.filter(x=>x.status==="MATCHED").map(x=>x.index))){const matches=r.filter(x=>x.index===i);if(matches.length>1)for(const x of matches){x.status="AMBIGUOUS";x.score=null;delete x.index;}}
   return r;
 }
 function blur(src,w,h,sigma){const rad=Math.ceil(3*sigma),k=Array.from({length:2*rad+1},(_,i)=>Math.exp(-((i-rad)**2)/(2*sigma*sigma))),z=k.reduce((s,x)=>s+x,0);const temp=new Float64Array(src.length),out=new Uint8Array(src.length),clamp=(x,m)=>Math.max(0,Math.min(m-1,x));for(let y=0;y<h;y++)for(let x=0;x<w;x++)for(let c=0;c<3;c++){let v=0;for(let d=-rad;d<=rad;d++)v+=src[(y*w+clamp(x+d,w))*3+c]*k[d+rad]/z;temp[(y*w+x)*3+c]=v;}for(let y=0;y<h;y++)for(let x=0;x<w;x++)for(let c=0;c<3;c++){let v=0;for(let d=-rad;d<=rad;d++)v+=temp[(clamp(y+d,h)*w+x)*3+c]*k[d+rad]/z;out[(y*w+x)*3+c]=Math.round(v);}return out;}
 function paint(src,fill,w,cells){const out=new Uint8Array(src);for(const c of cells)for(let y=c.y0;y<c.y1;y++)for(let x=c.x0;x<c.x1;x++){let k=(y*w+x)*3;out.set(fill.subarray(k,k+3),k);}return out;}
 function run({image,w,h,targets,detector,seed,cap=306}){
   check(image instanceof Uint8Array&&Number.isInteger(w)&&Number.isInteger(h)&&w>=8&&h>=8&&image.length===w*h*3&&targets.length>=1&&targets.length<=2&&targets.every(validBox)&&Number.isInteger(cap)&&cap>0,"invalid input");
   const events=[],g8=grid(w,h,8),g4=grid(w,h,4),gray=new Uint8Array(image.length).fill(128),blurred=blur(image,w,h,.01*Math.min(w,h)),r=rng(seed);
   function call(x,phase){check(events.length<cap,"CAP");const e={id:events.length+1,phase,status:"RESERVED"};events.push(e);try{const out=score(targets,detector(x));e.status="SUCCEEDED";return out;}catch(err){e.status="FAILED";throw err;}}
   const output={status:"COMPLETED",targets:targets.map(()=>({})),events};
   try{
     const baseline=call(image,"baseline"),endpoint=call(blurred,"endpoint");
     for(let j=0;j<targets.length;j++){output.targets[j].baseline=baseline[j];output.targets[j].endpoint=endpoint[j];}
     const f=g8.map(c=>call(paint(image,gray,w,[c]),"generation")),g=g4.map(c=>call(paint(image,gray,w,[c]),"generation"));
     const masks=Array.from({length:80},()=>g8.map(()=>+(r()<.5)));
     const random=masks.map(m=>call(paint(image,gray,w,g8.filter((_,i)=>!m[i])),"generation"));
     for(let j=0;j<targets.length;j++){
       const out=output.targets[j],b=baseline[j];out.status=b.status==="MATCHED"?"ELIGIBLE":"BASELINE_"+b.status;
       if(out.status!=="ELIGIBLE")continue;
       const drops=xs=>xs.map(x=>x[j].score===null?null:b.score-x[j].score),fd=drops(f),gd=drops(g);
       const rankings={random:shuffle(seed+j+1),box:order(g4.map(c=>intersection(c,targets[j])/area(c)))};
       if(!fd.includes(null)&&!gd.includes(null)){
         const pooled=g4.map((c,k)=>{const rr=Math.floor(k/4),cc=k%4;return [0,1].flatMap(i=>[0,1].map(l=>(2*rr+i)*8+2*cc+l)).reduce((s,i)=>s+fd[i],0);});
         const residual=gd.reduce((s,x,k)=>s+Math.abs(x-pooled[k]),0),amp=gd.reduce((s,x,k)=>s+Math.abs(x)+Math.abs(pooled[k]),0);
         out.discrepancy={raw:residual/16,normalized:amp>1e-12?residual/amp:null};
         const rank=v=>v.map(x=>1+v.filter(y=>y<x).length+(v.filter(y=>y===x).length-1)/2);
         const p=rank(pooled.map((x,k)=>x/area(g4[k]))),q=rank(gd.map((x,k)=>x/area(g4[k]))),pm=mean(p),qm=mean(q),den=Math.sqrt(p.reduce((s,x)=>s+(x-pm)**2,0)*q.reduce((s,x)=>s+(x-qm)**2,0));
         out.rho=den?p.reduce((s,x,k)=>s+(x-pm)*(q[k]-qm),0)/den:null;
         out.candidate=out.rho!==null&&out.discrepancy.normalized!==null?((out.rho+1)/2+1-out.discrepancy.normalized)/2:null;
         rankings.grid=order(gd.map((x,k)=>x/area(g4[k])));
       }else{out.rho=null;out.candidate=null;out.grid_status="AMBIGUOUS";}
       if(!random.some(x=>x[j].score===null)){const v=g8.map((_,i)=>random.reduce((s,x,k)=>s+masks[k][i]*x[j].score,0)/40);rankings.adapted=order(g4.map((c,k)=>{const rr=Math.floor(k/4),cc=k%4;return [0,1].flatMap(i=>[0,1].map(l=>(2*rr+i)*8+2*cc+l)).reduce((s,i)=>s+v[i]*area(g8[i]),0)/area(c);}));}else out.adapted_status="AMBIGUOUS";
       out.methods={};
       for(const [name,ranking] of Object.entries(rankings)){
         out.methods[name]={ranking};
         for(const direction of ["deletion","insertion"]){
           const points=Array.from({length:11},(_,i)=>{const n=Math.floor(i*16/10+.5),selected=ranking.slice(0,n),fraction=selected.reduce((s,k)=>s+area(g4[k]),0)/(w*h);let result;if(i===0)result=direction==="deletion"?b:endpoint[j];else if(i===10)result=direction==="deletion"?endpoint[j]:b;else result=call(direction==="deletion"?paint(image,blurred,w,selected.map(k=>g4[k])):paint(blurred,image,w,selected.map(k=>g4[k])),"evaluation")[j];return {fraction,score:result.score,status:result.status};});
           const auc=points.some(x=>x.score===null)?null:points.slice(1).reduce((s,x,i)=>s+(x.fraction-points[i].fraction)*(x.score+points[i].score)/2,0);out.methods[name][direction]={auc,points};
         }
       }
     }
   }catch(e){output.status="STOPPED";output.error=String(e);}
   return output;
 }
 function fixture(i=0,variant=0){const w=23+i,h=19+i,targets=[{x0:1,y0:1,x1:7,y1:7,category:"hat"},{x0:w-8,y0:h-8,x1:w-2,y1:h-2,category:"vest"}],image=new Uint8Array(w*h*3).fill(128);
   for(const t of targets)for(let y=t.y0;y<t.y1;y++)for(let x=t.x0;x<t.x1;x++)for(let c=0;c<3;c++)image[(y*w+x)*3+c]=(x+y)%2?245:10;
   const detector=x=>targets.map(t=>{let z=0;for(let y=t.y0;y<t.y1;y++)for(let j=t.x0;j<t.x1;j++)z+=Math.abs(x[(y*w+j)*3]-128)/128;return {...t,confidence:Math.min(.99,(variant?.2:.12)+(variant?.75:.86)*z/area(t))};});
   return {w,h,targets,image,detector,seed:426200+i*10+variant};
 }
 return {run,fixture,score,blur,paint,grid};
}
function verify(make){
 const c=make(),tests=[],test=(n,f)=>{try{if(!f())throw Error("false");tests.push({name:n,pass:true});}catch(e){tests.push({name:n,pass:false,error:String(e)});}};
 const runs=Array.from({length:8},(_,i)=>c.run(c.fixture(i>>1,i%2)));
 const full=runs[0],all=runs.flatMap(x=>x.events),near=(a,b)=>Math.abs(a-b)<1e-10;
 test("eight synthetic detector-image runs complete",()=>runs.every(x=>x.status==="COMPLETED"));
 test("306 calls each, total 2448",()=>runs.every(x=>x.events.length===306)&&all.length===2448);
 test("160 generation calls per detector-image",()=>runs.every(x=>x.events.filter(e=>e.phase==="generation").length===160));
 test("144 evaluation calls per detector-image",()=>runs.every(x=>x.events.filter(e=>e.phase==="evaluation").length===144));
 test("no unfinished reservations",()=>all.every(e=>e.status==="SUCCEEDED"));
 test("all four rankings permutations",()=>runs.every(r=>r.targets.every(t=>Object.keys(t.methods).length===4&&Object.values(t.methods).every(m=>new Set(m.ranking).size===16))));
 test("64 method-target results and 128 curves",()=>runs.flatMap(r=>r.targets.flatMap(t=>Object.values(t.methods))).length===64);
 test("all curves valid actual area and finite AUC",()=>runs.every(r=>r.targets.every(t=>Object.values(t.methods).every(m=>["deletion","insertion"].every(d=>{const p=m[d].points;return p.length===11&&near(p[0].fraction,0)&&near(p[10].fraction,1)&&p.every((x,i)=>!i||x.fraction>p[i-1].fraction)&&m[d].auc>=0&&m[d].auc<=1;})))));
 test("shared endpoints agree for all methods",()=>runs.every(r=>r.targets.every(t=>Object.values(t.methods).every(m=>m.deletion.points[0].score===t.baseline.score&&m.deletion.points[10].score===t.endpoint.score&&m.insertion.points[0].score===t.endpoint.score&&m.insertion.points[10].score===t.baseline.score))));
 test("repeat deterministic",()=>JSON.stringify(full)===JSON.stringify(c.run(c.fixture())));
 test("cap stops before excess",()=>{const x=c.run({...c.fixture(),cap:3});return x.status==="STOPPED"&&x.events.length===3&&x.error.includes("CAP");});
 test("adapter failure consumes reservation and stops",()=>{const x=c.run({...c.fixture(),detector:()=>{throw Error("mock failure")}});return x.status==="STOPPED"&&x.events.length===1&&x.events[0].status==="FAILED";});
 test("invalid score is a failed request",()=>{const f=c.fixture(),x=c.run({...f,detector:()=>[{...f.targets[0],confidence:2}]});return x.status==="STOPPED"&&x.events[0].status==="FAILED";});
 test("duplicate identity cannot be reused",()=>{const t=c.fixture().targets[0];return c.score([t,t],[{...t,confidence:.9}]).every(x=>x.status==="AMBIGUOUS"&&x.score===null);});
 test("baseline absent remains excluded",()=>{const x=c.run({...c.fixture(),detector:()=>[]});return x.status==="COMPLETED"&&x.targets.every(t=>t.status==="BASELINE_LOST"&&!t.methods)&&x.events.length===162;});
 test("baseline ambiguous remains excluded",()=>{const f=c.fixture(),x=c.run({...f,detector:()=>[{...f.targets[0],confidence:.8},{...f.targets[0],confidence:.7}]});return x.targets[0].status==="BASELINE_AMBIGUOUS"&&!x.targets[0].methods;});
 test("constant blur remains constant",()=>c.blur(new Uint8Array(9*11*3).fill(128),9,11,.5).every(x=>x===128));
 test("paint does not mutate source",()=>{const f=c.fixture(),src=[...f.image];c.paint(f.image,new Uint8Array(f.image.length),f.w,c.grid(f.w,f.h,4).slice(0,1));return src.every((x,i)=>x===f.image[i]);});
 test("candidate scores bounded or undefined",()=>runs.every(r=>r.targets.every(t=>t.candidate===null||t.candidate>=0&&t.candidate<=1+1e-12)));
 return {status:"SYNTHETIC_ONLY",tests,passed:tests.filter(x=>x.pass).length,total:tests.length,synthetic_runs:runs.length,synthetic_calls:all.length,real_model_calls:0,curves:runs.flatMap(r=>r.targets.flatMap(t=>Object.values(t.methods||{}))).length*2,phases:Object.fromEntries(["baseline","endpoint","generation","evaluation"].map(p=>[p,all.filter(e=>e.phase===p).length])),run_summaries:runs.map(r=>({status:r.status,calls:r.events.length,targets:r.targets.map(t=>({status:t.status,methods:Object.fromEntries(Object.entries(t.methods||{}).map(([k,m])=>[k,{deletion:m.deletion.auc,insertion:m.insertion.auc}]))}))}))};
}
module.exports={integrated,verify};
if(require.main===module){const r=verify(integrated);console.log(JSON.stringify(r,null,2));if(r.passed!==r.total)process.exitCode=1;}
