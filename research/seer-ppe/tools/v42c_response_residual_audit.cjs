// Offline analysis of immutable V38-B inputs; no model calls.
const fs=require('node:fs');const path=require('node:path');
function analyze(raw,summary) {
 const check=(b,m)=>{if(!b)throw Error(m)}, near=(a,b)=>check(Number.isFinite(a)&&Number.isFinite(b)&&Math.abs(a-b)<1e-10,"numeric mismatch");
 const mean=a=>a.length?a.reduce((s,v)=>s+v,0)/a.length:null, median=a=>{a=[...a].sort((a,b)=>a-b);return a.length?(a[(a.length-1)>>1]+a[a.length>>1])/2:null};
 const ranks=a=>a.map(x=>1+a.filter(y=>y<x).length+(a.filter(y=>y===x).length-1)/2);
 const corr=(x,y)=>{x=ranks(x);y=ranks(y);const a=mean(x),b=mean(y),d=Math.sqrt(x.reduce((s,v)=>s+(v-a)**2,0)*y.reduce((s,v)=>s+(v-b)**2,0));return d?x.reduce((s,v,i)=>s+(v-a)*(y[i]-b),0)/d:null};
 const sm=new Map(summary.individual_target_numeric_rows.map((t,i)=>[t.target_id,{...t,alias:`T${String(i+1).padStart(2,"0")}`}]));
 check(raw.status==="COMPLETED"&&raw.calls_attempted===4984&&raw.calls_succeeded===4984&&raw.per_image.length===24&&sm.size===48,"archive");
 const targets=[], regionRows=[], counts={}, seen=new Set(), images=new Map();
 for(const im of raw.per_image) {
   check(!images.has(im.source_id)&&im.targets.length===2,"image");
   images.set(im.source_id,`I${String(images.size+1).padStart(2,"0")}`);
   for(const t of im.targets) {
     const z=sm.get(t.target_id);check(z&&z.source_id===im.source_id&&z.class_name===t.class_name&&!seen.has(t.target_id),"join");seen.add(t.target_id);
     const a={target:z.alias,image:images.get(im.source_id),category:t.class_name,confidence:t.baseline.confidence};
     check(t.baseline.status==="MATCHED"&&Number.isFinite(a.confidence),"baseline");
     for(const fill of ["gray","blur"]) {
       const f=t[fill==="gray"?"gray_map_8x8":"blur_fill_map_8x8"],g=t[fill==="gray"?"gray_map_4x4":"blur_fill_map_4x4"];
       if(f===null&&g===null)continue;check(Array.isArray(f)&&f.length===64&&Array.isArray(g)&&g.length===16,"map size");
       for(const [n,m] of [[8,f],[4,g]]) {
         check(new Set(m.map(v=>`${v.row},${v.col}`)).size===n*n,"grid uniqueness");near(m.reduce((s,v)=>s+v.area_fraction,0),1);
         for(const v of m){check(v.row>=0&&v.row<n&&v.col>=0&&v.col<n&&v.area_fraction>0,"geometry");const key=`${fill}_${n}_${v.status}`;counts[key]=(counts[key]||0)+1;
           if(v.score_drop!==null){near(v.score_drop,a.confidence-v.score_after);if(v.status==="LOST")near(v.score_after,0);else check(v.status==="MATCHED","unexpected nonnull status");}
           else check(v.status==="AMBIGUOUS","undefined status "+v.status);
         }
       }
       const cr=fill==="gray"?t.cross_resolution:t.operator_ablation.blur_fill;
       const q={status:cr.status,rows:[]};a[fill]=q;
       if([...f,...g].some(x=>x.score_drop===null)){check(cr.status==="AMBIGUOUS_REGION","missing");continue;}
       check(cr.status==="AVAILABLE","available");const fm=new Map(f.map(v=>[`${v.row},${v.col}`,v]));
       const gs=[...g].sort((a,b)=>a.row-b.row||a.col-b.col);
       for(const c of gs){const ch=[0,1].flatMap(i=>[0,1].map(j=>fm.get(`${2*c.row+i},${2*c.col+j}`)));check(ch.every(Boolean),"child");near(ch.reduce((s,v)=>s+v.area_fraction,0),c.area_fraction);
         const sum=ch.reduce((s,v)=>s+v.score_drop,0), delta=c.score_drop-sum, k=c.row*4+c.col;
         near(sum/c.area_fraction,cr.signed_density_pooled_fine[k]);near(c.score_drop/c.area_fraction,cr.signed_density_direct_coarse[k]);
         q.rows.push({target:a.target,image:a.image,fill,region:k,coarse:c.score_drop,fine:sum,residual:delta,area:c.area_fraction,all_matched:[c,...ch].every(v=>v.status==="MATCHED")});
       }
       q.rho=corr(q.rows.map(x=>x.fine/x.area),q.rows.map(x=>x.coarse/x.area));near(q.rho,cr.spearman_rho);near(q.rho,fill==="gray"?z.rho:z.blur_fill_rho);
       q.mae=mean(q.rows.map(x=>Math.abs(x.residual)));q.bias=mean(q.rows.map(x=>x.residual));q.density_mae=mean(q.rows.map(x=>Math.abs(x.residual/x.area)));near(q.density_mae,cr.mean_absolute_density_difference);
       q.large_fraction=mean(q.rows.map(x=>+(Math.abs(x.residual)>=.05)));regionRows.push(...q.rows);
     }
     targets.push(a);
   }
 }
 check(seen.size===48,"target total");
 const gray=targets.filter(t=>t.gray?.status==="AVAILABLE"),blur=targets.filter(t=>t.blur?.status==="AVAILABLE"),paired=targets.filter(t=>t.gray?.status==="AVAILABLE"&&t.blur?.status==="AVAILABLE");
 check(gray.length===45&&blur.length===15&&paired.length===14&&regionRows.length===960,"denominators");
 function summarize(ts,fill) {
   const rr=ts.flatMap(t=>t[fill].rows),mm=rr.filter(x=>x.all_matched);
   const sign=(r,eps)=>{const nz=r.filter(x=>Math.abs(x.coarse)>eps&&Math.abs(x.fine)>eps);return {comparable:nz.length,opposite:nz.filter(x=>x.coarse*x.fine<0).length};};
   return {targets:ts.length,regions:rr.length,mean_rho:mean(ts.map(t=>t[fill].rho)),target_mean_absolute_residual:mean(ts.map(t=>t[fill].mae)),median_target_mae:median(ts.map(t=>t[fill].mae)),mean_signed_residual:mean(rr.map(x=>x.residual)),abs_residual_ge_0_05:rr.filter(x=>Math.abs(x.residual)>=.05).length,sign_disagreement_exact_nonzero:sign(rr,0),sign_disagreement_both_gt_0_01:sign(rr,.01),all_five_matched_regions:mm.length,all_five_matched_region_mae:mean(mm.map(x=>Math.abs(x.residual))),all_five_matched_sign:sign(mm,.01),rank_vs_mae_spearman:corr(ts.map(t=>t[fill].rho),ts.map(t=>t[fill].mae))};
 }
 const group=new Map();for(const t of paired){if(!group.has(t.image))group.set(t.image,[]);group.get(t.image).push(t.blur.mae-t.gray.mae);}
 const means=[...group.values()].map(mean);let seed=426301;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};const boot=Array.from({length:5000},()=>mean(means.map(()=>means[Math.floor(rand()*means.length)]))).sort((a,b)=>a-b);
 const coverage=[]; const sorted=(key)=>[...paired].sort((a,b)=>key(b)-key(a)||a.target.localeCompare(b.target));for(const k of [7,10,14]){const row={k,eligible:14};for(const [name,key] of [["gray_rank",t=>t.gray.rho],["confidence",t=>t.confidence],["low_gray_residual",t=>-t.gray.mae]]){const selected=sorted(key).slice(0,k);row[name]={mean_blur_rho:mean(selected.map(t=>t.blur.rho)),mean_blur_mae:mean(selected.map(t=>t.blur.mae))};}row.random_expected={mean_blur_rho:mean(paired.map(t=>t.blur.rho)),mean_blur_mae:mean(paired.map(t=>t.blur.mae))};coverage.push(row);}
 return {status:"EXECUTED_POST_HOC_ARCHIVE_ANALYSIS",model_calls_new:0,counts,gray:summarize(gray,"gray"),blur:summarize(blur,"blur"),paired_gray:summarize(paired,"gray"),paired_blur:summarize(paired,"blur"),paired:{images:means.length,mean_target_delta_mae:mean(paired.map(t=>t.blur.mae-t.gray.mae)),mean_image_delta_mae:mean(means),blur_mae_lower:paired.filter(t=>t.blur.mae<t.gray.mae).length,cluster_bootstrap_95_descriptive:[boot[Math.floor(4999*.025)],boot[Math.floor(4999*.975)]]},exploratory_retention:coverage,targets:targets.map(t=>({...t,gray:t.gray?{...t.gray,rows:undefined}:undefined,blur:t.blur?{...t.blur,rows:undefined}:undefined})),regionRows};
}
const root=path.resolve(__dirname,'..','outputs','v38b_authorized_2026-11-23');
const raw=JSON.parse(fs.readFileSync(path.join(root,'V38_B_ACTUAL_XAI_RESULTS_2026-11-23.json'),'utf8'));
const summary=JSON.parse(fs.readFileSync(path.join(root,'V38_B_FINAL_NUMERICAL_RESULTS_SUMMARY_2026-11-23.json'),'utf8'));
console.log(JSON.stringify(analyze(raw,summary),null,2));
