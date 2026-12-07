#!/usr/bin/env python3
"""Stage 12C: exact image-endpoint intervals and partial-identification bounds.
Uses archived Stage 11E aggregates only. No prediction regeneration.
"""
import argparse, csv, json, math
from pathlib import Path
from cpu_preflight import SOURCE, csv_rows, recorded_support, require, write_csv

ALPHA=.05
DIRECTIONS={"Y_to_C":"Construction-PPE-h9-v2","C_to_Y":"Y-PPE-h9-v2"}
CLASSES=("no_helmet","no_gloves","no_boots")

def lower(n,k,alpha=ALPHA):
    require(0<=k<=n and n>0 and 0<alpha<1,"invalid binomial parameters")
    if k==0:return 0.0
    if k==n:return (alpha/2)**(1/n)
    lo,hi=0.,1.
    for _ in range(80):
        p=(lo+hi)/2
        tail=math.fsum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
        if tail<alpha/2:lo=p
        else:hi=p
    return (lo+hi)/2

def cp(n,k):
    return lower(n,k),1-lower(n,n-k)

def selftest():
    # Known exact boundary and interior reference values.
    require(cp(5,5)==(.025**.2,1.),"boundary")
    require(abs(cp(15,15)[0]-.7819806390894659)<1e-12,"boundary reference")
    require(abs(cp(10,5)[0]-.1870860284473985)<1e-12,"interior reference")
    require(abs(cp(10,5)[1]-.8129139715526015)<1e-12,"interior reference")
    for n in range(1,21):
        for k in range(n+1):
            lo,hi=cp(n,k)
            require(0<=lo<=k/n<=hi<=1,"interval invalid")
            if k:require(cp(n,k-1)[0]<=lo and cp(n,k-1)[1]<=hi,"nonmonotone")
    # Exhaustively enumerate hypothetical image-level allocations for small
    # n to check that the combinatorial bounds include all feasible outcomes.
    import itertools
    for m in range(1,5):
        for totals in itertools.product(range(1,4),repeat=m):
            n=sum(totals)
            for found in itertools.product(*(range(x+1) for x in totals)):
                d=sum(found); q=sum(x==0 for x in found)
                require(max(0,m-d)<=q<=m-int(d>0),"identification bound violation")

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    selftest()
    support=recorded_support()
    inputs=csv_rows(SOURCE/"stage11e_image_cluster_bootstrap_safety_ci.csv")
    lookup={(r["direction"],r["class"],r["metric"]):r for r in inputs}
    require(len(inputs)==len(lookup)==12,"unexpected input matrix")
    rows=[]; boundary=[]; archived=[]
    for direction,target in DIRECTIONS.items():
        for c in CLASSES:
            r=lookup[direction,c,"consensus_fn_rate"]
            recall=lookup[direction,c,"mean_recall_across_3_seeds"]
            n=int(r["n_gt_objects"]);m=int(r["n_images_with_class"])
            require(n==support[target,"test",c] and 0<m<=n,"denominator drift")
            require(int(recall["n_gt_objects"])==n and int(recall["n_images_with_class"])==m,"metric denominator disagreement")
            for z in (r,recall):
                require(z["bootstrap_unit"]=="image" and int(z["bootstrap_reps"])==10000,"archived bootstrap protocol drift")
                archived.append(dict(direction=direction,category=c,metric=z["metric"],estimate=float(z["point_estimate"]),archived_ci_low=float(z["ci95_low"]),archived_ci_high=float(z["ci95_high"]),degenerate=float(z["ci95_low"])==float(z["ci95_high"]),recomputed=False))
            k=round(float(r["point_estimate"])*n)
            require(0<=k<=n and abs(k/n-float(r["point_estimate"]))<1e-12,"noninteger consensus count")
            d=n-k
            # A detected object is one found by at least one of the three fixed models.
            # Each non-complete-failure image must contain >=1 such object.
            # Without per-image allocation, the complete-failure image count
            # is partially identified between the following inclusive bounds.
            qlo=max(0,m-d);qhi=m-int(d>0)
            lo=cp(m,qlo)[0];hi=cp(m,qhi)[1]
            rows.append(dict(direction=direction,category=c,gt_objects=n,positive_images=m,consensus_missed_objects=k,objects_found_by_any_seed=d,
              complete_failure_images_min=qlo,complete_failure_images_max=qhi,
              observed_image_rate_min=qlo/m,observed_image_rate_max=qhi/m,
              image_cp95_envelope_low=lo,image_cp95_envelope_high=hi,
              endpoint_identified=(qlo==qhi),assumptions="iid exchangeable class-positive images; conditional on three fixed models"))
            if d==0:
                require(float(recall["point_estimate"])==0,"zero boundary discordance")
                boundary.append(dict(direction=direction,category=c,positive_images=m,complete_failure_images=m,
                    observed_image_rate=1.,cp95_low=lo,cp95_high=hi,
                    object_recall_population_ci="NOT_IDENTIFIED_FROM_AGGREGATES"))
    require(len(boundary)==2 and {r["positive_images"] for r in boundary}=={5,15},"boundary count drift")
    a.out.mkdir(parents=True,exist_ok=False)
    write_csv(a.out/"archived_bootstrap_audit.csv",archived)
    write_csv(a.out/"image_complete_failure_bounds.csv",rows)
    write_csv(a.out/"zero_boundary_exact_ci.csv",boundary)
    report=dict(status="PASS_STAGE12C_AGGREGATE_ANALYSIS_ONLY",tests_passed=True,rows=len(rows),boundary_rows=len(boundary),
        original_predictions_regenerated=False,archived_bootstrap_recomputed=False,
        image_level_endpoint="all GT objects of class missed by all three fixed models in a class-positive image",
        interval="two-sided pointwise 95% Clopper-Pearson; envelope over feasible image counts",
        site_level_dependence_resolved=False,object_level_boundary_ci_estimated=False,map_gap_ci_estimated=False,
        seed_population_uncertainty_estimated=False)
    (a.out/"stage12c_status.json").write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2));print(json.dumps(rows,indent=2))
if __name__=="__main__":main()
