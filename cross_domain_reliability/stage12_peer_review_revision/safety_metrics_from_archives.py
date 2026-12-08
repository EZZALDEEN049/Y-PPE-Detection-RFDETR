#!/usr/bin/env python3
"""Reproduce descriptive safety summaries from archived exact aggregate counts."""
import argparse, math
from pathlib import Path
from cpu_preflight import SOURCE, csv_rows, recorded_support, require, write_csv
def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    data=csv_rows(SOURCE/"stage11e_image_cluster_bootstrap_safety_ci.csv")
    lookup={(r["direction"],r["class"],r["metric"]):r for r in data}
    require(len(lookup)==len(data)==12,"input matrix")
    rows=[];totals=[]
    for d,ds in (("Y_to_C","Construction-PPE-h9-v2"),("C_to_Y","Y-PPE-h9-v2")):
        subset=[]
        for c in ("no_helmet","no_gloves","no_boots"):
            f=lookup[d,c,"consensus_fn_rate"];r=lookup[d,c,"mean_recall_across_3_seeds"]
            n=int(f["n_gt_objects"]);m=int(f["n_images_with_class"])
            require(n==recorded_support()[ds,"test",c] and r["n_gt_objects"]==f["n_gt_objects"] and r["n_images_with_class"]==f["n_images_with_class"],"support drift")
            k=round(float(f["point_estimate"])*n);t=round(float(r["point_estimate"])*3*n)
            require(math.isclose(k/n,float(f["point_estimate"]),abs_tol=1e-12) and math.isclose(t/(3*n),float(r["point_estimate"]),abs_tol=1e-12) and n-k<=t<=3*(n-k),"noninteger/inconsistent counts")
            subset.append(dict(direction=d,category=c,gt_objects=n,positive_images=m,seed_object_opportunities=3*n,tp_across_seeds=t,fn_across_seeds=3*n-t,mean_fnr=1-t/(3*n),consensus_missed=k,consensus_fnr=k/n,detected_by_at_least_one_seed=n-k))
        rows.extend(subset)
        n=sum(r["gt_objects"] for r in subset);k=sum(r["consensus_missed"] for r in subset);t=sum(r["tp_across_seeds"] for r in subset)
        macro=sum(r["tp_across_seeds"]/r["seed_object_opportunities"] for r in subset)/3
        totals.append(dict(direction=d,gt_objects=n,seed_object_opportunities=3*n,tp_across_seeds=t,fn_across_seeds=3*n-t,micro_recall=t/(3*n),micro_fnr=1-t/(3*n),macro_recall=macro,macro_fnr=1-macro,pooled_consensus_fnr=k/n,consensus_missed=k,detected_by_at_least_one_seed=n-k,worst_class_recall=min(r["tp_across_seeds"]/r["seed_object_opportunities"] for r in subset)))
    a.out.mkdir(parents=True,exist_ok=False)
    write_csv(a.out/"safety_class_metrics.csv",rows);write_csv(a.out/"safety_direction_metrics.csv",totals)
    print("PASS_ARCHIVED_DESCRIPTIVE_SAFETY_METRICS_ONLY")
if __name__=="__main__":main()
