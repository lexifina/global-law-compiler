"""Coach 0238b and verify4 (a): the draw is the harness rule, and bundle.json carries the harness's
native fields, read by glcv.baseline.read_inputs and bundle_row without error."""
import gzip, json, random
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch


def test_draw_is_harness_rule():
    from compiler.frontends.courts2 import b1
    ids = ["c/%06d" % i for i in range(5000)]
    want = random.Random(b1.SEED).sample(ids, 2000)
    assert b1.draw(ids) == want
    assert b1.draw(ids[:7]) == ids[:7]
    # the earlier index rule drew the same set (random.sample picks indices by length only)
    old = [ids[j] for j in random.Random(b1.SEED).sample(range(len(ids)), 2000)]
    assert sorted(old) == sorted(want)


def test_bundle_fields_read_by_harness():
    from compiler.tests.courts2.test_ids import rec, TEXTS, R
    from compiler.frontends.courts2 import b1
    from glcv import baseline
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        commit = None
        ids = []
        for court in b1.COURTS3:
            rows = [rec(court, court + '/' + str(i), TEXTS[court]) for i in range(2)]
            b, _ = R.build_shard(court, rows, 'run-native')
            b.save(str(root / 'trees' / court / 's00'))
            mf = root / 'trees' / court / 's00' / 'manifest.json'
            m = json.loads(mf.read_text()); m['commit'] = commit = 'a' * 40
            mf.write_text(json.dumps(m))
            ids += [(court, d['decision_id'].split('/', 1)[1]) for d in b.rows('decision')]
        ids.sort()
        with gzip.open(root / 'eligible.txt.gz', 'wt') as g:
            g.writelines('%s\t%s\n' % x for x in ids)
        (root / 'sample.txt').write_text(''.join('%s\t%s\n' % x for x in ids))
        keys = ('eligible_gz_sha256 eligible_sha256_of_uncompressed eligible_rows '
                'per_court pins sample_sha256 sample sample_per_court').split()
        (root / 'prepare.json').write_text(json.dumps(dict.fromkeys(keys)))
        (root / 'rerun_compare.json').write_text('{}')
        (root / 'planted.json').write_text(json.dumps(dict(harness={}, court_rejected=0, court_faults=0)))
        with patch.object(b1, 'git', return_value=commit), patch.object(b1, 'shard_commits', return_value=None), \
                patch.object(b1, 'sample_coverage', return_value=None):
            b1.bundle(tmp)
        bl = json.loads((root / 'bundle.json').read_text())
        assert bl['eligible'] == ['%s/%s' % x for x in ids] and bl['sample'] == bl['eligible']
        assert bl['store'] == ['trees/%s/s00' % c for c in b1.COURTS3] and bl['source_map'] == 'sources.jsonl'
        base, man, smap, stores = baseline.read_inputs(str(root / 'bundle.json'))
        r = baseline.bundle_row(man, smap, stores, None)
        assert r['eligible'] == len(ids) and r['sample'] == len(ids)
        bad = r['exceptions']
        assert not [w for w in bad if 'seeded draw' in w or 'source-map row' in w or 'store' in w or 'repeated' in w], bad
        sm = baseline.Sample(man, smap, stores)
        assert all(rows for _, rows in sm.items)
        assert all(sm.tree(rows[0])[2] is not None for _, rows in sm.items)
