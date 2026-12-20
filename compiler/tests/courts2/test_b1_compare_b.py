"""Equal key sets do not imply stable bindings on a second build."""
import json
import pytest


@pytest.mark.parametrize('column', ['decision_id', 'subtree_key'])
def test_rebind(tmp_path, column):
    from compiler.tests.courts2.test_ids import rec, TEXTS, R
    from compiler.frontends.courts2 import b1
    for c in b1.COURTS3:
        rows = [rec(c, c + '/' + str(i), TEXTS[c]) for i in range(2)]
        b, _ = R.build_shard(c, rows, 'run-diff')
        for side in ['trees', 'rerun']:
            if side == 'rerun' and c == b1.COURTS3[0]:
                if column == 'decision_id':
                    a, z = b.rows('decision')
                    a[column], z[column] = z[column], a[column]
                else:
                    b.rows('node')[0][column] = 's:' + '0' * 64
            p = tmp_path / side / c / 's00'
            b.save(str(p))
            (p / 'stats.jsonl').write_text('')
    b1.compare(str(tmp_path))
    assert not json.loads((tmp_path / 'rerun_compare.json').read_text())['same_keys']
