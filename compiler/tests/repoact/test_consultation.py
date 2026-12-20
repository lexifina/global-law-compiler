"""Draft attachments versus their public consultation records."""
import pytest

from .test_shared_boundaries import _nodes


def read(text, path='text.md'):
    rows, stats = _nodes(text, unit='l:bg', lang='bg', path='local/strategy-1/' + path)
    return [(n['kind'], s) for n, s in rows]


def test_attachment_before_draft():
    text = '1\n\nПроект!\n\nПриложение\nНаредба за изменение\nна наредбата\n\n'
    quote = '§ 1. След чл. 3 се добавя:\n„Чл. 3а. Текст.“'
    assert read(text + quote + '\n§ 2. Срок.') == [
        ('furniture', '1'), ('note', 'Проект!'), ('annex', 'Приложение'),
        ('heading', 'Наредба за изменение\nна наредбата'),
        ('provision', quote), ('provision', '§ 2. Срок.')]


@pytest.mark.parametrize('rubric', ['Заключителна разпоредба', 'Преходни и заключителни разпоредби'])
def test_draft_rubric(rubric):
    text = 'ПРОЕКТ!\nНАРЕДБА\nза изменение\n§1. Текст.\n' + rubric + '\n\n§2. Срок.'
    assert read(text) == [('note', 'ПРОЕКТ!'), ('heading', 'НАРЕДБА\nза изменение'),
                          ('provision', '§1. Текст.'), ('heading', rubric), ('provision', '§2. Срок.')]


def test_no_rubric_inside_quote():
    text = '§1. Текст.\n„Заключителна разпоредба\nСрок.“\n§2. Срок.'
    assert read(text)[0] == ('provision', text.split('\n§2')[0])


def test_non_legislative_notice():
    blocks = ['NOT LAW — public consultation notice.', 'The description is attached.', 'Source: reference']
    assert read('\n\n'.join(blocks), 'NOTICE.md') == [('note', b) for b in blocks]
    assert read('Текст.', 'NOTICE.md') == [('provision', 'Текст.')]


def test_announcement_attachment_list():
    text = 'ОБЯВЛЕНИЕ за консултация\nСрок.\nПриложения\n1. Проект\n2. Мотиви'
    assert read(text, 'consultation-description.md') == [
        ('heading', 'ОБЯВЛЕНИЕ за консултация'), ('note', 'Срок.'),
        ('heading', 'Приложения'), ('note', '1. Проект'), ('note', '2. Мотиви')]


def test_estimates_totals_do_not_start_sections():
    text = 'Приложение №1    Проект!\nПЛАН СМЕТКА\nI. РАЗХОДИ\n№\n1.\n10\nI\nОБЩО\nII. РАЗХОДИ\n№\n12'
    assert read(text) == [('annex', 'Приложение №1    Проект!'), ('heading', 'ПЛАН СМЕТКА'),
                          ('heading', 'I. РАЗХОДИ'), ('note', '№\n1.\n10\nI\nОБЩО'),
                          ('heading', 'II. РАЗХОДИ'), ('note', '№\n12')]


def test_assessment_rows():
    text = 'Предварителна оценка на въздействието\nЕлементи на оценката\nАргументация\nЗаинтересовани групи\nТекст.'
    assert read(text) == [('heading', text.splitlines()[0]), ('heading', 'Елементи на оценката\nАргументация'),
                          ('heading', 'Заинтересовани групи'), ('note', 'Текст.')]


def test_legacy_draft_opening_is_not_an_extra_section():
    from compiler.frontends.repoact.run import index_row
    text = 'ПРОЕКТ!\nНАРЕДБА\nза изменение\n§1. Текст.'
    _, st = _nodes(text, unit='l:bg', lang='bg', path='local/strategy-1/text.md')
    prefix = [{'path': ['pre'], 'line_start': 1}, {'path': ['par:1'], 'line_start': 4}]
    row = index_row('l:bg', 'd', 'w', 2, st, legacy=prefix)
    assert 'draft' in row['explanation'] and row['provisions'] == 2 and st['provisions'] == 1
    for rows in ([], prefix[1:], [{'path': ['pre'], 'line_start': 4}]):
        assert 'explanation' not in index_row('l:bg', 'd', 'w', 2, st, legacy=rows)
    assert 'explanation' not in index_row('l:bg', 'd', 'w', 3, st, legacy=prefix)


def test_legacy_whole_consultation_record():
    from compiler.frontends.repoact.run import index_row
    _, st = _nodes('Срок.', unit='l:bg', lang='bg', path='local/strategy-1/consultation-description.md')
    legacy = [{'path': ['text'], 'line_start': 1}]
    assert 'consultation' in index_row('l:bg', 'd', 'w', 1, st, legacy=legacy)['explanation']
    assert 'explanation' not in index_row('l:bg', 'd', 'w', 2, st, legacy=legacy)
