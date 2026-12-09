"""Offline reproduction of source-verified V23 group contrasts."""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from recompute_mercurialis_2025_sex_allocation_contrasts_v24 import compute, verify

class PopulationFitnessContrastsV24(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.receipt = json.loads((ROOT / "results/mercurialis_2025_sex_allocation_contrasts_v24.json").read_text())

    def test_frozen_group_means_reproduce(self):
        r = compute(self.receipt)
        verify(r, self.receipt["results"])
        self.assertEqual(r["complete_pairs"], 180)
        self.assertEqual(r["middle_relative_loss_exceeds_both_tails_populations"], 3)
        self.assertEqual(r["rank_order_changed_populations"], 2)

    def test_relative_penalty_not_universal_absolute_rank(self):
        r = compute(self.receipt)
        p = r["populations"]
        self.assertTrue(all(x["middle_minus_larger_tail_relative_loss_pp"] > 0 for x in p.values()))
        self.assertTrue(all(x["increase_tail_advantage"] > 0 for x in p.values()))
        self.assertLess(p["P3"]["tail_mean_minus_middle_at_ID1"], 0)
        self.assertEqual(sum(x["mean_absolute_loss"][1] > max(x["mean_absolute_loss"][0], x["mean_absolute_loss"][2]) for x in p.values()), 1)

    def test_fail_closed_on_wrong_source_or_missing_cell(self):
        bad = copy.deepcopy(self.receipt)
        bad["source"]["archive_verified_digest"] = "md5:wrong"
        with self.assertRaises(ValueError):
            compute(bad)
        bad = copy.deepcopy(self.receipt)
        bad["source_v23_strata"].pop("P1_sex_allocation_tertile_2")
        with self.assertRaises(ValueError):
            compute(bad)

if __name__ == "__main__":
    unittest.main()
