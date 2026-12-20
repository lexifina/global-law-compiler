"""Legislative running text vs standalone decision headings."""
import pytest

A = pytest.importorskip('compiler.tests.shared.absorb')


@pytest.mark.parametrize('host,prose,expected', [
    pytest.param('provision', True, False, marks=pytest.mark.xfail(
        reason='FLAG-10323 legislative continuation', raises=AssertionError, strict=False)),
    ('provision', False, True),
    ('quote', True, False),
    ('quote', False, False),
    ('reasoning', False, True),
])
@pytest.mark.parametrize('caption,tail', [
    ('De beslissing', ' wordt binnen dertig dagen meegedeeld.'),
    ('For these reasons', ' the regulation applies to all products.'),
    ('Par ces motifs', ', Vu le règlement du 1er mars 2001 ;'),
])
def test_judgment_context(host, caption, tail, prose, expected):
    prefix = b'Article 1. Texte.\n\n'
    raw = prefix + (caption + (tail if prose else '') + '\n').encode()
    row = dict(node_key='p', kind=host, segments=[['blob', 0, len(raw)]])
    hits = A.scan_tree([row], lambda _: raw)
    high = any(h.cls == 'judgment' and h.conf == 'high' and h.offset == len(prefix)
               for h in hits)
    assert high == expected
