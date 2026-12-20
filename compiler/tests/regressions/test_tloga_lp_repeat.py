"""FLAG-10328: operational rebuild, not an independent cold B1 sample."""
import pytest


@pytest.mark.parametrize('rerank', [False, pytest.param(True, marks=pytest.mark.xfail(
    reason='FLAG-10328: fresh crosswalk on provision rebuild', strict=False))])
def test_one_changed_sibling_cannot_take_unchanged_duplicate_key(tmp_path, monkeypatch, rerank):
    from compiler.tests.landprov import test_minting as fixture
    from compiler.frontends.landprov import mint

    monkeypatch.setitem(fixture.ACTS, 'a2', {
        'index.txt': 'art-001.md\nart-001-dup-2.md\n', 'meta.json': '{"title":"B"}',
        'art-001.md': 'Article 1\nOther words.\n',
        'art-001-dup-2.md': 'Article 1\nRepeated number.\n'})
    scope = fixture._go(tmp_path, monkeypatch)

    def pair():
        ns = [n for n in fixture._nodes(scope) if n['kind'] == 'provision'
              and n['ext'].get('address_repeated')]
        assert len(ns) == 2 and len({n['ext']['provision_candidate'] for n in ns}) == 1
        return sorted(ns, key=lambda n: n['expression_key'])

    low, high = pair()
    # Simulate a parser revision changing the enacted span of only the later
    # expression in lexical order. Drive the resolver, not a hard-coded key.
    original = mint.expression_keys
    def revised(nodes, blobs, tally):
        original(nodes, blobs, tally)
        for n in nodes:
            if rerank and n['node_key'] == high['node_key']:
                n['expression_key'] = 'e:' + '0' * 64
    monkeypatch.setattr(mint, 'expression_keys', revised)
    mint.resolve_all(scope, [0, 1])
    after = {n['node_key']: n for n in pair()}
    assert (high['expression_key'] != after[high['node_key']]['expression_key']) == rerank
    held = after[low['node_key']]
    assert held['expression_key'] == low['expression_key']
    assert held['provision_key'] == low['provision_key']


@pytest.mark.parametrize('demote', [False, pytest.param(True, marks=pytest.mark.xfail(
    reason='FLAG-10328: cold resolution shifts later works', raises=AssertionError))])
def test_earlier_duplicate_cleanup_preserves_later_work(tmp_path, monkeypatch, demote):
    """Operational replay: a false opening in shard zero is reclassified."""
    import json
    from compiler.tests.landprov import test_minting as fixture
    from compiler.frontends.landprov import mint

    monkeypatch.setitem(fixture.ACTS, 'a2', {
        'index.txt': 'art-001.md\nart-001-dup-2.md\n', 'meta.json': '{"title":"B"}',
        'art-001.md': 'Article 1\nOther words.\n',
        'art-001-dup-2.md': 'Article 1\nCitation only.\n'})
    scope = fixture._go(tmp_path, monkeypatch)
    early, late = [scope / shard / 'tables' / 'node.jsonl' for shard in ('s00', 's01')]

    def later():
        n, = [n for n in map(json.loads, late.read_bytes().splitlines())
              if n['kind'] == 'provision']
        assert not n['ext'].get('address_repeated')
        return n

    before = later()
    rows = list(map(json.loads, early.read_bytes().splitlines()))
    first, second = [n for n in rows if n['kind'] == 'provision'
                     and n['ext'].get('address_repeated')]
    if demote:
        first['ext']['address_repeated'] = False
        second.update(kind='note', provision_key=None, expression_key=None)
        early.write_text(''.join(json.dumps(n) + '\n' for n in rows))
    mint.resolve_all(scope, [0, 1])
    after = later()
    assert before['expression_key'] and before['provision_key'] and after['provision_key']
    assert all(before[k] == after[k] for k in ('tree_id', 'segments', 'expression_key'))
    assert before['provision_key'] == after['provision_key']
