"""Reference split, sample-yield and SRAC selection rules. No model execution.
Inputs must be pre-audited. The module cannot establish group independence,
site authority, grade a match or validate reference labels.
"""
from hashlib import sha256
from math import isclose
from dataclasses import dataclass
from scipy.stats import binom
from risk_plan import (CFG, GRID, TAIL_C, TAIL_T, DELTA, FC, Signal, probability,
                       nat, offline, route, bounds, sequence_p, count)

def rank(domain, *ids):
    """Values are immutable ASCII tokens without the separator. Keys are public."""
    if not all(isinstance(s,str) and s.isascii() and s.strip()==s and s and "|" not in s
               and s.lower() not in ("?", "null","n/a","none","unknown","nan") for s in (domain,*ids)):
        raise ValueError("invalid token")
    return sha256("|".join((CFG["seed"],domain,*ids)).encode("ascii")).hexdigest()

def order(ids, domain, *parents):
    ids = list(ids)
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("empty or duplicate sampling IDs")
    return sorted(ids, key=lambda i:(rank(domain,*parents,i),i))

def partition(groups):
    ids = order(groups,"split")
    f, b = CFG["fit_groups"], CFG["block"]
    if len(ids) < f:
        raise ValueError("insufficient groups for F")
    parts = {"F": ids[:f], "C":[], "T":[], "reserve":[]}
    active = (len(ids)-f)//len(b)*len(b)
    for j,g in enumerate(ids[f:]):
        parts[b[j%len(b)] if j<active else "reserve"].append(g)
    return parts

def index_pair(group, workers_by_frame):
    """Each key is a blind, eligible frame with a complete non-empty worker list."""
    frame = order(workers_by_frame.keys(),"frame",group)[0]
    worker = order(workers_by_frame[frame],"worker",group,frame)[0]
    return frame,worker

def enough_prob(blocks,q):
    if not 0 < probability(q) <= 1:
        raise ValueError("positive index yield required")
    m = nat(blocks)
    return float(binom.sf(CFG["risk_positive_n"]["C"]-1, CFG["block"].count("C")*m, q)
                 * binom.sf(CFG["risk_positive_n"]["T"]-1, CFG["block"].count("T")*m, q))

def groups_for_yield(q, goal=.90):
    if not 0 < probability(goal) < 1:
        raise ValueError("interior probability required")
    lo,hi = 0,1
    while enough_prob(hi,q) < goal:
        hi *= 2
        if hi>100000000:
            raise ValueError("too many groups for this calculation")
    while hi-lo>1:
        mid=(lo+hi)//2
        if enough_prob(mid,q)>=goal:
            hi=mid
        else:
            lo=mid
    return CFG["fit_groups"]+len(CFG["block"])*hi

@dataclass(frozen=True)
class Utility:
    group: str
    state: str
    # zero-based matched proposal position in this frame. None is a miss.
    matched: int | None
    proposals: tuple[Signal,...]

def utility(rows,t):
    proposed, review, clear, known, unresolved = 0,0,0,0,0
    for row in rows:
        if row.state not in ("violation","compliant","not_required","indeterminate"):
            raise ValueError("unknown index state")
        acts = [route(s,t) for s in row.proposals]
        proposed += len(acts)
        review += acts.count("REVIEW")
        if row.matched is not None and nat(row.matched) >= len(acts):
            raise ValueError("invalid match")
        if row.state in ("violation","compliant"):
            known += 1
            clear += int(row.matched is not None and acts[row.matched]=="CLEAR")
        unresolved += int(row.state=="indeterminate")
    return dict(proposals=proposed,reviews=review,known=known,clears=clear,
                review_rate=review/proposed if proposed else None,
                coverage=clear/known if known else None,
                unresolved=unresolved/len(rows) if rows else None)

def _inputs(split, positives, prefix):
    """Positives are ordered (group ID, matched Signal or None) pairs."""
    if len(positives) != CFG["risk_positive_n"][split] or len(prefix)!=CFG["utility_prefix_groups"][split]:
        raise ValueError("fixed design support not met")
    ids = [g for g,_ in positives]
    expected = [u.group for u in prefix if u.state=="violation"]
    if len(set(ids))!=len(ids) or len({u.group for u in prefix})!=len(prefix):
        raise ValueError("duplicate group")
    if ids[:len(expected)]!=expected:
        raise ValueError("prefix positives do not match ordered group sample")
    by_group=dict(positives)
    for g in ids:
        rank("split",g)
    for u in prefix:
        rank("split",u.group)
        if u.group in by_group:
            if u.matched is not None and nat(u.matched)>=len(u.proposals):
                raise ValueError("invalid match")
            signal = None if u.matched is None else u.proposals[nat(u.matched)]
            if u.state!="violation" or by_group[u.group] != signal:
                raise ValueError("risk and utility inputs disagree")

def screen(positives,prefix):
    """Statistical and operational screen only. External provenance gates still apply."""
    _inputs("C", positives, prefix)
    records=[]
    for t in GRID:
        b = bounds([offline(x,t) for _,x in positives], TAIL_C)
        v = utility(prefix,t)
        eligible = (b["meets_bounds"] and v["clears"]>0 and v["review_rate"] is not None
                    and v["review_rate"]<=CFG["review_cap"]
                    and v["unresolved"]<=CFG["max_unresolved_index_fraction"])
        records.append(dict(t=t, eligible=eligible, **b, **v))
    best = min((r for r in records if r["eligible"]),
               key=lambda r:(-r["clears"],r["reviews"],r["t"]), default=None)
    return {"status":"CANDIDATE" if best else "NO FEASIBLE THRESHOLD",
            "threshold":best["t"] if best else None,"grid":records}

def confirm(positives,prefix,t):
    """Run only with an independently locked policy. No threshold search."""
    if t not in GRID:
        raise ValueError("missing or invalid lock")
    _inputs("T", positives, prefix)
    b = bounds([offline(x,t) for _,x in positives], TAIL_T)
    v = utility(prefix,t)
    return dict(t=t, **b, **v, passes_numeric_checks=bool(
        b["meets_bounds"] and v["clears"] and v["review_rate"] is not None
        and v["review_rate"]<=CFG["review_cap"]
        and v["unresolved"]<=CFG["max_unresolved_index_fraction"]))

def test_metrics(positives,prefix,t,*,representative=False,complete=False):
    """Offline numerical summaries only. AC requires both audit assertions.
    Require the pre-locked T policy and all 300 positives and prefix workers.
    """
    if type(representative) is not bool or type(complete) is not bool:
        raise ValueError("audit assertions must be Boolean")
    report = confirm(positives,prefix,t)
    act=[offline(x,t) for _,x in positives]
    events=[(u.state, offline(None if u.matched is None else u.proposals[u.matched],t))
            for u in prefix]
    cleared=[g for g,d in events if d=="CLEAR"]
    compliant=[d for g,d in events if g=="compliant"]
    ac_ok=representative and complete and cleared and "indeterminate" not in cleared
    report.update(
        violation_alerts=act.count("ALERT"), violation_reviews=act.count("REVIEW"),
        violation_recall=act.count("ALERT")/len(act),
        missed_violations=act.count("UNDETECTED"), false_exemptions=act.count("NOT_REQUIRED"),
        missed_index=sum(d=="UNDETECTED" for _,d in events),index_workers=len(prefix),
        false_alerts=compliant.count("ALERT"),compliant=len(compliant),
        all_prefix_clear=len(cleared),
        unresolved_clear=cleared.count("indeterminate"),
        prefix_clear_violations=cleared.count("violation"),
        ac=cleared.count("violation")/len(cleared) if ac_ok else None)
    return report

def reference_thresholds(positive_signals):
    """Native comparators only. No borrowing SRAC's risk guarantee."""
    signals=list(positive_signals)
    if len(signals)!=CFG["risk_positive_n"]["C"]:
        raise ValueError("incomplete C quota")
    ltt,crc,running=None,None,True
    for t in GRID:
        ev=[offline(s,t) for s in signals]
        running = running and sequence_p(ev)<=DELTA
        if running:
            ltt=t
        f,_,n=count(ev)
        if n and (f+1)/(n+1)<=FC:
            crc=t
    return {"B5_fixed_sequence":ltt,"B6_FC_only":crc}

def match_budget(srac_rate, candidates):
    """(cutoff, C review fraction) pairs in one baseline family."""
    cap = CFG["review_cap"]
    if srac_rate is None or probability(srac_rate)>cap:
        return None
    valid=[]
    for cut,rate in candidates:
        if rate is None or probability(rate)>cap:
            continue
        gap=abs(rate-srac_rate)
        if gap<=CFG["match_tolerance"] or isclose(gap,CFG["match_tolerance"],rel_tol=0,abs_tol=1e-14):
            valid.append((round(gap,14),rate,cut))
    return min(valid)[2] if valid else None

if __name__=="__main__":
    print("Planning only. Hypothetical index yield, minimum groups for >=90% joint quota probability")
    for q in [.01,.025,.05,.10,.20,.30,.50]:
        print(f"{q:.3f},{groups_for_yield(q)}")
