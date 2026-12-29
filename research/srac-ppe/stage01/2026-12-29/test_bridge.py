"""Synthetic software checks. No real images, worker records or performance estimates."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

import policy_bridge as pb
from verify_provenance import read_zip


def person(**edits):
    rules = [{"rule": "REQUIRED", "source": "S1", "from": "2001-01-01T00:00:00Z", "to": "OPEN"}]
    return dict(dict(proposal="P", person_conf=.75, gear="Hard Hat", gear_conf=.9,
                     score=.1, evidence=True, policies=rules), **edits)


def frame(*people, image="A"):
    return dict(image=image, model=pb.CFG["model"], status="OK", classes=sorted(pb.NAMES),
                confidence=.25, overlap=.50, utc="2002-01-01T00:00:00Z", people=list(people))


def ref(image="A", state="violation", matched="P"):
    return dict(group="G" + image, image=image, state=state, matched=matched)


def act(p, m="B4", t=.1):
    return pb.runtime(frame(p), m, t)["decisions"][0]["decision"]


class GuardTests(unittest.TestCase):
    def test_active_set(self):
        self.assertEqual(len(pb.NAMES), 17)
        self.assertNotIn("objects", pb.NAMES)
        self.assertEqual(sum(pb.META["source_counts"].values()), 16520)

    def test_tampered_archive(self):
        with tempfile.TemporaryDirectory() as d:
            record = pb.META["evidence"][0]
            (Path(d) / (str(record["artifact"]) + ".zip")).write_bytes(b"x"*record["size_bytes"])
            self.assertRaisesRegex(ValueError, "integrity", read_zip, Path(d), record)

    def test_bad_metadata(self):
        for key, value in [("model_id", "other"), ("training_bytes_verified", True),
                           ("hosted_class_ids_verified", True), ("production_authorized", True)]:
            self.assertRaises(ValueError, pb.metadata, dict(pb.META, **{key: value}), pb.rp.CFG)

    def test_version_and_names(self):
        for key, val in [("model", "other/2"), ("classes", sorted(pb.NAMES)[:9]),
                         ("classes", sorted(pb.NAMES)[:-1]+["objects"]),
                         ("confidence", .249), ("overlap", .51), ("status", "FAILED")]:
            self.assertRaises(ValueError, pb.runtime, dict(frame(), **{key: val}), "B4", .10)

    def test_runtime_rejects_gt(self):
        self.assertRaises(ValueError, pb.runtime, dict(frame(), state="violation"), "B0")
        self.assertRaises(ValueError, pb.runtime, frame(person(worker_gt_id="W")), "B0")
        p = person()
        p["policies"][0]["gt_required"] = False
        self.assertRaises(ValueError, act, p)

    def test_raw_methods(self):
        self.assertEqual(act(person(score=None), "B0", None), "CLEAR")
        self.assertEqual(act(person(gear="No Hard Hat", gear_conf=.8), "B1", None), "ALERT")
        self.assertEqual(act(person(gear_conf=.79), "B1", None), "REVIEW")
        self.assertEqual(act(person(), "B3", .75), "CLEAR")
        self.assertEqual(act(person(), "B3", .76), "REVIEW")

    def test_scored_methods(self):
        self.assertEqual(act(person(score=.2), "B2", None), "CLEAR")
        for m in ("B4", "B5", "B6"):
            for s, expected in ((.1, "CLEAR"), (.1001, "REVIEW"), (.8, "ALERT"), (None, "REVIEW")):
                self.assertEqual(act(person(score=s), m), expected)
            self.assertEqual(act(person(score=0), m, None), "REVIEW")
            self.assertEqual(act(person(score=1), m, None), "ALERT")

    def test_bad_cutoff(self):
        for m, t in (("B0", .10), ("B3", .191), ("B3", None), ("B4", .17), ("X", .1)):
            self.assertRaises(ValueError, pb.runtime, frame(), m, t)

    def test_ambiguous_policies(self):
        r = person()["policies"][0]
        for rules in ([], [dict(r, source="?")], [dict(r, rule="UNKNOWN")], [dict(r, **{"from": None})],
                      [dict(r, to="2002-01-01T00:00:00Z")], [r, dict(r, rule="NOT_REQUIRED")]):
            for m, t in (("B0", None), ("B4", .1)):
                self.assertEqual(act(person(policies=rules), m, t), "REVIEW")

    def test_failure_to_observe(self):
        for m, t in (("B0", None), ("B1", None), ("B2", None), ("B3", .75),
                     ("B4", .1), ("B5", .1), ("B6", .1)):
            self.assertEqual(act(person(evidence=False, gear=None, gear_conf=None), m, t), "REVIEW")

    def test_inputs(self):
        for p in (person(score=float("nan")), person(score=True), person(person_conf=.24),
                  person(gear_conf=2), person(evidence=1), person(gear="No Helmet"), person(gear=None)):
            self.assertRaises(ValueError, act, p)
        self.assertRaises(ValueError, pb.runtime, frame(person(), person()), "B0")

    def test_empty_success_and_false_exemption(self):
        p = person()
        p["policies"][0]["rule"] = "NOT_REQUIRED"
        out = [pb.runtime(f, "B4", .1) for f in (frame(), frame(p, image="B"),
                                                frame(p, image="C"), frame(person(), image="D"))]
        d = pb.diagnostic(out, [ref("D"), ref("B"), ref("C", matched=None), ref(matched=None)])
        self.assertEqual((d["fc"], d["uc"], d["n_violations"]), (1, 4, 4))
        self.assertEqual(d["by_state"]["violation"]["UNDETECTED"], 2)
        self.assertEqual(d["by_state"]["violation"]["NOT_REQUIRED"], 1)
        self.assertEqual(d["known_state_policy_disagreements"], 1)

    def test_zero_denominator(self):
        d = pb.diagnostic([pb.runtime(frame(), "B0")], [ref(state="indeterminate", matched=None)])
        self.assertIsNone(d["coverage"])
        self.assertIsNone(d["review_rate"])
        self.assertEqual(d["n_indeterminate"], 1)

    def test_aligned_denominators(self):
        frames = [frame(person(), person(proposal="P2", policies=[])), frame(image="B"),
                  frame(person(), image="C")]
        refs = [ref(state="compliant"), ref("B", matched=None), ref("C", "indeterminate")]
        for m, t in (("B0", None), ("B3", .76), ("B4", .10)):
            d = pb.diagnostic([pb.runtime(f, m, t) for f in frames], refs)
            self.assertEqual((d["n_known_required"], d["n_indeterminate"], d["proposals"]), (2, 1, 3))
            self.assertEqual(d["coverage"], 0 if m == "B3" else .5)
            self.assertEqual(d["reviews"], 3 if m == "B3" else 1)

    def test_bad_joins(self):
        a = pb.runtime(frame(person()), "B0")
        b = pb.runtime(frame(person(), image="B"), "B0")
        for refs in ([ref(), ref()], [ref(), ref("C")], [ref(), dict(ref("B"), group="GA")],
                     [ref(), ref("B", matched="absent")], [ref(), ref("B", "ungraded")]):
            self.assertRaises(ValueError, pb.diagnostic, [a, b], refs)
        self.assertRaises(ValueError, pb.diagnostic, [a, dict(b, method="B1")], [ref(), ref("B")])
        bad = deepcopy(a)
        bad["decisions"][0]["decision"] = "UNDETECTED"
        self.assertRaises(ValueError, pb.diagnostic, [bad], [ref()])

    def test_json_round_trip(self):
        inputs = [frame(person()), frame(image="B")]
        outputs = json.loads(json.dumps([pb.runtime(f, "B4", .1) for f in inputs], allow_nan=False))
        d = pb.diagnostic(outputs, [ref(), ref("B", matched=None)])
        self.assertEqual((d["fc"], d["uc"], d["coverage"]), (1, 2, .5))


class IntegrationTests(unittest.TestCase):
    """Exercise full numerical sizes on constructed rows with no target release."""
    def sample(self, split, bad=False):
        import selection
        n = pb.rp.CFG["risk_positive_n"][split]
        prefix, positive, frames, refs = [], [], [], []
        for j in range(n):
            code = split + str(j)
            score = .09 if j < n//2 else .95
            state = "compliant" if j < n//2 else "violation"
            frames.append(frame(person(score=score), image=code))
            refs.append(ref(code, state=state, matched=None if bad else "P"))
            signal = pb.rp.Signal("REQUIRED", "S1", True, score)
            prefix.append(selection.Utility("G"+code, state, None if bad else 0, (signal,)))
            if state == "violation":
                positive.append(("G"+code, None if bad else signal))
        for j in range(n//2):
            positive.append(("laterPositive" + split + str(j), None if bad else
                             pb.rp.Signal("REQUIRED", "S1", True, .95)))
        return positive, prefix, frames, refs

    def test_rules_and_reference(self):
        import selection
        c, prefix, _, _ = self.sample("C")
        lock = selection.screen(c, prefix)
        self.assertEqual(lock["threshold"], .1)
        for split in ("C", "T"):
            v, u, frames, refs = self.sample(split)
            cut = lock["threshold"]
            a = pb.diagnostic([pb.runtime(f, "B4", cut) for f in frames], refs)
            b = selection.utility(u, cut)
            for k in ("proposals", "reviews", "coverage", "review_rate"):
                self.assertEqual(a[k], b[k])
            if split == "T":
                self.assertTrue(selection.confirm(v, u, cut)["passes_numeric_checks"])

    def test_no_feasible_clearance(self):
        import selection
        c, prefix, _, _ = self.sample("C", bad=True)
        lock = selection.screen(c, prefix)
        self.assertIsNone(lock["threshold"])
        self.assertEqual(act(person(score=.01), "B4", lock["threshold"]), "REVIEW")
        self.assertEqual(act(person(score=.96), "B4", lock["threshold"]), "ALERT")


if __name__ == "__main__":
    unittest.main()
