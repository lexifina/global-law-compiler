"""One tree cannot stand in for several independent sample members."""
import pytest
from glcv.baseline import bundle_row
from glcv.bundle import Bundle


@pytest.mark.parametrize('case', ['clean', 'reuse', 'other_shard', 'duplicate', 'extra', 'same_bytes'])
def test_membership(case):
    pin = '1' * 40
    m = dict(commit=pin, identity=pin, harness=pin, eligible=['a', 'b'], sample=['a', 'b'], seed=7)
    a = dict(id='a', shard='s', tree_id='one', source_sha256='a' * 64, path='a.txt')
    b = dict(id='b', shard='s', tree_id='two', source_sha256='b' * 64, path='b.txt')
    stores = {'s': Bundle(manifest=dict(commit=pin))}
    if case in ('reuse', 'other_shard'):
        b = dict(a, id='b')
        if case == 'other_shard':
            b.update(shard='q')
            stores['q'] = stores['s']
    if case == 'same_bytes':
        b.update(source_sha256=a['source_sha256'])
    rows = [a, b]
    if case == 'duplicate':
        rows.append(dict(a))
    if case == 'extra':
        rows.append(dict(a, id='c', tree_id='three'))
    result = bundle_row(m, rows, stores, None)
    assert result['status'] == ('pass' if case in ('clean', 'same_bytes', 'extra') else 'fail')


@pytest.mark.parametrize('case', ['clean', 'swap', 'duplicate', 'missing', 'wrong_shard', 'other_profile'])
def test_decision_binding(case):
    pin = '1' * 40
    ids = ['c/a', 'c/b']
    m = dict(branch='glc-p6-courts', commit=pin, identity=pin, harness=pin,
             eligible=ids, sample=ids, seed=7)
    ds = [dict(decision_id=i, tree_id=t) for i, t in zip(ids, ('one', 'two'))]
    stores = {'s': Bundle(manifest=dict(commit=pin), tables={'decision': ds})}
    rows = [dict(id=d['decision_id'], shard='s', tree_id=d['tree_id']) for d in ds]
    if case == 'swap':
        # Entire row apart from the id moves, leaving both tree ids distinct.
        rows[0]['id'], rows[1]['id'] = ids[::-1]
    if case == 'duplicate':
        ds.append(dict(ds[0]))
    if case == 'missing':
        ds.pop()
    if case == 'wrong_shard':
        stores['q'] = Bundle(manifest=dict(commit=pin))
        rows[0]['shard'] = 'q'
    if case == 'other_profile':
        m['branch'] = 'other'
        ds[0]['decision_id'] = 'unrelated'
    result = bundle_row(m, rows, stores, None)
    assert result['status'] == ('pass' if case in ('clean', 'other_profile') else 'fail')
