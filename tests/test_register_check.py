import os
import sys
import unittest

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "src"))
import register_check as rc  # noqa: E402

DATA = os.path.join(HERE, "..", "data", "risk_register.csv")


class TestScoring(unittest.TestCase):
    def test_score(self):
        self.assertEqual(rc.score(4, 5), 20)

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            rc.score(0, 3)

    def test_bands(self):
        self.assertEqual([rc.rating(s) for s in (25, 20, 19, 12, 11, 6, 5, 1)],
                         ["Critical", "Critical", "High", "High", "Medium", "Medium", "Low", "Low"])

    def test_target_days(self):
        self.assertEqual(rc.target_days("30 days"), 30)
        self.assertEqual(rc.target_days("6 weeks"), 42)
        self.assertIsNone(rc.target_days("soon"))


class TestRegister(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.risks = rc.load(DATA)
        cls.by_id = {r["id"]: r for r in cls.risks}

    def test_thirteen_risks(self):
        self.assertEqual(len(self.risks), 13)

    def test_matches_model_answer(self):
        # Inherent scores and ratings stated in the model answer document.
        expected = {"R-001": (20, "Critical"), "R-002": (16, "High"), "R-003": (15, "High"),
                    "R-011": (15, "High"), "R-013": (12, "High")}
        for rid, (s, band) in expected.items():
            self.assertEqual((self.by_id[rid]["inherent"], self.by_id[rid]["inherent_rating"]), (s, band))

    def test_one_critical_twelve_high(self):
        counts = {}
        for r in self.risks:
            counts[r["inherent_rating"]] = counts.get(r["inherent_rating"], 0) + 1
        self.assertEqual(counts, {"Critical": 1, "High": 12})

    def test_all_residual_medium_or_lower(self):
        self.assertTrue(all(r["residual_rating"] in ("Medium", "Low") for r in self.risks))

    def test_no_validation_problems(self):
        self.assertEqual(rc.validate(self.risks), [])

    def test_detects_residual_above_inherent(self):
        bad = dict(self.by_id["R-001"], residual=25)
        self.assertTrue(any("higher than inherent" in p for p in rc.validate([bad])))


if __name__ == "__main__":
    unittest.main()
