"""Boundary-screen accounting on emitted documents; candidates are not verdicts."""
import gzip
import json

import pytest

from compiler.frontends.repoact import census
from .test_repoact import FI, HU, bundle, rec


def test_all_units_and_unions():
    paths = ['l:us-ca-local', 's:us-nj', '2:hu-kozlony', 'n:fi']
    assert [census.country(p) for p in paths] == ['US', 'US', 'HU', 'FI']
    with pytest.raises(ValueError):
        census.country('legacy')
    us = census.count_doc(['provision', 'signature', 'provision'], ['annex'], [])
    us.update(census.count_doc(['signature', 'signature'], [], []))
    us.update(census.count_doc([], ['provision'], ['gap', 'overlap']))
    assert dict((k, us[k]) for k in ['documents', 'lost', 'serious_high', 'closing_only_high',
                                      'any_high', 'any_low', 'signature', 'provision', 'annex']) == {
        'documents': 3, 'lost': 1, 'serious_high': 1, 'closing_only_high': 1,
        'any_high': 2, 'any_low': 2, 'signature': 2, 'provision': 1, 'annex': 0}


def test_leaf_check_unicode_and_discontinuous():
    src = 'À\nµ\u00a0ß'.encode()
    def node(kind, *spans):
        return dict(kind=kind, segments=[['t', a, b, None] for a, b in spans])
    rows = [node('instrument', (0, 9)), node('division', (0, 9)),
            node('provision', (0, 2), (7, 9)), node('unparsed', (3, 5))]
    assert not census.physical(rows, 't', src)
    assert 'gap' in census.physical(rows[:-1], 't', src)
    assert 'overlap' in census.physical(rows + [node('heading', (7, 9))], 't', src)
    assert 'range' in census.physical(rows + [node('heading', (9, 12))], 't', src)
    assert 'encoding' in census.physical(rows[:-1] + [node('note', (3, 4))], 't', src)


def test_real_screen_shard(tmp_path):
    b, _ = bundle([(rec('one', unit='2:hu-kozlony'), HU), (rec('two', unit='n:fi'), FI)])
    d = tmp_path / 's00'
    (d / 'tables').mkdir(parents=True)
    (d / 'blobs').mkdir()
    for table in ['node', 'text']:
        (d / 'tables' / (table + '.jsonl')).write_text(''.join(json.dumps(r) + '\n' for r in b.rows(table)))
    for sha, data in b.blobs.items():
        (d / 'blobs' / sha).write_bytes(data)
    manifest = dict(commit='a' * 40, exit=0, verdicts={'routes': {'emit': 2}})
    (d / 'manifest.json').write_text(json.dumps(manifest))
    out = tmp_path / 'report'
    census.scan(d, out, 'a' * 40)
    report = (out / "s00.tsv.gz").read_bytes()
    assert report[4:8] == bytes(4)
    census.scan(d, out, "a" * 40)
    assert (out / "s00.tsv.gz").read_bytes() == report
    doc = census.combine(out, ['s00'], 'a' * 40)
    assert doc['total']['documents'] == 2
    assert doc['total']['lost'] == 0
    assert doc['countries']['HU']['documents'] == doc['countries']['FI']['documents'] == 1
    assert doc['units']['2:hu-kozlony']['documents'] == doc['units']['n:fi']['documents'] == 1
    with gzip.open(out / 's00.tsv.gz', 'rt') as f:
        assert f.readline().startswith('family\tshard\t')
    with pytest.raises(ValueError):
        census.combine(out, ['s00', 's00'], 'a' * 40)
    with pytest.raises(ValueError):
        census.combine(out, ['s00'], 'b' * 40)
    with pytest.raises(ValueError):
        census.scan(d, out, 'c' * 40)


@pytest.mark.parametrize('gap', ['\x1c', '\ufeff', '!', '\u200b'])
def test_non_separator_is_not_exempt(gap):
    rows = [dict(kind='heading', segments=[['t', 0, 1, None]])]
    assert census.physical(rows, 't', b'x' + gap.encode()) == ['gap']
    assert census.physical(rows, 't', b'x' + '\n\u2006\u3000'.encode()) == []
    assert 'encoding' in census.physical(rows, 't', b'x\xa0')
