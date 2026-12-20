"""Equal decision texts do not imply equal acquisitions."""
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch


def test_equal_text_distinct_paths():
    from compiler.tests.courts2.test_ids import rec, TEXTS, R
    from compiler.frontends.courts2 import b1
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        expected = {}
        for court in b1.COURTS3:
            rows = [rec(court, court + '/' + str(i), TEXTS[court]) for i in range(2)]
            b, _ = R.build_shard(court, rows, 'run-dup')
            b.save(str(root / 'trees' / court / 's00'))
            for row in rows:
                expected[court + "/" + row['decision_id']] = str(Path(b1.CORPORA) / row['_path'])
        keys = ('eligible_gz_sha256 eligible_sha256_of_uncompressed eligible_rows '
                'per_court pins sample_sha256 sample sample_per_court').split()
        (root / 'prepare.json').write_text(json.dumps(dict.fromkeys(keys)))
        (root / 'rerun_compare.json').write_text('{}')
        (root / 'sample.txt').write_text('')
        gzip.open(root / 'eligible.txt.gz', 'wt').close()
        (root / 'planted.json').write_text(json.dumps(dict(harness={}, court_rejected=0, court_faults=0)))
        # shard-commit guard has its own tests (test_bundle_commit.py); this test checks paths only
        with patch.object(b1, 'git', return_value=''), patch.object(b1, 'shard_commits', return_value=None), patch.object(b1, 'sample_coverage', return_value=None):
            b1.bundle(tmp)
        out = [json.loads(s) for s in (root / 'sources.jsonl').read_text().splitlines()]
        assert len(out) == len(expected)
        mismatches = [r['id'] for r in out if expected[r['id']] != r['path']]
        assert not mismatches, mismatches


def test_bundle_with_registry_and_stage():
    """bundle() completes when a frozen registry and a local stage are declared (the B2 arguments)."""
    from compiler.tests.courts2.test_ids import rec, TEXTS, R
    from compiler.frontends.courts2 import b1
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for court in b1.COURTS3:
            rows = [rec(court, court + '/' + str(i), TEXTS[court]) for i in range(2)]
            b, _ = R.build_shard(court, rows, 'run-reg')
            b.save(str(root / 'trees' / court / 's00'))
        keys = ('eligible_gz_sha256 eligible_sha256_of_uncompressed eligible_rows '
                'per_court pins sample_sha256 sample sample_per_court').split()
        (root / 'prepare.json').write_text(json.dumps(dict.fromkeys(keys)))
        (root / 'rerun_compare.json').write_text('{}')
        (root / 'sample.txt').write_text('')
        gzip.open(root / 'eligible.txt.gz', 'wt').close()
        (root / 'planted.json').write_text(json.dumps(dict(harness={}, court_rejected=0, court_faults=0)))
        (root / 'reg').mkdir()
        (root / 'reg' / 'premint.json').write_text('{"bound": 0}')
        with patch.object(b1, 'git', return_value=''), patch.object(b1, 'shard_commits', return_value=None), patch.object(b1, 'sample_coverage', return_value=None), \
                patch.object(b1, 'REG_FROM', str(root / 'reg')), patch.object(b1, 'STAGE', str(root / 'stage')):
            b1.bundle(tmp)
        bl = json.loads((root / 'bundle.json').read_text())
        assert bl['registry_frozen']['premint'] == {'bound': 0}
        assert bl['stage']['note'].count(b1.CORPORA) == 2
