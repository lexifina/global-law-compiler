"""Consecutive printed chapters and sections above marked articles."""
import pytest
from .test_ordinals import read


BODY = '''QUY ĐỊNH:
Chương I
QUY ĐỊNH CHUNG
## Điều 1. Phạm vi
Áp dụng.
## Điều 2. Quy định
Thực hiện.
Chương II
QUY ĐỊNH CỤ THỂ
Mục 1
THẨM QUYỀN
## Điều 3. Thẩm quyền
Quy định.
Mục 2
TRÌNH TỰ
## Điều 4. Thủ tục
Thực hiện.
Chương III
ĐIỀU KHOẢN THI HÀNH
## Điều 5. Hiệu lực
Áp dụng.'''


@pytest.mark.parametrize('separator', ['\n', ' '])
def test_chapter_and_section(separator):
    first = 'Chương I' + separator + 'QUY ĐỊNH CHUNG'
    text = BODY.replace('Chương I\nQUY ĐỊNH CHUNG', first)
    rows = read('2:vn-vbpl-snapshot', text)
    assert [s for k, l, s in rows if k == 'heading' and s.startswith(('Chương', 'Mục'))] == [
        first, 'Chương II\nQUY ĐỊNH CỤ THỂ', 'Mục 1\nTHẨM QUYỀN', 'Mục 2\nTRÌNH TỰ',
        'Chương III\nĐIỀU KHOẢN THI HÀNH']
    assert len([s for k, l, s in rows if k == 'provision']) == 5
    assert not any('Chương II' in s or 'Mục 1' in s for k, l, s in rows if k == 'provision')


@pytest.mark.parametrize('old,new', [('Chương II\n', 'Chương IV\n'), ('Mục 2', 'Mục 3'),
                                     ('THẨM QUYỀN', 'quy định tại Điều 4.'),
                                     ('Thực hiện.', '“Thực hiện.'), ('Điều 3.', 'Điều 6.')])
def test_no_new_context_on_uncertain_runs(old, new):
    rows = read('2:vn-vbpl-snapshot', BODY.replace(old, new, 1))
    assert not any(k == 'division' for k, l, s in rows)


def test_context_survives_until_parent_changes():
    from compiler.frontends.landact import display
    lines = BODY.splitlines()
    cuts = [0] + [i for i, t in enumerate(lines) if t.startswith('## Điều')] + [len(lines)]
    chunks = [dict(a=a, b=b, path=['art:' + str(n) if n else 'pre'], context=[])
              for n, (a, b) in enumerate(zip(cuts, cuts[1:]))]
    display.vbpl(lines, chunks)
    assert [c['context'] for c in chunks] == [
        [], ['chap:i'], ['chap:i'], ['chap:ii', 'sect-group:1'], ['chap:ii', 'sect-group:2'], ['chap:iii']]
