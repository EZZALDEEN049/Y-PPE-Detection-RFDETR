"""Boundary tests and entirely synthetic fixtures. No target performance data."""
import json
from pathlib import Path
from unittest import TestCase, main
from math import comb
from scipy.stats import binom
from risk_plan import (CFG, GRID, TAIL_C, TAIL_T, FC, UC, min_n, upper, interval,
                       joint, limit, route, Signal, offline, count, paired_p,
                       holm, bounds, design_report, sequence_p)
from selection import (groups_for_yield, enough_prob, partition, index_pair, rank,
                       screen, confirm, Utility, utility, reference_thresholds,
                       match_budget, test_metrics as metrics)

def sig(score=.1,policy="REQUIRED",ev=True,source="rule"):
    return Signal(policy,source,ev,score)

def data(n=400, misses=0, fc=0):
    xs=[None]*misses + [sig(.01)]*fc + [sig(.95)]*(n-misses-fc)
    pos=[(f"v{i}",x) for i,x in enumerate(xs)]
    # An independent prefix with no violations is an edge case for testing only.
    prefix=[Utility(f"c{i}","compliant",0,(sig(.10),)) for i in range(n)]
    return pos,prefix

class Mathematics(TestCase):
    def test_exact_minima_both_sides(self):
        expected=[[115,37,72,23],[159,51,110,35],[196,63,142,46],
                  [231,74,173,56],[296,95,230,75],[443,144,364,119]]
        for k,row in zip([0,1,2,3,5,10],expected):
            for (d,r),n in zip([(d,r) for d in (TAIL_C,TAIL_T) for r in (FC,UC)],row):
                self.assertEqual(min_n(k,r,d),n)
                self.assertLessEqual(binom.cdf(k,n,r),d)
                self.assertGreater(binom.cdf(k,n-1,r),d)
    def test_empty_all_and_ranges(self):
        self.assertIsNone(upper(0,0,TAIL_C))
        self.assertIsNone(interval(0,0))
        self.assertFalse(bounds([],TAIL_T)["meets_bounds"])
        self.assertEqual(upper(8,8,.025),1)
        self.assertEqual(interval(0,10)[0],0)
        for x in [(-1,1),(2,1),(True,10),(.1,2)]:
            with self.assertRaises(ValueError): upper(*x,TAIL_C)
    def test_fixed_cutoffs(self):
        for n,d,f,u in [(400,TAIL_C,8,40),(300,TAIL_T,7,32)]:
            self.assertEqual((limit(n,FC,d),limit(n,UC,d)),(f,u))
            for r,k in [(FC,f),(UC,u)]:
                self.assertLessEqual(upper(k,n,d),r)
                self.assertGreater(upper(k+1,n,d),r)
    def test_joint_against_direct_multinomial(self):
        for n,t in [(400,TAIL_C),(300,TAIL_T)]:
            for f,u in [(.01,.075),(.02,.10),(.03,.12)]:
                exact=sum(comb(n,i)*comb(n-i,j)*f**i*(u-f)**j*(1-u)**(n-i-j)
                          for i in range(limit(n,FC,t)+1) for j in range(limit(n,UC,t)-i+1))
                self.assertAlmostEqual(exact,joint(n,t,f,u),places=11)
        self.assertEqual(joint(100,TAIL_C,0.,0.),0.)
        with self.assertRaises(ValueError): joint(400,TAIL_C,.20,.05)
    def test_planning_artifact(self):
        self.assertEqual(design_report(),json.loads(Path(__file__).with_name("planning.json").read_text()))
    def test_paired_direction_and_holm(self):
        self.assertEqual(paired_p([False]*5,[True]*5)["p"],1/32)
        self.assertEqual(paired_p([True]*5,[False]*5)["p"],1)
        self.assertEqual(paired_p([False],[False])["p"],1)
        self.assertEqual(holm([.03,.01]),[.03,.02])
        self.assertEqual(holm([.04,.03]),[.06,.06])
        with self.assertRaises(ValueError): paired_p([False],[])
    def test_yield_blocks(self):
        for q,n in [(.01,76751),(.05,15725),(.1,8095),(.2,4280),(.5,1991)]:
            k=(n-500)//7
            self.assertEqual(groups_for_yield(q),n)
            self.assertGreaterEqual(enough_prob(k,q),.90)
            self.assertLess(enough_prob(k-1,q),.90)

class Protocol(TestCase):
    def test_split_and_reserve(self):
        g=[f"g{i}" for i in range(1203)]
        p=partition(g)
        self.assertEqual(p,partition(reversed(g)))
        self.assertEqual([len(v) for v in p.values()],[500,400,300,3])
        self.assertEqual(set(g),set(sum(p.values(),[])))
        with self.assertRaises(ValueError): partition(g+[g[0]])
        with self.assertRaises(ValueError): rank("frame","unknown")
    def test_selection_blind_to_order(self):
        self.assertEqual(index_pair("g",{"i":["A","B"],"j":["Z"]}),
                         index_pair("g",{"j":["Z"],"i":["B","A"]}))
    def test_no_runtime_gt_or_missing_as_exemption(self):
        with self.assertRaises(TypeError): Signal("REQUIRED","A",True,.2,gt_state="violation")
        self.assertEqual(offline(None,.10),"UNDETECTED")
        self.assertEqual(route(sig(policy="NOT_REQUIRED"),.10),"NOT_REQUIRED")
        self.assertEqual(count(["CLEAR","NOT_REQUIRED","UNDETECTED","REVIEW","ALERT"]),(1,3,5))
    def test_fail_safe(self):
        for x in (sig(None),sig(source=""),sig(policy="UNKNOWN"),sig(ev=False)):
            self.assertEqual(route(x,.1),"REVIEW")
        self.assertEqual(route(sig(.1),None),"REVIEW")
        self.assertEqual(route(sig(.8),None),"ALERT")
        self.assertEqual(route(sig(.1),.1),"CLEAR")
        with self.assertRaises(ValueError): route(sig(float("nan")),.10)
        with self.assertRaises(ValueError): route(sig(),.99)
    def test_coverage_and_duplicates(self):
        rows=[Utility("g1","compliant",0,(sig(),sig(None))),
              Utility("g2","indeterminate",0,(sig(),)),Utility("g3","violation",None,())]
        v=utility(rows,.1)
        self.assertEqual(v["coverage"],.5)
        self.assertEqual(v["review_rate"],1/3)
        self.assertIsNone(utility(rows[1:2],.1)["coverage"])
    def test_selection_and_tie(self):
        p,r=data(misses=32,fc=8)
        self.assertEqual(screen(p,r)["threshold"],.10)
        self.assertEqual(len(screen(p,r)["grid"]),9)
    def test_infeasible_fc_uc_or_support(self):
        for m,f in [(0,9),(41,0),(33,8)]:
            self.assertIsNone(screen(*data(misses=m,fc=f))["threshold"])
        with self.assertRaises(ValueError): screen(*data(399))
    def test_empty_utility_and_preserved_fallback(self):
        p,r=data()
        r=[Utility(z.group,"compliant",None,()) for z in r]
        self.assertEqual(screen(p,r)["status"],"NO FEASIBLE THRESHOLD")
    def test_duplicate_units_or_bad_join(self):
        p,r=data()
        with self.assertRaises(ValueError): screen(p[:-1]+[p[0]],r)
        with self.assertRaises(ValueError): screen(p,[Utility("v0","violation",0,(sig(),))]+r[1:])
        r[0]=Utility("v0","violation",0,(p[0][1],))
        self.assertIsNotNone(screen(p,r)["threshold"])
    def test_locked_test(self):
        self.assertTrue(confirm(*data(300,25,7),.10)["passes_numeric_checks"])
        self.assertFalse(confirm(*data(300,26,7),.10)["passes_numeric_checks"])
        with self.assertRaises(ValueError): confirm(*data(300),None)
    def test_calibration_review_and_quality(self):
        p,r=data()
        for i in range(81):
            r[i]=Utility(f"c{i}","compliant",0,(sig(None),))
        self.assertIsNone(screen(p,r)["threshold"])
        p,r=data()
        for i in range(41):
            r[i]=Utility(f"c{i}","indeterminate",0,(sig(),))
        self.assertIsNone(screen(p,r)["threshold"])
    def test_reference_families(self):
        r=reference_thresholds([sig(.10)]*400)
        self.assertEqual(tuple(r.values()),(.05,.05))
        r=reference_thresholds([None]*400)
        self.assertEqual(tuple(r.values()),(None,.60))
        self.assertEqual(sequence_p([]),1.)
    def test_ac_and_exemptions(self):
        p,r=data(300,1,1)
        p[2]=("v2",sig(policy="NOT_REQUIRED"))
        r[:3]=[Utility("v0","violation",None,()),Utility("v1","violation",0,(p[1][1],)),
               Utility("v2","violation",0,(p[2][1],))]
        self.assertIsNone(metrics(p,r,.1)["ac"])
        v=metrics(p,r,.1,representative=True,complete=True)
        self.assertEqual(v["k_uc"],3)
        self.assertEqual(v["violation_alerts"]+v["violation_reviews"]+v["k_uc"],300)
        self.assertEqual((v["missed_index"],v["false_exemptions"]),(1,1))
        self.assertEqual(v["ac"],1/298)
        r[3]=Utility("c3","indeterminate",0,(sig(.01),))
        self.assertIsNone(metrics(p,r,.1,representative=True,complete=True)["ac"])
    def test_ac_if_no_clear_or_no_inventory(self):
        p,r=data(300)
        self.assertIsNone(metrics(p,r,.02,representative=True,complete=True)["ac"])
        self.assertIsNone(metrics(p,r,.10,representative=True,complete=False)["ac"])
        with self.assertRaises(ValueError): metrics(p,r,.1,complete="false")
    def test_paired_interval_and_bad_scores(self):
        ci=paired_p([False]*10,[True]*10)["interval"]
        self.assertEqual(ci[0],-1.)
        self.assertLess(ci[1],0.)
        self.assertIsNone(paired_p([],[])["interval"])
        with self.assertRaises(ValueError): route(sig(1.02,"NOT_REQUIRED"),.10)
        with self.assertRaises(ValueError): reference_thresholds([])
    def test_match(self):
        self.assertEqual(match_budget(.15,[(.25,.17),(.20,.13)]),.20)
        self.assertIsNone(match_budget(.20,[(.01,.21),(.10,.16)]))
        self.assertIsNone(match_budget(None,[(.02,.01)]))

if __name__=="__main__": main()
