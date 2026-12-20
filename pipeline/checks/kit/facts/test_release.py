"""Integration checks against the internal release manifest and source controls."""
import json,unittest
from .release import release,TABLES
from .value_probe import probe

class Release(unittest.TestCase):
    def test_integrity(self):
        path=TABLES.parents[1]/'READY-facts.json'
        ready=json.loads(path.read_bytes());ready['coverage'].pop('path')
        current=release()
        self.assertEqual(ready['engine_sha256'],current['engine_sha256'])
        self.assertEqual(ready['coverage'],current['coverage'])

    def test_spellings(self):
        c=probe()
        self.assertEqual((c['provisions'],c['runs'],c['order_controls'],c['ambiguous']),(1050,1097,55,18))
        self.assertEqual(c['runs'],c['same_digits']+c['same_digits_containing_ordinal'])
        self.assertEqual(c['same_digits_containing_ordinal'],c['no_exact_run_span'])
        self.assertEqual(c['order_controls'],c['same_components'])
        self.assertEqual(c['ambiguous'],c['ambiguous_deferred'])

if __name__=='__main__':unittest.main()
