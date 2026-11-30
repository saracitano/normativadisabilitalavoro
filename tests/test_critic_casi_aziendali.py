import json
import unittest
from pathlib import Path
from ricerca_valutativa.critic_casi import assess, evaluate_aggregate
class AuditCasesTests(unittest.TestCase):
 def setUp(self):
  self.audit=json.loads(Path("ricerca-valutativa/AUDIT-11-CASI-2026.json").read_text(encoding="utf-8"))
 def test_unverified_stays_unverified(self):
  r=assess(self.audit)
  self.assertEqual(r["cases"],11)
  self.assertEqual(r["errors"],[])
  self.assertEqual(r["verified_independent_impacts"],0)
  self.assertEqual(r["files_with_employee_data"],0)
 def test_impact_cannot_be_promoted_without_followup(self):
  self.audit["records"][0]["impact_validated"]=True
  self.assertTrue(assess(self.audit)["errors"])
 def test_bad_aggregates(self):
  r={"program_id":"test","cohort_year":"2025","eligible_n":5,"hired_n":6,
     "hired_followup_eligible_n":6,"employed_12m_n":7,"lost_to_followup_n":0,
     "source_reference":"report sicuro","review_status":"non_verificato"}
  self.assertTrue(evaluate_aggregate(r))
 def test_valid_counts_do_not_mean_proof(self):
  r={"program_id":"test","cohort_year":"2025","eligible_n":10,"hired_n":5,
     "hired_followup_eligible_n":4,"employed_12m_n":3,"lost_to_followup_n":1,
     "source_reference":"documento protetto","review_status":"non_verificato"}
  self.assertFalse(evaluate_aggregate(r))
if __name__=="__main__":unittest.main()
