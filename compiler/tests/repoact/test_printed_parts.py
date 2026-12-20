"""Spelled initial parts and paired schedule folios."""
import pytest
from .test_shared_boundaries import _nodes
from .test_manx import read


@pytest.mark.parametrize('ordinal', ['ΠΡΩΤΟ', 'ΠΡΩΤΟΝ', 'Α΄'])
def test_part_before_first_chapter(ordinal):
    first = 'ΜΕΡΟΣ ' + ordinal
    text = ('αποφασίζουμε:\n' + first + '\nΔΙΑΡΘΡΩΣΗ\nΚΕΦΑΛΑΙΟ Α΄\nΆρθρο 1\nΑρχή\n'
            'ΚΕΦΑΛΑΙΟ Β΄\nΆρθρο 2\nΚείμενο.\nΜΕΡΟΣ Β΄\nΠΡΟΣΩΠΙΚΟ\n'
            'ΚΕΦΑΛΑΙΟ Α΄\nΆρθρο 3\nΤέλος.')
    rows, stats = _nodes(text, 'n:gr', lang='el')
    assert stats['provisions'] == 3
    assert rows[0][1].strip() == 'αποφασίζουμε:'
    assert any(n['kind'] == 'heading' and s.startswith(first) for n, s in rows)


def test_no_running_part_for_quoted_insertion():
    text = ('Άρθρο 1\nΑρχή\nΜΕΡΟΣ ΠΡΩΤΟ\nΔΙΑΡΘΡΩΣΗ\n'
            'Άρθρο 2\nΤέλος.')
    rows, _ = _nodes(text, 'n:gr', lang='el')
    assert not any(n['kind'] == 'heading' for n, s in rows)


@pytest.mark.parametrize('line', ['SCHEDULE 1 Example Rules 2022', 'Example Rules 2022 SCHEDULE 1',
                                  'Schedule 1 Example Rules 2022'])
def test_facing_schedule_titles(line):
    page = line + '\n\nPage 10 SD No.2022/0001 c'
    rows = read('Body.\nSCHEDULE 1\nFEES\nFee 1.2.2\n\n' + page + '\n\n(a) under—\nother terms.')
    assert any(n['kind'] == 'furniture' and s.strip() == page for n, s in rows)
    assert any(n['kind'] == 'annex' and s.startswith('SCHEDULE 1\nFEES') for n, s in rows)


@pytest.mark.parametrize('chapter', ['Α', 'Β'])
def test_chapters_may_restart_or_continue_across_part(chapter):
    text = ('αποφασίζουμε:\nΜΕΡΟΣ ΠΡΩΤΟ\nΔΙΑΡΘΡΩΣΗ\nΚΕΦΑΛΑΙΟ Α΄\nΆρθρο 1\nΑρχή\n'
            'ΜΕΡΟΣ Β΄\nΠΡΟΣΩΠΙΚΟ\nΚΕΦΑΛΑΙΟ ' + chapter + '΄\nΘέσεις\nΆρθρο 2\nΤέλος.')
    rows, _ = _nodes(text, 'n:gr', lang='el')
    assert [s.strip() for n, s in rows if n['kind'] == 'heading'] == [
        'ΜΕΡΟΣ ΠΡΩΤΟ\nΔΙΑΡΘΡΩΣΗ', 'ΚΕΦΑΛΑΙΟ Α΄', 'ΜΕΡΟΣ Β΄\nΠΡΟΣΩΠΙΚΟ',
        'ΚΕΦΑΛΑΙΟ ' + chapter + '΄\nΘέσεις']


def test_uppercase_schedule_body_not_running_title():
    rows = read('Body.\n\nSCHEDULE 1\nFEES FOR 2022\n\nPage 10 SD No.2022/0001 c\n\n(a) rates.')
    assert any(n['kind'] == 'annex' and s.startswith('SCHEDULE 1\nFEES') for n, s in rows)


@pytest.mark.parametrize('ordinal', ['ΠΡΩΤΟ', 'Α΄'])
def test_running_header_cannot_reopen_a_marked_pair(ordinal):
    page = '\n\f\nΕΦΗΜΕΡΙ∆Α TΗΣ ΚΥΒΕΡΝΗΣΕΩΣ\n2279\nΤεύχος A’ 63/24.03.2022\n'
    text = ('αποφασίζουμε:\nΜΕΡΟΣ ' + ordinal + '\nΔΙΑΡΘΡΩΣΗ\nΚΕΦΑΛΑΙΟ Α΄\nΆρθρο 1\nΑρχή\n'
            '2. Κείμενο.' + page + '3. Κείμενο.\nΆρθρο 2\nΤέλος.')
    rows, stats = _nodes(text, 'n:gr', lang='el')
    assert stats['provisions'] == 2
    assert len([n for n, _ in rows if n['kind'] == 'heading']) == 2
    assert any(n['kind'] == 'furniture' and '2279' in s for n, s in rows)
    a, b = [n for n, _ in rows if n['kind'] == 'provision']
    assert a['parent_key'] == b['parent_key'] and len(a['segments']) == 2
    _, i, j, _ = a['segments'][1]
    assert text.encode()[i:j].decode().strip() == '3. Κείμενο.'
