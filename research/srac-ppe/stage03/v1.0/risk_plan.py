"""SRAC-PPE v1.0 statistical reference. No image access or field validation.
All counts refer to one independently sampled index worker per group.
The CLI computes design operating characteristics only, without reading data.
"""
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from numbers import Integral, Real
import json
import numpy as np
from scipy.stats import beta, binom

CFG = json.loads(Path(__file__).with_name("design.json").read_text(encoding="utf-8"))
GRID = tuple(CFG["clear_grid"])
FC, UC = CFG["limits"]["FC"], CFG["limits"]["UC"]
ALERT = CFG["alert"]
DELTA = CFG["family_error"]
TAIL_C, TAIL_T = DELTA/(2*len(GRID)), DELTA/2
OUTCOMES = ("CLEAR", "ALERT", "REVIEW", "UNDETECTED", "NOT_REQUIRED")
BAD = {"CLEAR", "UNDETECTED", "NOT_REQUIRED"}

def nat(a):
    if isinstance(a, bool) or not isinstance(a, Integral) or a < 0:
        raise ValueError("need a nonnegative integer")
    return int(a)

def probability(a):
    if isinstance(a, bool) or not isinstance(a, Real) or not isfinite(a) or not 0 <= a <= 1:
        raise ValueError("need a finite probability")
    return float(a)

def upper(k, n, tail):
    k, n = nat(k), nat(n)
    if k > n or not 0 < probability(tail) < 1:
        raise ValueError("count or tail out of range")
    if not n:
        return None
    return 1.0 if k == n else float(beta.isf(tail, k+1, n-k))

def interval(k, n, alpha=.05):
    k, n = nat(k), nat(n)
    if k > n or not 0 < probability(alpha) < 1:
        raise ValueError("invalid denominator or alpha")
    if not n:
        return None
    return [1-upper(n-k, n, alpha/2), upper(k, n, alpha/2)]

def min_n(k, risk, tail):
    lo = nat(k)
    if not 0 < probability(risk) < 1:
        raise ValueError("interior risk required")
    hi = lo+1
    while upper(k, hi, tail) > risk:
        hi *= 2
        if hi > 10000000:
            raise ValueError("design out of range")
    while hi-lo > 1:
        mid = (lo+hi)//2
        if upper(k, mid, tail) <= risk:
            hi = mid
        else:
            lo = mid
    return hi

def limit(n, risk, tail):
    """Largest passing count. -1 means even zero errors fail."""
    n = nat(n)
    lo, hi = -1, n
    while hi-lo > 1:
        mid = (lo+hi)//2
        if upper(mid, n, tail) <= risk:
            lo = mid
        else:
            hi = mid
    return lo

def joint(n, tail, f, u):
    """Probability a single fixed policy clears both statistical limits.
    Nested Bernoulli errors. Excludes review, utility, selection and data gates.
    """
    if not 0 <= probability(f) <= probability(u) <= 1:
        raise ValueError("FC must be a subset of UC")
    a, b = limit(n, FC, tail), limit(n, UC, tail)
    if min(a,b) < 0 or f == 1:
        return 0.0
    j = np.arange(min(a, b)+1)
    ans = binom.pmf(j, n, f) @ binom.cdf(b-j, n-j, (u-f)/(1-f))
    return float(np.clip(ans, 0, 1))

@dataclass(frozen=True)
class Signal:
    """Inputs of a detected proposal only. GT is excluded by design."""
    policy: str
    source: str
    evidence: bool
    score: float | None

def route(x, t):
    if not isinstance(x, Signal) or (t is not None and t not in GRID):
        raise ValueError("invalid runtime signal or SRAC threshold")
    if x.policy not in ("UNKNOWN", "REQUIRED", "NOT_REQUIRED") or type(x.evidence) is not bool:
        raise ValueError("invalid policy or gate")
    if x.score is not None:
        probability(x.score)
    if x.policy=="UNKNOWN" or not isinstance(x.source,str) or x.source.strip().lower() in (
            "", "?", "unknown", "n/a", "none", "nan", "null"):
        return "REVIEW"
    if x.policy=="NOT_REQUIRED":
        return "NOT_REQUIRED"
    if not x.evidence or x.score is None:
        return "REVIEW"
    p = probability(x.score)
    if p >= ALERT:
        return "ALERT"
    if t is not None and p <= t:
        return "CLEAR"
    return "REVIEW"

def offline(x, t):
    """None denotes no matched proposal. Never issue UNDETECTED at runtime."""
    return "UNDETECTED" if x is None else route(x,t)

def count(events):
    events = list(events)
    if any(e not in OUTCOMES for e in events):
        raise ValueError("unknown event")
    return events.count("CLEAR"), sum(e in BAD for e in events), len(events)

def bounds(events, tail):
    f, u, n = count(events)
    uf, uu = upper(f,n,tail), upper(u,n,tail)
    return dict(n=n, k_fc=f, k_uc=u, upper_fc=uf, upper_uc=uu,
                meets_bounds=bool(n and uf <= FC and uu <= UC))

def sequence_p(events):
    f,u,n = count(events)
    if not n:
        return 1.
    return float(max(binom.cdf(f,n,FC), binom.cdf(u,n,UC)))

def paired_p(srac, baseline):
    """One-sided exact conditional McNemar test for lower SRAC loss."""
    s,b = list(srac),list(baseline)
    if len(s)!=len(b) or any(type(x) is not bool for x in s+b):
        raise ValueError("supply equal-length, aligned Boolean pairs")
    a = sum(i and not j for i,j in zip(s,b))
    c = sum(j and not i for i,j in zip(s,b))
    ci = None
    if s:
        left, right = interval(a,len(s),.025), interval(c,len(s),.025)
        ci = [left[0]-right[1], left[1]-right[0]]
    return dict(srac_only=a, other_only=c, interval=ci, difference=(a-c)/len(s) if s else None,
                p=float(binom.cdf(a, a+c, .5)) if a+c else 1.)

def holm(values):
    ps = [probability(p) for p in values]
    out = [1.]*len(ps)
    prev = 0.
    for j,i in enumerate(sorted(range(len(ps)),key=ps.__getitem__)):
        prev = min(1.,max(prev,(len(ps)-j)*ps[i]))
        out[i] = prev
    return out

def design_report():
    res = {"scope":"Planning only. Fixed policy and hypothetical rates. No field observations.",
           "tails":{"C":TAIL_C,"T":TAIL_T},
           "minima_by_observed_errors":{}, "fixed_policy_examples":[]}
    for k in [0,1,2,3,5,10]:
        res["minima_by_observed_errors"][str(k)] = {
            label:[min_n(k,a,tail) for a in (FC,UC)] for label,tail in (("C",TAIL_C),("T",TAIL_T))}
    for split,tail,ns in (("C",TAIL_C,[115,159,300,400]), ("T",TAIL_T,[200,250,300])):
        for n in ns:
            res["fixed_policy_examples"].append(dict(split=split,n=n,fc_max=limit(n,FC,tail),
                uc_max=limit(n,UC,tail),joint_pass=[dict(true_fc=f,true_uc=u,
                probability=round(joint(n,tail,f,u),8)) for f,u in [(.01,.075),(.02,.10),(.03,.12)]]))
    return res

if __name__ == "__main__":
    print(json.dumps(design_report(), indent=2, allow_nan=False))
