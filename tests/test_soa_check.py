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
        self.assertEqual((links, links - added, added), (69, 25, 44))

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

    def test_removed_links_are_gone(self):
        by_id = {r["control_id"]: r for r in self.soa}
        for cid, rid in [("5.3", "R-002"), ("6.7", "R-007"), ("8.33", "R-010"), ("8.14", "R-004")]:
            self.assertNotIn(rid, by_id[cid]["linked_risks"].split(";"))

    def test_kept_by_author_decision(self):
        by_id = {r["control_id"]: r for r in self.soa}
        for cid in ("7.10", "7.14"):
            self.assertIn("R-007", by_id[cid]["linked_risks"].split(";"))
            self.assertTrue(by_id[cid]["validation"])

    def test_unlinked_controls_stay_applicable(self):
        by_id = {r["control_id"]: r for r in self.soa}
        for cid in ("5.13", "6.7", "8.23"):
            self.assertEqual((by_id[cid]["applicable"], by_id[cid]["linked_risks"]), ("Yes", ""))

    def test_detects_missing_validation(self):
        bad = [dict(r) for r in self.soa]
        for r in bad:
            if r["control_id"] == "8.9":
                r["validation"] = ""
        self.assertTrue(any("no validation record" in p for p in sc.validate(bad, self.ids, self.map)))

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
