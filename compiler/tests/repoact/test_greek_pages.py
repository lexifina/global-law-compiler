"""Gazette page markers are not words of the interrupted article."""
import pytest

from .test_shared_boundaries import _nodes


OLD = 'ΕΦΗΜΕΡΙΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ (ΤΕΥΧΟΣ ΠΡΩΤΟ)'
NEW = 'ΕΦΗΜΕΡΙ∆Α TΗΣ ΚΥΒΕΡΝΗΣΕΩΣ'


@pytest.mark.parametrize('running', [
    '\f\n3866 \n' + OLD,
    '\f\n' + OLD + '\n2813',
    OLD + '\n2813\n\f',
    '\f\n' + NEW + '\n525\nΤεύχος A’ 8/19.01.2022',
    "ΕΦΗΜΕΡΙΔΑ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ\nE\nΤεύχος A’ 2/09.01.2026\n4",
    "ΕΦΗΜΕΡΙΔΑ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ\nE\n5\nΤεύχος A’ 2/09.01.2026",
])
def test_resume_same_article(running):
    text = 'Άρθρο 1\nΑρχή\n' + running + '\nσυνέχεια.\nΆρθρο 2\nΤέλος.'
    rows, stats = _nodes(text, 'n:gr', lang='el')
    assert [n['kind'] for n, _ in rows] == ['provision', 'furniture', 'provision']
    art, page, last = rows
    assert stats['provisions'] == 2 and len(art[0]['segments']) == 2
    assert text.encode()[slice(*art[0]['segments'][1][1:3])].decode() == 'συνέχεια.'
    assert page[1].strip() == running.strip() and last[1].startswith('Άρθρο 2')


def test_signed_pdf_before_page_turn_at_end_of_article():
    tail = ('3865\nDigitally signed by\n...\nDate: 2013.10.25 08:02:52\nEEST\n'
            'Reason: Signed PDF\n(embedded)\nLocation: Athens, Ethniko\nTypografio\n'
            'Signature Not\nVerified\n\f\n3866 \n' + OLD)
    text = 'Άρθρο 1\nΑρχή.\n' + tail + '\nΆρθρο 2\nΤέλος.'
    rows, stats = _nodes(text, 'n:gr', lang='el')
    assert rows[0][1] == 'Άρθρο 1\nΑρχή.'
    assert all(n['kind'] == 'furniture' for n, _ in rows[1:-1])
    assert ''.join(v for _, v in rows[1:-1]).replace('\n', '').strip() == tail.replace('\n', '').strip()
    assert stats['provisions'] == 2


@pytest.mark.parametrize('mark', ['\f\n3866\nΠίνακας', OLD, NEW + '\n525\nΜέλη'])
def test_mentions_and_bare_numbers(mark):
    text = 'Άρθρο 1\nΚείμενο\n' + mark + '\nσυνέχεια.\nΆρθρο 2\nΤέλος.'
    rows, _ = _nodes(text, 'n:gr', lang='el')
    assert mark in rows[0][1]


def test_first_page_of_whole_text():
    tail = ('ΕΦΗΜΕΡΙ∆Α\nΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ\nΤΗΣ ΕΛΛΗΝΙΚΗΣ ∆ΗΜΟΚΡΑΤΙΑΣ\nE\n21 Μαρτίου 2018\n'
            'ΤΕΥΧΟΣ  ΠΡΩΤΟ\nΑρ. Φύλλου 52\n7327\nDigitally signed by\n...\nDate: 2018.03.22 11:50:23\n'
            'EET\nReason: Signed PDF\n(embedded)\nLocation: Athens, Ethniko\nTypografio\nSignature Not\nVerified')
    text = 'Κείμενο.\n' + tail + '\n\f\n7328\n' + OLD + '\nσυνέχεια.'
    rows, stats = _nodes(text, 'n:gr', lang='el')
    assert stats['provisions'] == 1 and rows[0][1] == 'Κείμενο.'
    assert len(rows[0][0]['segments']) == 2
    assert rows[1][0]['kind'] == 'furniture' and rows[1][1].startswith(tail)


@pytest.mark.parametrize('running', [OLD.replace('ΠΡΩΤΟ', 'ΠΡΩΤΟΝ'), OLD.replace('ΕΦΗΜΕΡΙΣ', 'ΕΦΗΜΕΡΙΔΑ')])
def test_other_first_issue(running):
    test_resume_same_article('4197\n' + running)


def test_running_title_interrupts_preamble_not_first_article():
    text = 'ΝΟΜΟΣ\nΑρχή\n746\n' + OLD + '\nσυνέχεια\nΆρθρο 1\nΚείμενο.\nΆρθρο 2\nΤέλος.'
    rows, _ = _nodes(text, 'n:gr', lang='el')
    assert [n['kind'] for n, _ in rows] == ['preamble', 'furniture', 'preamble', 'provision', 'provision']
    assert rows[2][1] == 'συνέχεια'


@pytest.mark.parametrize('imprint', [
    'ΤΙΜΗ ΠΩΛΗΣΗΣ ΦΥΛΛΩΝ ΕΦΗΜΕΡΙΔΟΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ',
    'ΠΕΡΙΦΕΡΕΙΑΚΑ ΓΡΑΦΕΙΑ ΠΩΛΗΣΗΣ Φ.Ε.Κ.',
    '???\nΣε έντυπη μορφή:',
])
def test_printing_office_after_running_title(imprint):
    ads = 'ΕΘ ΝΙΚ Ο ΤΥΠ ΟΓΡΑΦΕΙ Ο\nΕΦΗΜΕΡΙΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ\n' + imprint + '\nΤιμή.'
    text = 'Άρθρο 1\nΚείμενο.\n746\n' + OLD + '\n' + ads
    rows, _ = _nodes(text, 'n:gr', lang='el')
    assert [n['kind'] for n, _ in rows] == ['provision', 'furniture']
    assert len(rows[0][0]['segments']) == 1 and rows[-1][1].endswith(ads)


def test_printing_office_mention():
    text = 'Άρθρο 1\nΕΘΝΙΚΟ ΤΥΠΟΓΡΑΦΕΙΟ\nΕΦΗΜΕΡΙΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ\nΚείμενο.'
    rows, _ = _nodes(text, 'n:gr', lang='el')
    assert rows[0][1] == text
