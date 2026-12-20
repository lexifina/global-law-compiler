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
            b.manifest.update(commit='a'*40, worktree_dirty=False)
            for stage in ('trees', 'rerun'):
                b.save(str(root / stage / court / 's00'))
            for row in rows:
                expected[court + "/" + row['decision_id']] = str(Path(b1.CORPORA) / row['_path'])
        draw = ''.join(k.replace('/', '\t', 1) + '\n' for k in sorted(expected))
        (root / 'sample.txt').write_text(draw)
        with gzip.open(root / 'eligible.txt.gz', 'wb') as out:
            out.write((root / 'sample.txt').read_bytes())
        keys = ('eligible_gz_sha256 eligible_sha256_of_uncompressed eligible_rows '
                'per_court pins sample_sha256 sample sample_per_court').split()
        (root / 'prepare.json').write_text(json.dumps(dict.fromkeys(keys)))
        (root / 'rerun_compare.json').write_text('{}')
        (root / 'planted.json').write_text(json.dumps(dict(harness={}, court_rejected=0, court_faults=0)))
        with patch.object(b1, 'git', side_effect=lambda op, *_: '' if op == 'status' else 'a'*40):
            b1.bundle(tmp)
        out = [json.loads(s) for s in (root / 'sources.jsonl').read_text().splitlines()]
        assert len(out) == len(expected) == 6
        assert {r["id"] for r in out} == set(expected)
        mismatches = [r['id'] for r in out if expected[r['id']] != r['path']]
        assert not mismatches, mismatches
