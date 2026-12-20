"""b1_lb maps Lebanese folders and ids, and leaves India's b1 defaults when not configured."""
import os, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import b1 as B, b1_lb as L, run as RR  # noqa: E402


class B1LB(unittest.TestCase):
    def test_ids(self):
        self.assertEqual(B.decision_id("courts/high-courts/sikkim/2020/x.md"), ("in-hc-sikkim", "2020/x"))
        L.configure("/nonexistent.git")
        try:
            self.assertEqual(B.COMMIT, RR.LB_COMMIT)
            self.assertEqual(B.decision_id("الأحكام/مجلس-شورى-الدولة/2001/12.md"), ("lb-repo-state-council", "2001/12"))
            self.assertIsNone(B.decision_id("الأحكام/غير-معروف/1.md"))
            self.assertIsNone(B.decision_id("الآراء/مجلس-شورى-الدولة/1.md"))
            self.assertIsNone(B.decision_id("courts/high-courts/sikkim/2020/x.md"))
            for c in RR.LB_COURTS:
                self.assertEqual(L.court_of(L.folder_of(c)[len(RR.LB_PREFIX):]), c)
            self.assertEqual(len(RR.LB_COURTS), 12)
        finally:
            import importlib
            importlib.reload(B)
        self.assertEqual(B.COMMIT, RR.IN_COMMIT)


if __name__ == "__main__":
    unittest.main()
