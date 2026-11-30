import json,unittest
from pathlib import Path
from aziende.critic_efficacia import inspect
class EvidenceTests(unittest.TestCase):
 def setUp(self):
  self.e=json.loads(Path("aziende/evidenze.json").read_text(encoding="utf-8"))
  self.p=json.loads(Path("aziende/pratiche.json").read_text(encoding="utf-8"))
 def test_links_and_no_automatic_effectiveness(self):
  r=inspect(self.e,self.p)
  self.assertFalse(r["errors"],r["errors"])
  self.assertEqual(r["studies"],9)
  self.assertFalse(r["company_impact_certified"])
 def test_disallow_fake_effectiveness(self):
  self.e["action_assessments"][0]["effectiveness_not_certified"]=False
  self.assertTrue(inspect(self.e,self.p)["errors"])
 def test_invalid_claims(self):
  self.e["studies"][3]["inference"]="causale_nel_contesto_origine"
  self.assertTrue(inspect(self.e,self.p)["errors"])
if __name__=="__main__":unittest.main()
