"""Form feed plus a page counter within text vs an isolated furniture node."""
import hashlib
import pytest

absorb = pytest.importorskip('compiler.tests.shared.absorb')


@pytest.mark.parametrize('counter,tail,kind', [
    ('                                      2', 'մասին', 'paragraph'),
    ('\n3866 ', 'ΕΦΗΜΕΡΙΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ', 'provision'),
])
@pytest.mark.parametrize('separate', [True, pytest.param(False, marks=pytest.mark.xfail(
    reason='FLAG-10364', raises=AssertionError))])
def test_embedded(counter, tail, kind, separate):
    left = ('A ' * 45 + '\n').encode()
    page = ('\f' + counter + '\n\n').encode()
    raw = left + page + (tail + '\n' + 'B ' * 45).encode()
    h = hashlib.sha256(raw).hexdigest()
    a, b = len(left), len(left) + len(page)
    owners = [(kind, 0, a), ('furniture', a, b), (kind, b, len(raw))] if separate else [(kind, 0, len(raw))]
    rows = [dict(node_key='root', kind='instrument', segments=[])]
    for i, (k, start, end) in enumerate(owners):
        rows.append(dict(node_key=str(i), parent_key='root', kind=k, segments=[[h, start, end]]))
    hits = absorb.scan_tree(rows, {h: raw}.get)
    assert any(x.conf == 'high' for x in hits) == (not separate)
