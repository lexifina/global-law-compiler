"""Reader diagnostics for two ranked B1 declarations. Never approve from metadata."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from glcv import baseline


def manifest(total=1230627, drawn=2000):
    return dict(branch='family', commit='a'*40, harness_commit='b'*40,
                ids={'glc-core-id': 'c'*40}, trees={'path': 'trees'},
                eligible=dict(path='eligible.txt', n=total, sha256='d'*64),
                sample=dict(path='sample.txt', seed='family/B1/1', n=drawn,
                            rule='lowest sha256(seed NUL id)', sha256='e'*64))


class RankedCounts(unittest.TestCase):
    def error(self, m):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / 'bundle.json'
            f.write_text(json.dumps(m), encoding='utf8')
            with self.assertRaises(ValueError) as ctx:
                baseline.read_inputs(str(f))
            return str(ctx.exception)

    def test_land(self):
        msg = self.error(manifest())
        self.assertIn('bundle.json lacks: harness, identity, seed, store, source_map', msg)
        self.assertIn('declared only: 2000/2000 of 1230627', msg)
        self.assertNotIn('short by', msg)

    def test_scripts(self):
        m = manifest(4291213, 200)
        m['source_map'] = dict(path='map.jsonl', n=200, bijective=True)
        m['eligible']['path'] += '.gz'
        msg = self.error(m)
        self.assertIn('bundle.json lacks: harness, identity, seed, store;', msg)
        self.assertIn('declared only: 200/2000 of 4291213; short by 1800', msg)

    def test_short_small(self):
        self.assertIn('declared only: 2/3 of 3; short by 1', self.error(manifest(3, 2)))

    def test_all_small(self):
        self.assertIn('declared only: 8/8 of 8', self.error(manifest(8, 8)))

    def test_zero_sample(self):
        self.assertIn('declared only: 0/2000 of 2000; short by 2000', self.error(manifest(2000, 0)))

    def test_excess(self):
        self.assertIn('declared only: 2001/2000 of 2012; excess 1', self.error(manifest(2012, 2001)))

    def test_invalid(self):
        for field in ('eligible', 'sample'):
            for x in (True, False, '2000', 2.0, None, -1, [], {}):
                with self.subTest(field=field, x=x):
                    m = manifest()
                    m[field]['n'] = x
                    msg = self.error(m)
                    self.assertIn('invalid nested counts', msg)
                    self.assertNotIn('declared only', msg)

    def test_missing_n(self):
        m = manifest()
        del m['sample']['n']
        self.assertIn('invalid nested counts', self.error(m))

    def test_non_nested_missing_keys(self):
        self.assertEqual(self.error(dict(eligible=['x'], sample=['x'])),
                         'bundle.json lacks: branch, commit, harness, identity, seed, store, source_map')

    def test_never_resolve_nested_paths(self):
        m = manifest(3, 2)
        m.update(harness='b'*40, identity='c'*40, seed=1, store=['trees'], source_map='../elsewhere')
        real_open = open
        with patch('builtins.open', wraps=real_open) as opened:
            msg = self.error(m)
        self.assertEqual(opened.call_count, 1)
        self.assertIn('nested lists unsupported', msg)
        self.assertIn('short by 1', msg)

    def test_native_inline(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p/'map').write_text('', encoding='utf8')
            m = dict(branch='family', commit='a'*40, harness='b'*40, identity='c'*40,
                     seed=1, eligible=['item'], sample=['item'], store=[], source_map='map')
            (p/'bundle').write_text(json.dumps(m), encoding='utf8')
            self.assertEqual(baseline.read_inputs(str(p/'bundle'))[1:], (m, [], {}))


if __name__ == '__main__':
    unittest.main()
