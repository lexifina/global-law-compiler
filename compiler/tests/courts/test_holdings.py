"""FLAG-60113: decision citations checked against the held decisions of the court."""
import os
import pytest

TXT = {
    'a1': 'Urteil vom 3. Mai 2020\n\n4A_251/2020\n\nSachverhalt:\n\nA. Die Klägerin.\n\nErwägungen:\n\n1. Gemäss Urteil 4A_300/2019 ist die Beschwerde zulässig.\n\nDemnach erkennt das Bundesgericht:\n\n1. Die Beschwerde wird abgewiesen.',
    'a2': 'Urteil vom 4. Mai 2019\n\n4A_300/2019\n\nSachverhalt:\n\nA. Der Kläger.\n\nErwägungen:\n\n1. Wie im Urteil 4A_251/2020 und 5A_9/2018 ist zu entscheiden; siehe 6B_1/2017 und 4A_300/2019.\n\nDemnach erkennt das Bundesgericht:\n\n1. Die Beschwerde wird abgewiesen.',
}
DOCKET = {'a1': '4A_251/2020', 'a2': '4A_300/2019', 'a3': '5A_9/2018'}


def _setup(tmp_path, monkeypatch):
    from compiler.frontends.courts import adapter, inventory
    root = str(tmp_path / 'corpora')
    os.makedirs(os.path.join(root, 'ch-bger', 'text'))
    for k, t in TXT.items():
        with open(os.path.join(root, 'ch-bger', 'text', k + '.txt'), 'wb') as f:
            f.write(t.encode())
    monkeypatch.setattr(inventory, 'ROOT', root)
    monkeypatch.setattr(adapter.inventory, 'ROOT', root)


def _row(k):
    return dict(decision_id=k, case_number=DOCKET[k], fetched_at='2026-12-14T00:00:00Z', language='de',
                upstream_license='public', file='text/%s.txt' % k,
                official_url='https://example.invalid/ch-bger/%s' % k)


@pytest.fixture
def built(tmp_path, monkeypatch):
    from compiler.frontends.courts import run, holdings, inventory
    _setup(tmp_path, monkeypatch)
    table = [_row('a1'), _row('a2'), _row('a3')]           # a3 is in the court table, not in this shard
    b, stats, held = run.build('ch-bger', table[:2], 'r', table=holdings.table_ids(table, inventory.ambiguous_ids(table)))
    return b


def _refs(b):
    blobs, tree = b.blobs, {n['node_key']: n['tree_id'] for n in b.tables['node']}
    dec = {d['tree_id']: d['decision_id'] for d in b.tables['decision']}
    return [(dec[tree[r['from_key']]], blobs[r['span'][0]][r['span'][1]:r['span'][2]].decode(), r)
            for r in b.tables['reference'] if r.get('cited_as')]


def test_official_ids_proved(built):
    ids = {d['decision_id']: d['official_ids'] for d in built.tables['decision']}
    assert ids == {'ch-bger/a1': [['docket', '4A_251/2020']], 'ch-bger/a2': [['docket', '4A_300/2019']]}


def test_same_shard_exact_resolves(built):
    got = {(src, k): (v['resolution'], v.get('target_decision')) for src, k, v in _refs(built)}
    assert got[('ch-bger/a1', '4A_300/2019')] == ('resolved', 'ch-bger/a2')
    assert got[('ch-bger/a2', '4A_251/2020')] == ('resolved', 'ch-bger/a1')


def test_other_shard_named_not_targeted(built):
    r = [v for src, k, v in _refs(built) if k.endswith('5A_9/2018')]
    assert r and all(v['resolution'] == 'ambiguous' and not v.get('target_decision') for v in r)
    assert all(v['ext']['held_decision'] == 'ch-bger/a3' for v in r)


def test_not_held_and_own_id(built):
    got = {(src, k): v for src, k, v in _refs(built)}
    none = got[('ch-bger/a2', '6B_1/2017')]
    assert none['resolution'] == 'ambiguous' and 'no held decision' in none['explanation']
    own = got[('ch-bger/a2', '4A_300/2019')]
    assert own['resolution'] == 'ambiguous' and 'own identifier' in own['explanation'] and not own.get('target_decision')
    assert all(v['ext']['holdings_checked'] for _, _, v in _refs(built))


def test_bundle_passes_checks(built):
    from glcv.checks import run_all
    res, _ = run_all(built)
    bad = {x['check']: x['examples'][:1] for x in res if not x['ok']}
    assert not bad, bad


def test_print_form_must_match(tmp_path, monkeypatch):
    """4A.251/2020 is not the official id as printed: never resolved, only the court-table route applies."""
    from compiler.frontends.courts import holdings
    assert not holdings.whole(b'Urteil 4A.251/2020', b'4A_251/2020')
    assert holdings.whole(b'Urteil 4A_251/2020.', b'4A_251/2020')
    assert not holdings.whole(b'Urteil 14A_251/2020', b'4A_251/2020')
    assert not holdings.whole(b'4A_251/20201', b'4A_251/2020')
