"""Cross-collection joins must not inherit a shard's final court."""
import gzip
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CourtAttribution(unittest.TestCase):
    def check(self, courts, shared_tail=False):
        script = Path(__file__).resolve().parents[2] / 'tools/tluse/courts_refs.py'
        newer = script.with_name('courts_refs5.py')
        if newer.is_file():
            script = newer
        elif shared_tail:
            self.skipTest('schema 5 consumer not in checkout')
        if not script.is_file():
            self.skipTest('reference consumer not in checkout')
        with tempfile.TemporaryDirectory() as root:
            d = Path(root)
            (d/'tables').mkdir()
            (d/'blobs').mkdir()
            for i, court in enumerate(courts):
                tree = 't:' + str(i)*64
                node = 'n:' + str(i)*44 + ('0' if shared_tail else str(i))*20
                text = 'ABC1234' + str(i)
                (d/'blobs'/str(i)).write_text(text)
                for name, row in [
                    ('decision', dict(tree_id=tree, decision_id=str(i), court_id=court,
                                      official_ids=[['docket', text]])),
                    ('node', dict(tree_id=tree, node_key=node)),
                    ('reference', dict(from_key=node, ref_id=str(i), cited_as='docket',
                                       span=[str(i), 0, len(text)])),
                ]:
                    with (d/'tables'/(name+'.jsonl')).open('a') as f:
                        print(json.dumps(row, separators=(',', ':')), file=f)
            out = d/'result.gz'
            subprocess.run([sys.executable, str(script), root, 'test', 's00', str(out)],
                           check=True, capture_output=True, timeout=10)
            with gzip.open(out) as f:
                result = json.load(f)
            groups = result.get('by_court', {result.get('court'): result})
            self.assertEqual(set(groups), set(courts))
            for court, group in groups.items():
                indexes = [i for i, c in enumerate(courts) if c == court]
                self.assertEqual(group['refs'], len(indexes))
                held = ([v for v in result['held'] if v[-1] == court]
                        if result.get('schema') == 5 else group['held'])
                self.assertEqual({v[1] for v in held}, set(map(str, indexes)))
                self.assertEqual(group['cited'], {'ABC1234'+str(i): 1 for i in indexes})

    def test_one_court(self):
        self.check(['fr-cass', 'fr-cass'])

    def test_boundary_fr_nl(self):
        self.check(['fr-cass', 'nl-hr'])

    def test_boundary_pl_de(self):
        self.check(['pl-nsa', 'de-bverwg'])

    def test_full_key_join(self):
        for pair in [('fr-cass', 'nl-hr'), ('pl-nsa', 'de-bverwg'), ('br-tst', 'tr-danistay')]:
            with self.subTest(pair=pair):
                self.check(pair, shared_tail=True)
