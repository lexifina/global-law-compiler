"""Operational decision lookup and single-pin release controls."""
from tlogb_known import known_case
import gzip
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


_CASES = {
    'test_empty_directory_is_not_evidence': ('frontends/courts2/b1.py', 'FLAG-20200', [
        {'build': 'trees'},
        {'build': 'rerun'},
    ]),
}


class Lookup(unittest.TestCase):
    def test_no_negative_without_inventory(self):
        from compiler.frontends.p6courts.resolve import resolve
        for court, code in [('nl-hr', 'NL:HR'), ('fr-cass', 'FR:CCASS'),
                            ('de-bverwg', 'DE:BVERWG'), ('pl-nsa', 'PL:NSA')]:
            with known_case(self, _CASES, court=court):
                result, _ = resolve(court, 'decision', 'ECLI:' + code + ':2020:42')
                self.assertNotEqual(result, 'not_held')


class Release(unittest.TestCase):
    def emit(self, changed, missing=False):
        from compiler.frontends.courts2 import b1
        from glcv.bundle import Bundle
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            for name, fields in [('prepare', 'eligible_gz_sha256 eligible_sha256_of_uncompressed '
                                  'eligible_rows per_court pins sample_sha256 sample sample_per_court'),
                                 ('planted', 'harness court_rejected court_faults'), ('rerun_compare', '')]:
                (p / (name + '.json')).write_text(json.dumps(dict.fromkeys(fields.split(), 1)))
            (p / 'sample.txt').write_text(''.join(f'{c}\tdraw\n' for c in b1.COURTS3))
            with gzip.open(p / 'eligible.txt.gz', 'wb') as out:
                out.write((p / 'sample.txt').read_bytes())
            prep = p / 'prepare.json'
            meta = json.loads(prep.read_text())
            meta['sample_per_court'] = dict.fromkeys(b1.COURTS3, 1)
            meta['sample'] = len(b1.COURTS3)
            prep.write_text(json.dumps(meta))
            for build in ('trees', 'rerun'):
                for court in b1.COURTS3:
                    shard = p / build / court / 's00'
                    foreign = build == changed and court == b1.COURTS3[-1]
                    if missing and foreign:
                        shard.parent.mkdir(parents=True)
                        continue
                    shard.mkdir(parents=True)
                    (shard / "tables").mkdir()
                    (shard / "tables" / "node.jsonl").touch()
                    pin = ('b' if foreign else 'a') * 40
                    (shard / 'manifest.json').write_text(json.dumps({'commit': pin, 'worktree_dirty': False}))

            def load(path):
                obj = unittest.mock.Mock()
                obj.manifest = json.loads((Path(path) / 'manifest.json').read_text())
                court = Path(path).parent.name
                obj.rows.side_effect = lambda name: [dict(decision_id=f'{court}/draw', tree_id='t')] if name == 'decision' else []
                return obj

            with patch.object(Bundle, 'load', side_effect=load), \
                 patch.object(b1, 'held_rows', return_value=None), \
                 patch.object(b1, 'decision_acquisition', return_value=dict(
                     path='draw', acquisition_id='a', source_sha256='0'*64)), \
                 patch.object(b1, 'git', side_effect=lambda cmd, *_: 'a'*40 if cmd == 'rev-parse' else ''):
                try:
                    b1.bundle(tmp)
                except (AssertionError, ValueError, RuntimeError, SystemExit):
                    if not changed:
                        raise
                return (p / 'bundle.json').exists()

    def test_release(self):
        self.assertTrue(self.emit(None))
        for build in ['trees', 'rerun']:
            with known_case(self, _CASES, build=build):
                self.assertFalse(self.emit(build))

    def test_empty_directory_is_not_evidence(self):
        # FLAG-20200: one requested court loses its last shard, not the directory.
        self.assertTrue(self.emit(None))
        for build in ['trees', 'rerun']:
            with known_case(self, _CASES, build=build):
                self.assertFalse(self.emit(build, missing=True))
