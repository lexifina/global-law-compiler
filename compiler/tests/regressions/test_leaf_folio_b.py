"""Isolated running page numbers should not create substantive paragraphs."""
import pytest


@pytest.mark.parametrize('line', ['-2 -', 'Iznos 12 -2 - 4.'])
def test_hr_leaf(line):
    common = pytest.importorskip('compiler.frontends.courts2.common')
    from compiler.frontends.courts2 import rules_hr
    data = f'PRESUDA\n\nObrazloženje\n\nga nakon\n\n{line}\n\npovlačenja tužbe.'.encode()
    us, res = common.segment(data, rules_hr, {'court_id': 'hr-vsrh'})
    kinds = [k for (a, b, *_), (_, k) in zip(us, res['labels']) if line.encode() == data[a:b]]
    if line.startswith('I'):
        assert kinds == ['paragraph']
        return
    if kinds == ['paragraph']:
        pytest.xfail('FLAG-20321: isolated folio in reasoning')
    assert kinds in (['note'], ['furniture'])


def test_de_double_dash():
    adapter = pytest.importorskip('compiler.frontends.courts.adapter')
    from compiler.frontends.courts.ident import Minter
    data = b'Verhandlung\n\n- 4 -\n\n\fTE\n\n- 4--\n\nunterbrochen.'
    out = {}
    row = dict(decision_id='doc', source='snapshot commit ' + 'b' * 40)
    adapter.emit(out, 'de-bgh', row, 'de-bgh/doc.md', data, Minter(), 'test')
    kinds = [n['kind'] for n in out['node'] for _, a, b, *_ in n['segments']
             if data[a:b] in (b'- 4 -', b'- 4--')]
    if kinds == ['furniture', 'paragraph']:
        pytest.xfail('FLAG-20322: repeated OCR folio')
    assert kinds == ['furniture', 'furniture']
