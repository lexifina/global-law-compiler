"""Quoted amendment label versus a later genuine boundary at the same depth."""
import pytest

A = pytest.importorskip('compiler.tests.shared.absorb')


@pytest.mark.parametrize('word', ['capoverso', 'alinéa', 'apartado'])
@pytest.mark.parametrize('label', [
    pytest.param('11', marks=pytest.mark.xfail(reason='FLAG-10353', raises=AssertionError)),
    '12',
])
def test_split_quote(word, label):
    raw = (word + '\n «\nArt. 11\n-bis»,\ncomma 4.\nArt. 12\nTesto.').encode()
    span = [['blob', 0, len(raw)]]
    nodes = [dict(node_key='q', kind='quote', segments=span),
             dict(node_key='p', parent_key='q', kind='paragraph', segments=span)]
    start = raw.index(('Art. ' + label).encode())
    hits = A.scan_tree(nodes, lambda _: raw)
    assert any(h.offset == start and h.conf == 'high' for h in hits) == (label == '12')


@pytest.mark.parametrize('deleted', [None, 0, 1])
@pytest.mark.parametrize('whole', [True, False])
def test_repeated_label(deleted, whole, request):
    if deleted is not None and whole:
        request.node.add_marker(pytest.mark.xfail(reason='FLAG-10354', raises=AssertionError))
    raw = b'(b) Old\n(b) New'
    nodes = []
    for i, (x, y) in enumerate([(0, 7), (8, 15)]):
        annotations = []
        if deleted == i:
            annotations.append(dict(action='DELETED', level='STRUCTURE',
                                    span=[x, y if whole else x+3]))
        nodes.append(dict(node_key=str(i), parent_key='art', kind='point',
                          label_raw='(b)', segments=[['blob', x, y]],
                          ext=dict(amended_by=annotations)))
    hits = A.scan_tree(nodes, lambda _: raw)
    assert any(h.cls == 'dup_label' and h.conf == 'high' for h in hits) == (
        deleted is None or not whole)
