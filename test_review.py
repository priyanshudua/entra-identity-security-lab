import unittest
import json
from pathlib import Path
from review import review

class ReviewTests(unittest.TestCase):
    def test_demo(self):
        data=json.loads(Path(__file__).with_name("sample_identities.json").read_text())
        results=review(data)
        self.assertEqual(len(results),3)
        self.assertEqual({r["identity"] for r in results},{"casey","jamie","morgan"})
    def test_no_users(self):
        self.assertEqual(review({"as_of":"2026-01-15","users":[]}),[])
if __name__=="__main__":
    unittest.main()
