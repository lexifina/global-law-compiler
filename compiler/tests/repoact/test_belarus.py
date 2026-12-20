"""Approved texts and their point numbering are not continuation lines of a resolution."""
import pytest

from .test_shared_boundaries import _nodes


ORDER = ('ПОСТАНОВЛЕНИЕ СОВЕТА МИНИСТРОВ РЕСПУБЛИКИ БЕЛАРУСЬ\n'
         'Совет Министров Республики Беларусь ПОСТАНОВЛЯЕТ: 1. Утвердить правила. '
         '2. Ввести их в действие.\n')
RULES = ('УТВЕРЖДЕНО Постановление Совета Министров Республики Беларусь\n'
         'ПОЛОЖЕНИЕ о порядке учета\nГЛАВА 1 ОБЩИЕ ПОЛОЖЕНИЯ\n'
         '1. Учет ведется:\n1.1. по видам;\n1.2. по годам. 2. Отчеты подаются ежегодно.\n'
         'ГЛАВА 2 ФОРМА И СРОКИ\nПОДАЧИ СВЕДЕНИЙ\n3. Данные передаются в реестр.\n')


def test_approved_points_and_form():
    form = 'Приложение 1\nФорма\n1. Номер\n2. Год'
    rows, stats = _nodes(ORDER + RULES + form, 'n:by', lang='ru')
    assert [n['kind'] for n, _ in rows] == [
        'preamble', 'provision', 'provision', 'annex', 'heading',
        'provision', 'provision', 'heading', 'provision', 'annex']
    assert rows[0][1].endswith('ПОСТАНОВЛЯЕТ:')
    ps = [(n, t) for n, t in rows if n['kind'] == 'provision']
    assert [n['label_raw'] for n, _ in ps] == ['1.', '2.', '1.', '2.', '3.']
    assert all(t.startswith(n['label_raw']) for n, t in ps)
    assert ps[2][1].endswith('1.2. по годам.')
    assert rows[-3][1].endswith('ПОДАЧИ СВЕДЕНИЙ')
    assert rows[-1][1] == form and stats['provisions'] == 5


def test_scope_resets_only_on_new_approval():
    prefix = 'УКАЗ ПРЕЗИДЕНТА РЕСПУБЛИКИ БЕЛАРУСЬ\n1. Утвердить прилагаемые положения.\n'
    rows, _ = _nodes(prefix + RULES + RULES, 'n:by', lang='ru')
    paths = [tuple(n['ext']['path']) for n, _ in rows if n['kind'] == 'provision']
    assert len(set(paths)) == len(paths) == 7


def test_programme_without_numbered_points():
    rows, _ = _nodes('ПАСТАНОВА САВЕТА МІНІСТРАЎ РЭСПУБЛІКІ БЕЛАРУСЬ\n'
                     'Савет Міністраў Рэспублікі Беларусь ПАСТАНАЎЛЯЕ: 1. Зацвердзіць праграму.\n'
                     'ЗАЦВЕРДЖАНА\nПастанова Савета Міністраў Рэспублікі Беларусь\n'
                     'ДЗЯРЖАЎНАЯ ПРАГРАМА\nГЛАВА 1 АГУЛЬНЫЯ ПАЛАЖЭННІ\nТэкст першай главы.\n'
                     'ГЛАВА 2 МЭТА\nМэтай з’яўляецца развіццё.', 'n:by', lang='be')
    assert [t for n, t in rows if n['kind'] == 'heading'] == [
        'ГЛАВА 1 АГУЛЬНЫЯ ПАЛАЖЭННІ', 'ГЛАВА 2 МЭТА']


@pytest.mark.parametrize('txt,unit', [
    (ORDER + RULES.replace('ГЛАВА 1 ', 'ГЛАВА 17 '), 'n:by'),
    (ORDER + RULES.replace('УТВЕРЖДЕНО', '«УТВЕРЖДЕНО') + '»', 'n:by'),
    (ORDER + RULES, 'n:ru'),
    (ORDER + 'Статья 1 применяется по заявлению.\nГЛАВА 1 ОБЩИЕ ПОЛОЖЕНИЯ', 'n:by'),
])
def test_no_approval_series(txt, unit):
    rows, _ = _nodes(txt, unit, lang='ru')
    assert not any(n['kind'] in ('annex', 'heading') for n, _ in rows)


def test_order_forms_not_numbered_order_points():
    forms = ('Приложение 1 к постановлению Совета Министров\n'
             'РАЗДЕЛ I СВЕДЕНИЯ\n1. Здания\n2. Транспорт\n3. Иные доходы\n'
             'Приложение 2 к постановлению\nПЕРЕЧЕНЬ\n1. Организации\n')
    rows, _ = _nodes(ORDER + forms + RULES, 'n:by', lang='ru')
    assert [n['kind'] for n, _ in rows[:7]] == [
        'preamble', 'provision', 'provision', 'annex', 'annex', 'annex', 'heading']
    assert rows[2][1] == '2. Ввести их в действие.'
    assert rows[3][1].endswith('3. Иные доходы')


@pytest.mark.parametrize('opening,closing', [('«', '»'), ('"', '"')])
def test_amendment_quotation_not_outer_numbering(opening, closing):
    quoted = ('1. Пункты изложить в следующей редакции:\n' + opening + '1. Учет ведется. '
              '2. Отчеты подаются ежегодно.\n3. Данные передаются в реестр.\n'
              'Приложение 1\nФорма' + closing + '.')
    text = ORDER.split('1. ')[0] + quoted + ' 2. Утвердить положение.\n' + RULES
    rows, _ = _nodes(text, 'n:by', lang='ru')
    assert rows[1][1] == quoted
    assert rows[2][1] == '2. Утвердить положение.'
    assert rows[3][1].startswith('УТВЕРЖДЕНО')


def test_stray_inch_mark_does_not_mask_approval():
    txt = ORDER.replace('правила', 'требования к экрану 17"') + RULES + 'Экран 22".'
    rows, _ = _nodes(txt, 'n:by', lang='ru')
    assert sum(n['kind'] == 'heading' for n, _ in rows) == 2
