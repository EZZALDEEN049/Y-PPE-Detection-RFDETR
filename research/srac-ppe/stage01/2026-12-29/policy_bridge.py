"""Research integration of the registered decision rules, given normalized proposals.

No image processing, fitting, label access at runtime or authorization to deploy.
The diagnostic join is separate from the confirmatory quota and prefix analysis.
"""
import hashlib
import json
from datetime import datetime, timezone
from decimal import Decimal
import sys

from verify_provenance import DESIGN, HERE, metadata, require

for name, digest in {
    "design.json": "cc83e8493359fab872a385a1f4d116229a52e8e581c6a4d2386e25ec5c408f31",
    "risk_plan.py": "b5811d78bccf2554646e5b82c336e0ba6f62919d9a3c685b62d2759c7951725f",
}.items():
    require(hashlib.sha256((DESIGN.parent / name).read_bytes()).hexdigest() == digest,
            "unexpected registered dependency")
sys.path.insert(0, str(DESIGN.parent))
import risk_plan as rp  # noqa: E402
require(rp.__file__ and DESIGN.with_name("risk_plan.py").samefile(rp.__file__), "wrong module")

META = json.loads((HERE / "provenance.json").read_text(encoding="utf-8"))
metadata(META, rp.CFG)
NAMES = frozenset(META["source_counts"])
CFG = rp.CFG["inference"]
STATES = ("violation", "compliant", "not_required", "indeterminate")
FIELDS = {"proposal", "person_conf", "gear", "gear_conf", "evidence", "score", "policies"}


def token(s):
    return (isinstance(s, str) and s.isascii() and s.isprintable() and s.strip() == s
            and "|" not in s and s.lower() not in ("", "?", "null", "na", "n/a", "nan", "none", "unknown"))


def exact(row, fields):
    require(type(row) is dict and set(row) == set(fields), "unexpected or missing fields")


def instant(s):
    require(type(s) is str and "T" in s and s.endswith("Z"), "UTC timestamp required")
    value = datetime.fromisoformat(s)
    require(value.tzinfo == timezone.utc, "invalid UTC time")
    return value


def policy(records, when):
    """Upstream must authenticate sources. OPEN means explicitly open-ended."""
    require(type(records) is list, "policy list")
    mandates, sources = set(), set()
    for r in records:
        exact(r, {"rule", "source", "from", "to"})
        require(r["rule"] in ("REQUIRED", "NOT_REQUIRED", "UNKNOWN"), "policy mandate")
        try:
            active = instant(r["from"]) <= when and (r["to"] == "OPEN" or when < instant(r["to"]))
        except (ValueError, TypeError, OverflowError):
            active = False
        if not active or not token(r["source"]) or r["rule"] == "UNKNOWN":
            return "UNKNOWN", ""
        mandates.add(r["rule"])
        sources.add(r["source"])
    if len(mandates) != 1:
        return "UNKNOWN", ""
    return next(iter(mandates)), "|".join(sorted(sources))


def rule(method, t):
    require(method in ("B0", "B1", "B2", "B3", "B4", "B5", "B6"), "unrecognized method")
    if method == "B3":
        require(t is not None and Decimal(str(rp.probability(t))) * 100 in range(101), "B3 cutoff")
    elif method in ("B4", "B5", "B6"):
        require(t is None or rp.probability(t) in rp.GRID, "grid")
    else:
        require(t is None, "fixed rule needs no cutoff")


def decide(p, when, method, t):
    exact(p, FIELDS)
    require(token(p["proposal"]) and type(p["evidence"]) is bool, "bad proposal")
    pc = rp.probability(p["person_conf"])
    require(pc >= CFG["confidence"], "low confidence person")
    if p["gear"] is None:
        require(not p["evidence"] and p["gear_conf"] is None, "missing equipment")
    else:
        require(p["gear"] in CFG["labels"][1:], "equipment class")
        gc = rp.probability(p["gear_conf"])
        require(gc >= CFG["confidence"], "low confidence equipment")
    if p["score"] is not None:
        rp.probability(p["score"])
    mandate, source = policy(p["policies"], when)
    signal = rp.Signal(mandate, source, p["evidence"], p["score"])
    if mandate != "REQUIRED" or not p["evidence"]:
        action = rp.route(signal, None)
    elif method in ("B0", "B1", "B3"):
        action = "CLEAR" if p["gear"] == "Hard Hat" else "ALERT"
        if (method == "B1" and gc < .80) or (method == "B3" and min(pc, gc) < t):
            action = "REVIEW"
    else:
        action = rp.route(signal, .20 if method == "B2" else t)
    return dict(proposal=p["proposal"], policy=mandate, decision=action)


def runtime(frame, method, t=None):
    """Input contains every person proposal in the frame. No GT join here."""
    exact(frame, {"image", "utc", "model", "classes", "confidence", "overlap", "status", "people"})
    rule(method, t)
    require(token(frame["image"]) and frame["status"] == "OK", "frame or inference failure")
    for k in ("model", "confidence", "overlap"):
        require(frame[k] == CFG[k], "configuration mismatch")
    labels = frame["classes"]
    require(type(labels) is list and len(labels) == len(NAMES) and set(labels) == NAMES,
            "native label set")
    when = instant(frame["utc"])
    require(type(frame["people"]) is list, "person list")
    items = [decide(p, when, method, t) for p in frame["people"]]
    require(len({p["proposal"] for p in items}) == len(items), "duplicate proposal")
    return dict(image=frame["image"], method=method, cutoff=t, decisions=items)


def diagnostic(outputs, references):
    """Offline only. One preselected index worker per group. No risk certification."""
    require(bool(outputs) and len(outputs) == len(references), "unpaired input")
    index, groups = {}, set()
    for ref in references:
        exact(ref, {"image", "group", "state", "matched"})
        require(token(ref["image"]) and token(ref["group"]) and ref["image"] not in index
                and ref["group"] not in groups, "duplicate or missing index")
        require(ref["state"] in STATES and (ref["matched"] is None or token(ref["matched"])),
                "invalid index")
        index[ref["image"]] = ref
        groups.add(ref["group"])
    signature = outputs[0]["method"], outputs[0]["cutoff"]
    rule(*signature)
    tally = {s: dict.fromkeys(rp.OUTCOMES, 0) for s in STATES}
    proposals = reviews = disagreements = 0
    for row in outputs:
        exact(row, {"image", "method", "cutoff", "decisions"})
        require((row["method"], row["cutoff"]) == signature and row["image"] in index,
                "mixed rule or mismatched image")
        ref = index.pop(row["image"])
        by_id = {}
        require(type(row["decisions"]) is list, "invalid output")
        for d in row["decisions"]:
            exact(d, {"proposal", "policy", "decision"})
            require(token(d["proposal"]) and d["proposal"] not in by_id, "bad proposal")
            allowed = {"UNKNOWN": ("REVIEW",), "NOT_REQUIRED": ("NOT_REQUIRED",),
                       "REQUIRED": ("CLEAR", "REVIEW", "ALERT")}
            require(d["decision"] in allowed.get(d["policy"], ()), "invalid runtime action")
            by_id[d["proposal"]] = d
            proposals += 1
            reviews += d["decision"] == "REVIEW"
        key, state = ref["matched"], ref["state"]
        action = "UNDETECTED"
        if key is not None:
            require(key in by_id, "broken assignment")
            record = by_id[key]
            action = record["decision"]
            if state != "indeterminate" and record["policy"] != "UNKNOWN":
                disagreements += (state == "not_required") != (record["policy"] == "NOT_REQUIRED")
        tally[state][action] += 1
    require(not index, "missing output")
    v = tally["violation"]
    f, u = v["CLEAR"], sum(v[a] for a in rp.BAD)
    n_v, n_c = sum(v.values()), sum(tally["compliant"].values())
    require(f <= u and u + v["REVIEW"] + v["ALERT"] == n_v, "accounting error")
    cleared = f + tally["compliant"]["CLEAR"]
    return dict(diagnostic_only=True, by_state=tally, n_violations=n_v, fc=f, uc=u,
                n_known_required=n_v + n_c, n_indeterminate=sum(tally["indeterminate"].values()),
                clear_known_required=cleared, proposals=proposals, reviews=reviews,
                coverage=cleared/(n_v+n_c) if n_v+n_c else None,
                review_rate=reviews/proposals if proposals else None,
                known_state_policy_disagreements=disagreements)
