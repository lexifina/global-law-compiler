"""Census evidence must account for every document and both frozen store draws."""
import json
import pytest
from compiler.tests.gazette.evidence import aggregate, compare


def worker(root, n=0):
    (root / f'{n}.rc').write_text('0\n')
    (root / f'count{n}.json').write_text(json.dumps(dict(fr=dict(
        eligible=2, documents=3, trees=3, serious_high=1, closing_only_high=1,
        any_high=2, any_low=1, lost=0, nodes=11, provisions=4))))


def test_do_not_average_worker_rates(tmp_path):
    worker(tmp_path)
    worker(tmp_path, 1)
    (tmp_path / 'count1.json').write_text(json.dumps(dict(fr=dict(
        eligible=4, documents=3, trees=3, profile=1, serious_high=0, closing_only_high=1,
        any_high=1, any_low=0, lost=0, nodes=7, provisions=3))))
    result = aggregate(tmp_path, 2, 6)
    assert result['total']['eligible'] == 6
    assert result['total']['provisions'] == 7
    assert result['countries']['fr']['documents'] == 6
    assert result['countries']['fr']['serious_rate'] == 1/6
    assert result['countries']['fr']['closing_rate'] == 2/6
    assert result['countries']['fr']['lost_rate'] == 0


@pytest.mark.parametrize('err', ['missing', 'returncode', 'errors', 'trees', 'any_high', 'scope'])
def test_no_partial_census(tmp_path, err):
    worker(tmp_path)
    if err == 'returncode':
        (tmp_path / '0.rc').write_text('1')
    elif err == 'missing':
        (tmp_path / '0.rc').unlink()
    elif err != 'scope':
        p = tmp_path / 'count0.json'
        record = json.loads(p.read_text())
        record['fr'][err] = 10
        p.write_text(json.dumps(record))
    with pytest.raises((ValueError, FileNotFoundError)):
        aggregate(tmp_path, 1, 3 if err == 'scope' else 2)


def test_check_all_hits_both_stores_even_zero(tmp_path):
    hit = 'a\tn\tdivision\thigh\t42\n'
    head = 'tree_id\tnode_key\tcls\tconf\toffset\n'
    (tmp_path/'b0.tsv').write_text('a\n'+hit+'b\n')
    stores = []
    for name in ('first', 'second'):
        stats, hits = tmp_path/(name+'.jsonl'), tmp_path/(name+'.tsv')
        stats.write_text('{"tree_id":"b"}\n{"tree_id":"a"}\n')
        hits.write_text(head+hit)
        stores.append((stats, hits))
    result = compare(tmp_path, 1, stores, expected=2)
    assert result == dict(documents=2, hits=1, stores=2)
    for change in ['', hit.replace('42', '41'), hit+hit]:
        hits.write_text(head+change)
        with pytest.raises(ValueError):
            compare(tmp_path, 1, stores, expected=2)
    hits.write_text(head+hit)
    stats.write_text('{"tree_id":"a"}\n{"tree_id":"a"}\n')
    with pytest.raises(ValueError):
        compare(tmp_path, 1, stores, expected=2)


def test_require_index_only_witness(tmp_path):
    worker(tmp_path)
    p = tmp_path/'count0.json'
    x = json.loads(p.read_text())
    x['fr'].update(errors=1, eligible=4)
    p.write_text(json.dumps(x))
    log = tmp_path/'0.log'
    log.write_text('ERROR 11 0\nTraceback (most recent call last):\nAssertionError: stage/src/data/example.md\n')
    proof = {11: ('fr', '/data/example.md')}
    for gaps in [None, {}, {12: ('fr', '/data/example.md')},
                 {11: ('fr', '/data/other.md')}, {11: ('it', '/data/example.md')},
                 {**proof, 16: ('fr', '/data/more.md')}]:
        with pytest.raises(ValueError):
            aggregate(tmp_path, 1, 4, index_only=gaps)
    report = aggregate(tmp_path, 1, 4, index_only=proof)
    assert report['total']['index_only'] == 1
    assert report['total']['documents'] == 3
    assert report['countries']['fr']['serious_rate'] == 1/3
    log.write_text('ERROR 11 0\nIndexError: 0\n')
    with pytest.raises(ValueError):
        aggregate(tmp_path, 1, 4, index_only=proof)
