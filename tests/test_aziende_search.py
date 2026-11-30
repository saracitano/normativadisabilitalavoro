import json
import unittest
from pathlib import Path
from aziende.search import query
class SearchPracticeTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(Path("aziende/pratiche.json").read_text(encoding="utf-8"))
    def test_job_coach(self):
        result=query(self.data,"job coach")
        self.assertTrue(result)
        self.assertTrue(any(c["documented_examples"] for c in result))
    def test_stage_filter(self):
        result=query(self.data,"",stage="selezione")
        self.assertTrue(result)
        self.assertTrue(all(c["stage"]=="selezione" for c in result))
    def test_normative_refs(self):
        result=query(self.data,"accomodamento")
        self.assertTrue(result)
        self.assertTrue(all(c["norms"] for c in result))
if __name__=="__main__":unittest.main()
