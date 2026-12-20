"""Propagate an isolated declared total to the count evidence, not a derived maximum."""
import pytest
pytest.importorskip("compiler.frontends.un_pdf")


@pytest.mark.parametrize('lead, expected', [
    ('composed of ten articles the text of which is as follows', 10),
    ('en dix articles dont la teneur est reproduite ci-dessous', 10),
    ('compuesto de diez artículos cuyo texto es el siguiente', 10),
    ('The following items:', None),
])
@pytest.mark.parametrize('items', [10, 8])
def test_un_single_stream_total(lead, expected, items):
    from compiler.frontends.un_pdf import adapter, extract

    class Keys:
        tree_id = staticmethod(lambda *args: 't')
        node_key = staticmethod(lambda tree, path: tree + str(path))

    body = ''.join(f'{i}.    Text of provision.\n' for i in range(1, items + 1))
    raw = (lead + '\n' + body + '\f').encode()
    rec = {'id': 'unts-i-1', 'path': 'example.pdf'}
    out = {'_blobs': {}}
    _, stat = adapter.emit(out, rec, b'pdf', Keys, 'test', ex=extract.split(raw))
    if expected == items:
        assert stat['provisions'] == expected
    assert stat['stated'] == expected
