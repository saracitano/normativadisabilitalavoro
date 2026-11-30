import json
import unittest
from pathlib import Path
from aziende.critic_pratiche import inspect

class CompanyPracticeTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(Path("aziende/pratiche.json").read_text(encoding="utf-8"))
    def test_links_exist(self):
        report=inspect(self.data)
        self.assertEqual(report["errors"],[])
        self.assertEqual(report["actions"],16)
        self.assertEqual(report["cases"],4)
    def test_missing_norm_rejected(self):
        self.data["actions"][0]["norm_ids"].append("FAKE-XYZ")
        self.assertTrue(inspect(self.data)["errors"])
    def test_never_certifies(self):
        report=inspect(self.data)
        self.assertFalse(report["legal_vigency_certified"])
        self.assertFalse(report["business_impact_certified"])
if __name__=="__main__": unittest.main()
