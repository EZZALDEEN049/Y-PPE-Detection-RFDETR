// V42-B. Offline exploratory audit. Run: node research/seer-ppe/tools/v42b_archive_audit.cjs
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const paths = [
  "V38_B_FROZEN_CANDIDATE_SAMPLE_2026-11-23.json",
  "outputs/v38b_authorized_2026-11-23/V38_B_FINAL_NUMERICAL_RESULTS_SUMMARY_2026-11-23.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_00_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_01_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_02_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_03_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_04_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_05_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_06_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_07_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_08_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_09_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_10_OF_12.json",
  "V26_ORIGINAL_VALID_GEOMETRY_SHARD_11_OF_12.json"
];
function analyze(d){
const [p,s,...shards]=d;const assert=(x,m)=>{if(!x)throw Error(m)};const sources=shards.flatMap(x=>x.rows);const im=new Map(sources.map(x=>[x.source_id,x]));const plan=new Map(p.targets.map(x=>[x.target_id,x]));const pi=new Map(p.images.map(x=>[x.source_id,x]));const rs=s.individual_target_numeric_rows;assert(im.size===459&&sources.length===459&&plan.size===48&&rs.length===48&&new Set(rs.map(x=>x.target_id)).size===48&&pi.size===24,"cardinality");
const rows=rs.map(t=>{const z=plan.get(t.target_id),i=pi.get(t.source_id),j=im.get(t.source_id);assert(z&&i&&j&&z.source_id===t.source_id&&z.class_name===t.class_name&&i.width===j.image_width&&i.height===j.image_height,"join");return {id:t.source_id,rho:t.rho,category:t.class_name,confidence:z.baseline_confidence_from_v26,iou:z.baseline_author_reference_iou,area:z.bbox_xywh.width*z.bbox_xywh.height/(i.width*i.height),annotations:j.current_author_boxes.length,predictions:j.model_predictions.length,blur:t.blur_fill_rho??null,mae:t.mean_abs_density_difference};});
const v=rows.filter(t=>Number.isFinite(t.rho));const ids=[...new Set(v.map(x=>x.id))];assert(v.length===45&&ids.length===24,"valid");
const avg=a=>a.reduce((s,x)=>s+x,0)/a.length;const rank=a=>a.map(x=>1+a.filter(y=>y<x).length+(a.filter(y=>y===x).length-1)/2);const corr=(a,k)=>{const x=rank(a.map(t=>t[k])),y=rank(a.map(t=>t.rho)),mx=avg(x),my=avg(y);const den=Math.sqrt(x.reduce((s,z)=>s+(z-mx)**2,0)*y.reduce((s,z)=>s+(z-my)**2,0));return den?x.reduce((s,z,i)=>s+(z-mx)*(y[i]-my),0)/den:null};
const range=a=>[Math.min(...a),Math.max(...a)];let seed=421130;const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};const blocks=ids.map(id=>v.filter(x=>x.id===id));const boot=Array.from({length:2000},()=>Array.from({length:24},()=>blocks[Math.floor(rng()*24)]).flat());const q=(a,p)=>a.sort((x,y)=>x-y)[Math.floor((a.length-1)*p)];
const keys=["confidence","iou","area","annotations","predictions"];const associations=keys.map(k=>{const b=boot.map(a=>corr(a,k)).filter(Number.isFinite);return {variable:k,rho:corr(v,k),leave_one_image_out:range(ids.map(id=>corr(v.filter(x=>x.id!==id),k))),bootstrap_descriptive_95:[q([...b],.025),q([...b],.975)],bootstrap_valid:b.length,predictor_range:range(v.map(x=>x[k]))}});
const groups=[...new Set(rows.map(x=>x.category))].sort().map(c=>{const a=rows.filter(x=>x.category===c),b=a.filter(x=>Number.isFinite(x.rho));return {category:c,n:a.length,valid:b.length,mean_rho:b.length?avg(b.map(x=>x.rho)):null}});
const pair=rows.filter(x=>Number.isFinite(x.rho)&&Number.isFinite(x.blur));assert(pair.length===14,"paired");return {status:"EXPLORATORY_ARCHIVED_ANALYSIS",n:rows.length,valid:v.length,images:ids.length,mean_rho:avg(v.map(x=>x.rho)),mean_abs_density_difference:avg(v.map(x=>x.mae)),associations,category_summary:groups,paired_operator:{n:pair.length,gray:avg(pair.map(x=>x.rho)),blur:avg(pair.map(x=>x.blur)),mean_delta:avg(pair.map(x=>x.blur-x.rho))},model_calls:0,bootstrap_seed:421130,bootstrap_draws:2000};
}
const data=paths.map(p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8')));
console.log(JSON.stringify(analyze(data),null,2));
