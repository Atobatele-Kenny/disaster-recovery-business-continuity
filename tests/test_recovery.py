import copy
import json
import unittest
from pathlib import Path
from recovery.simulate import simulate

class RecoveryTests(unittest.TestCase):
    def setUp(self):
        self.scenario = json.loads(Path("examples/regional-outage.json").read_text())
    def test_dependency(self):
        r = simulate(self.scenario)["recovered"]
        self.assertEqual(r["database"]["start"], 15)
        self.assertEqual(r["application"]["finish"], 70)
    def test_rpo_breach(self):
        self.assertFalse(simulate(self.scenario)["recovered"]["reporting"]["rpo_met"])
    def test_rto_boundary(self):
        self.scenario["parallel_slots"] = 1
        result = simulate(self.scenario)["recovered"]["database"]
        self.assertEqual(result["finish"], 60)
        self.assertTrue(result["rto_met"])

    def test_rto_breach(self):
        self.scenario["parallel_slots"] = 1
        self.scenario["services"][2]["duration"] = 36
        result = simulate(self.scenario)["recovered"]["database"]
        self.assertEqual(result["finish"], 61)
        self.assertFalse(result["rto_met"])
    def test_missing_backup(self):
        self.scenario["services"][2]["backup_age"] = None
        self.assertIn("application", simulate(self.scenario)["blocked"])
    def test_integrity(self):
        self.scenario["services"][2]["integrity_verified"] = False
        self.assertIn("database", simulate(self.scenario)["blocked"])
    def test_cycle(self):
        self.scenario["services"][0]["depends_on"] = ["application"]
        self.assertIn("network", simulate(self.scenario)["blocked"])
    def test_unknown(self):
        self.scenario["services"][0]["depends_on"] = ["missing"]
        with self.assertRaises(ValueError):
            simulate(self.scenario)
    def test_capacity(self):
        self.scenario["parallel_slots"] = 0
        with self.assertRaises(ValueError):
            simulate(self.scenario)
