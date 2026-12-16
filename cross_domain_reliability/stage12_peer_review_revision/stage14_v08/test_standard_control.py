"""Local dry checks only. All temporary run records in the tests are artificial."""
import ast
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import yaml

import standard_control as control


class TestProspectiveControl(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.out = Path(directory.name)
        self.run = self.out / control.ARM / "Y_YOLO_s17"
        self.folder = self.run / "train"
        (self.folder / "weights").mkdir(parents=True)
        (self.folder / "weights/last.pt").write_bytes(b"TEST ONLY - NOT A MODEL")
        self.config = dict(control.FIXED, seed=17, mosaic=1.0)
        self.fixture()

    def fixture(self, n=100):
        (self.folder / "args.yaml").write_text(yaml.safe_dump(self.config))
        with (self.folder / "results.csv").open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["epoch"])
            writer.writerows([[j] for j in range(1, n + 1)])

    def test_matrix(self):
        plan = control.plan()
        self.assertFalse(plan["training_started"])
        self.assertEqual(len(set(x["id"] for x in plan["cells"])), 6)
        self.assertEqual(sum(len(x["evaluate_later"]) for x in plan["cells"]), 12)
        self.assertEqual({x["seed"] for x in plan["cells"]}, {17, 42, 2026})

    def test_changes_against_stage5(self):
        source = Path(__file__).resolve().parents[2] / "stage5_in_domain_baselines/train_yolo11m_baseline.py"
        train = next(n for n in ast.walk(ast.parse(source.read_text())) if isinstance(n, ast.Call)
                     and isinstance(n.func, ast.Attribute) and n.func.attr == "train")
        fields = {arg.arg: arg.value for arg in train.keywords}
        self.assertEqual(set(fields) - set(control.FIXED) - {"data", "project", "seed"},
                         set(control.TRANSFORMS))
        self.assertFalse(set(control.TRANSFORMS) & set(control.FIXED))
        for name, value in control.FIXED.items():
            if name not in ("batch", "device", "workers"):
                self.assertEqual(ast.literal_eval(fields[name]), value, name)
        self.assertEqual((control.FIXED["batch"], control.FIXED["workers"]), (8, 2))
        for name in control.TRANSFORMS:
            self.assertFalse(ast.literal_eval(fields[name]))

    def test_preflight_refuses_missing_runtime(self):
        with patch.object(control.metadata, "version", side_effect=control.metadata.PackageNotFoundError):
            env = control.readiness(None)
            self.assertFalse(env["basic_requirements_met"])
            with self.assertRaises(ValueError):
                control.train_one(None, env)

    def test_short_run(self):
        self.fixture(n=99)
        with self.assertRaises(ValueError):
            control.audit_completion(self.run, 17)

    def test_unaugmented(self):
        self.config.update(mosaic=0.0)
        self.fixture()
        with self.assertRaises(ValueError):
            control.audit_completion(self.run, 17)

    def test_wrong_seed_or_missing_weight(self):
        with self.assertRaises(ValueError):
            control.audit_completion(self.run, 42)
        (self.folder / "weights/last.pt").unlink()
        with self.assertRaises(ValueError):
            control.audit_completion(self.run, 17)

    def test_partial_and_foreign(self):
        current = control.status(self.out)
        self.assertFalse(current["six_records_consistent"])
        self.assertEqual(current["runs"]["Y_YOLO_s17"], "incomplete")
        control.dump(self.run / "run_manifest_post.json",
                     {"status": "training_completed", "arm": "primary"})
        with self.assertRaises(ValueError):
            control.status(self.out)

    def test_changed_checkpoint(self):
        result = control.audit_completion(self.run, 17)
        source = control.DATASETS["Y"]
        result.update(arm=control.ARM, dataset=source, run_id="Y_YOLO_s17", seed=17,
                      dataset_fingerprint_sha256=control.SPECS[source][0], epochs=100,
                      status="training_completed", test_evaluation_performed=False, environment={})
        control.dump(self.run / "run_manifest_post.json", result)
        self.assertTrue(control.finished(self.run, "Y", 17))
        (self.folder / "weights/last.pt").write_bytes(b"CHANGED TEST FIXTURE")
        with self.assertRaises(ValueError):
            control.finished(self.run, "Y", 17)


if __name__ == "__main__":
    unittest.main()
