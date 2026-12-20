"""FLAG-20215: court manifest counts emitted trees, not revision attempts."""
from tlogb_known import unchanged
import pytest
import gzip
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class EmitCount(unittest.TestCase):
    def check_batch(self, pins):
        runner = Path(__file__).resolve().parents[2] / 'frontends/courts2/run.py'
        if not runner.exists():
            self.skipTest('courts2 absent')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sample = root / 'rows.gz'
            with gzip.open(sample, 'wt') as out:
                for i, pin in enumerate(pins):
                    row = dict(court_id='br-tst', decision_id=f'd{i}', _path=f'{i}.txt',
                               _text='Acórdão.\n\nDecisão.\n', source=pin)
                    print(json.dumps(row), file=out)
            subprocess.run([sys.executable, '-B', str(runner), '--court', 'br-tst',
                            '--sample', str(sample), '--out', tmp, '--registry', str(root / 'reg')],
                           capture_output=True, check=True, timeout=30)
            shard = root / 's00'
            m = json.loads((shard / 'manifest.json').read_text())
            rows = shard / 'tables/tree.jsonl'
            emitted = len(rows.read_bytes().splitlines()) if rows.exists() else 0
            self.assertEqual(emitted, sum(map(bool, pins)))
            self.assertEqual(m['sources'], len(pins))
            self.assertEqual(m['per_tree']['errors'], len(pins) - emitted)
            self.assertEqual(m['per_tree']['trees'], emitted)

    def test_pinned(self):
        self.check_batch(['RepoJus snapshot ' + '1' * 40])

    @pytest.mark.xfail(unchanged('frontends/courts2/run.py'), raises=AssertionError, reason='FLAG-20215 on 75039bed')
    def test_partial(self):
        self.check_batch(['RepoJus snapshot ' + '1' * 40, ''])

    @pytest.mark.xfail(unchanged('frontends/courts2/run.py'), raises=AssertionError, reason='FLAG-20215 on 75039bed')
    def test_none(self):
        self.check_batch([''])
