"""B1.3 (W3, 18 Dec): Royal Gazette page furniture inside provisions, the forms the full-corpus screen
still found at ededed75 (691 TH documents): a page line glued to its number ('หน้า๑๑'), a page line with
its volume ('หน้า ๑๐ (เล่มที่ ๒)', also 'เลมที่'), a stray tone mark alone on the line before the masthead,
and a page number alone inside running text with no reprinted masthead. None is provision text."""
import pytest

from compiler.tests.gazette.test_absorption import rows

MAST = 'เล่ม ๑๓๕ ตอนพิเศษ ๒๗๑ ง ราชกิจจานุเบกษา ๓๐ พฤศจิกายน ๒๕๖๑'
HEAD = '# ประกาศกระทรวง\n\nหน้า ๑\n' + MAST + '\nข้อ ๑ ให้ใช้ประกาศนี้\nข้อความต่อเนื่อง\n'
TAIL = '\nข้อความต่อเนื่องอีก\nข้อ ๒ ข้อความ\n'


@pytest.mark.parametrize('page', ['หน้า๑๑\n' + MAST, 'หน้า ๑๐ (เล่มที่ ๒)\n' + MAST,
                                  'หน้า ๒๑ (เลมที่ ๒)\n' + MAST, 'หน้า ๑๙\n้\n' + MAST, 'หน้า 109'])
def test_page_lines_are_furniture(page):
    out = rows(HEAD + page + TAIL)
    for kind, text in out:
        if kind not in ('furniture', 'instrument'):
            assert 'หน้า' not in text and 'ราชกิจจานุเบกษา' not in text, (kind, text)
    assert any(k == 'furniture' and t.startswith('หน้า') for k, t in out), out
