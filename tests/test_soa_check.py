import os
import sys
import unittest

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "src"))
import soa_check as sc  # noqa: E402

D = os.path.join(HERE, "..", "data")


class TestSoA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.soa = sc.load_csv(os.path.join(D, "soa.csv"))
        cls.reg = sc.load_csv(os.path.join(D, "risk_register.csv"))
        cls.map = sc.load_csv(os.path.join(D, "compliance_mapping.csv"))
        cls.ids = {r["id"] for r in cls.reg}

    def test_93_controls(self):
        self.assertEqual(len(self.soa), 93)
        self.assertEqual(sorted(r["control_id"] for r in self.soa), sorted(sc.EXPECTED))

    def test_theme_counts(self):
        counts = {}
        for r in self.soa:
            counts[r["theme"]] = counts.get(r["theme"], 0) + 1
        self.assertEqual(counts, {"Organizational": 37, "People": 8, "Physical": 14, "Technological": 34})

    def test_no_problems(self):
        self.assertEqual(sc.validate(self.soa, self.ids, self.map), [])

    def test_exclusions_justified(self):
        for r in self.soa:
            if r["applicable"] == "No":
                self.assertTrue(r["justification"].strip())

    def test_every_risk_has_controls(self):
        linked = {x for r in self.soa for x in r["linked_risks"].split(";") if x}
        self.assertEqual(linked, self.ids)

    def test_provenance_counts(self):
        links = sum(len([x for x in r["linked_risks"].split(";") if x]) for r in self.soa)
        added = sum(len([x for x in r["analyst_added_links"].split(";") if x]) for r in self.soa)
        self.assertEqual((links, links - added, added), (80, 25, 55))

    def test_source_links_not_flagged(self):
        by_id = {r["control_id"]: r for r in self.soa}
        self.assertNotIn("R-001", by_id["8.5"]["analyst_added_links"])
        self.assertIn("R-001", by_id["8.9"]["analyst_added_links"])

    def test_detects_wrong_provenance(self):
        bad = [dict(r) for r in self.soa]
        for r in bad:
            if r["control_id"] == "8.9":
                r["analyst_added_links"] = ""
        self.assertTrue(any("analyst_added_links" in p for p in sc.validate(bad, self.ids, self.map)))

    def test_detects_missing_control(self):
        problems = sc.validate(self.soa[1:], self.ids, self.map)
        self.assertTrue(any("5.1: missing" in p for p in problems))

    def test_detects_unjustified_exclusion(self):
        bad = [dict(r) for r in self.soa]
        for r in bad:
            if r["control_id"] == "7.12":
                r["justification"] = ""
        self.assertTrue(any("no justification" in p for p in sc.validate(bad, self.ids, self.map)))

    def test_detects_unknown_risk(self):
        bad = [dict(r) for r in self.soa]
        bad[0]["linked_risks"] = "R-999"
        self.assertTrue(any("R-999" in p for p in sc.validate(bad, self.ids, self.map)))


if __name__ == "__main__":
    unittest.main()
