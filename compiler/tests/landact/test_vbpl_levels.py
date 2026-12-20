"""VBPL display styles vary by release. The counters are printed, never inferred."""
import pytest
from compiler.frontends.landact import display
from .test_vbpl_displays import BODY, read


STYLE = (BODY.replace('Chương III', 'Chương 3:').replace('Chương II', 'Chương 2:')
         .replace('Chương I', 'Chương 1:').replace('Mục 1\n', 'MỤC 1: ')
         .replace('Mục 2', 'MỤC 2:'))
CAPS = BODY.replace('Chương', 'CHƯƠNG').replace('Mục 1', 'MỤC I').replace('Mục 2', 'MỤC II')
WRAP = BODY.replace('QUY ĐỊNH CỤ THỂ', 'QUY ĐỊNH CỤ THỂ\nTRONG LĨNH VỰC NGÂN HÀNG')


@pytest.mark.parametrize('doc,expected', [
    (STYLE, 'MỤC 1: THẨM QUYỀN'), (CAPS, 'CHƯƠNG II\nQUY ĐỊNH CỤ THỂ'),
    (WRAP, 'Chương II\nQUY ĐỊNH CỤ THỂ\nTRONG LĨNH VỰC NGÂN HÀNG'),
    (CAPS.replace('MỤC I\n', 'Mục 1\n'), 'MỤC II\nTRÌNH TỰ'),
    (BODY.replace('Chương ', 'Chương\u00a0'), 'Chương\u00a0II\nQUY ĐỊNH CỤ THỂ'),
    (STYLE.replace('2:\nQUY', '2 QUY'), 'Chương 2 QUY ĐỊNH CỤ THỂ'),
    (STYLE.replace('Điều 3. Thẩm quyền', 'Điều 3'), 'MỤC 2:\nTRÌNH TỰ')])
def test_display_variants(doc, expected):
    rows = read('2:vn-vbpl-snapshot', doc)
    assert sum(k == 'division' for k, _, _ in rows) == 5
    assert sum(k == 'provision' for k, _, _ in rows) == 5
    assert expected in [t for k, _, t in rows if k == 'heading']


@pytest.mark.parametrize('doc', [STYLE.replace('Chương 2:', 'Chương 3:'),
                                 CAPS.replace('MỤC II', 'MỤC III'),
                                 STYLE.replace('Chương 3:', 'Chương 1:'),
                                 STYLE.replace('MỤC 2:', 'MỤC 1:'),
                                 CAPS.replace('MỤC II', 'MỤC 02'),
                                 CAPS+'\nCHƯƠNG IV',
                                 STYLE+'\nMỤC 03: PHỤ GHI',
                                 CAPS.replace('ĐIỀU KHOẢN THI HÀNH', 'MỤC 03'),
                                 CAPS.replace('ĐIỀU KHOẢN THI HÀNH', 'PHỤ LỤC I'),
                                 CAPS.replace('THẨM QUYỀN', 'CHƯƠNG II'),
                                 STYLE.replace('Chương 2:', '“Chương 2:'),
                                 STYLE.replace('Chương 2:', 'Chương II'),
                                 STYLE.replace('QUY ĐỊNH CỤ THỂ', 'Theo Điều 3.'),
                                 WRAP.replace('TRONG LĨNH VỰC NGÂN HÀNG', 'PHỤ LỤC I'),
                                 WRAP.replace('TRONG LĨNH VỰC NGÂN HÀNG', 'và các văn bản khác'),
                                 CAPS.replace('## Điều 3.', '## Điều 3a.'),
                                 BODY.replace('Mục 2', 'MỤC 1')])
def test_partial_or_conflicting_numbering(doc):
    assert not any(k == 'division' for k, _, _ in read('2:vn-vbpl-snapshot', doc))


@pytest.mark.parametrize('doc,chapter,section', [(STYLE, '2', '2'), (CAPS, 'ii', 'ii')])
def test_preserve_printed_numeral_kind(doc, chapter, section):
    lines = doc.splitlines()
    cuts = [0]+[i for i, t in enumerate(lines) if t.startswith('## Điều')]+[len(lines)]
    chunks = [dict(a=a, b=b, path=['art:'+str(i) if i else 'pre'], context=[])
              for i, (a, b) in enumerate(zip(cuts, cuts[1:]))]
    display.vbpl(lines, chunks)
    assert chunks[4]['context'] == ['chap:'+chapter, 'sect-group:'+section]
