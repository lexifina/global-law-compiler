"""A consolidated Bulgarian law has its own articles and appended excerpts."""
import pytest

from compiler.frontends.repo_prov import embedded as em

LAW = '''ЗАКОН за пример
Обн., ДВ, бр. 10
Глава първа.
ОБЩИ ПОЛОЖЕНИЯ
Чл. 1. Законът урежда отношенията.
Чл. 1а. (Нов - ДВ, бр. 5) Условие.
Раздел I
Общи правила
Чл. 2. (Отм.)
Допълнителни разпоредби
§ 1. Определение.
Преходни и Заключителни разпоредби
§ 2. В закона се правят следните изменения:
1. Създава се чл. 3:
„Чл. 3. Ново правило.
Чл. 4. Изключение.“
Преходни разпоредби
КЪМ ЗАКОНА ЗА ИЗМЕНЕНИЕ И ДОПЪЛНЕНИЕ
(ОБН. - ДВ, БР. 60)
§ 9. Правило.
ПРЕХОДНИ И ЗАКЛЮЧИТЕЛНИ РАЗПОРЕДБИ към Закона за изменение
§ 9. Друго правило.'''


def parse(text=LAW, rel='zakon/2000/dv022-zn/full-text.md', **overrides):
    c = dict(dict(file=rel, path=['text-text'], _members={}), **overrides)
    A = ('№\n' + text).encode()
    s = len('№\n'.encode())
    ps = em.split_file(A, s, len(A), 'provision', c, unit='n:bg') or []
    if ps:
        assert em._covers(A, s, len(A), ps)
    return ps, [A[p['s']:p['e']].decode() for p in ps]


@pytest.mark.parametrize('sep', ['\n', '\r\n\r\n'])
def test_chapters_suffix_and_appended_scopes(sep):
    ps, rows = parse(LAW.replace('\n', sep))
    assert [p.get('path') for p in ps if p['kind'] == 'provision'] == [
        ['art:1'], ['art:1а'], ['art:2'], ['par:1'], ['par:2'], ['q1', 'par:9'], ['q2', 'par:9']]
    assert [p['kind'] for p in ps[:6]] == ['preamble', 'heading', 'provision', 'provision', 'heading', 'provision']
    assert rows[1].split() == 'Глава първа. ОБЩИ ПОЛОЖЕНИЯ'.split()
    assert rows[5].strip() == 'Чл. 2. (Отм.)'
    assert rows[9].strip().endswith('Чл. 4. Изключение.“')
    assert ps[3]['label'] == 'Чл. 1а.'
    assert 'КЪМ ЗАКОНА' in rows[10]


def test_split_section_and_sole_paragraph():
    text = '''МИНИСТЕРСТВО
ПРАВИЛНИК
за устройството и дейността
Раздел
I
Общи положения
Чл. 1.
Разпоредба.
Чл. 2.
Разпоредба.
Заключителна разпоредба
Параграф единствен.
Норма.'''
    ps, rows = parse(text, 'pravilnik/2003/dv024-1000/full-text.md')
    assert [p.get('label') for p in ps if p['kind'] == 'provision'] == ['Чл. 1.', 'Чл. 2.', 'Параграф единствен.']
    assert rows[1] == 'Раздел\nI\nОбщи положения'


@pytest.mark.parametrize('changes', [dict(_members={'art:2': None}), dict(label_raw='Друг'),
                                     dict(path=['art:1']), dict(context=[]), dict(form=True)])
def test_flat_host_only(changes):
    assert not [p for p in parse(**changes)[0] if 'path' in p]


@pytest.mark.parametrize('old,new', [
    ('Чл. 2.', 'Чл. 5.'), ('Чл. 2.', 'Чл. 1.'), ('Чл. 1а.', 'Чл. 3а.'),
    ('Чл. 1.', '§ 1. Създават се:\nЧл. 1.'), ('ОБЩИ ПОЛОЖЕНИЯ', '„ОБЩИ ПОЛОЖЕНИЯ'),
    ('Чл. 2.', 'се изменя така:\nЧл. 2.'), ('за пример', 'за изменение на закона'),
    ('Чл. 1а.', 'Приложение към чл. 1\nЧл. 1а.'), ('Чл. 2.', 'Чл. 2, ал. 5'),
    ('§ 2.', '§ 1.')])
def test_not_a_main_series(old, new):
    assert not [p for p in parse(LAW.replace(old, new))[0] if 'path' in p]


def test_chapter_then_repeated_mixed_case_article_captions():
    text = '''ЗАКОН ЗА ЗАЛОЗИТЕ
Глава първа.
ОБЩИ ПОЛОЖЕНИЯ
Предмет
Чл. 1. Този закон урежда отношенията.
Определения
Чл. 2. Правило.
Действие
Чл. 3. Друго правило.
Чл. 3а1. (Отм.)'''
    ps, rows = parse(text)
    assert rows[1] == 'Глава първа.\nОБЩИ ПОЛОЖЕНИЯ'
    assert rows[2].startswith('Предмет\nЧл. 1.')
    assert rows[3] == 'Определения\nЧл. 2. Правило.'
    assert ps[-1]['path'] == ['art:3а1']


def test_only_dated_heading_extents_not_operative_numbers():
    assert not parse(LAW.replace('ОБЩИ ПОЛОЖЕНИЯ', 'ОБЩИ ПОЛОЖЕНИЯ\n(1) Правило.'))[0]


@pytest.mark.parametrize('heading', [
    'ДОПЪЛНИТЕЛНИ РАЗПОРЕДБИ (Загл. изм. - ДВ, бр. 54 от 2012 г., в сила от 17.07.2012 г.)',
    'ДОПЪЛНИТЕЛНИ РАЗПОРЕДБИ (Нови - ДВ, бр. 63 от 1994 г.)',
    'ПРЕХОДНИ И ЗАКЛЮЧИТЕЛНИ\nРАЗПОРЕДБИ'])
def test_final_heading_with_editorial_history_or_line_break(heading):
    ps, rows = parse(LAW.replace('Допълнителни разпоредби', heading))
    assert rows[6].strip() == heading
    assert ps[6]['kind'] == 'heading'
    assert ps[7]['path'] == ['par:1']


@pytest.mark.parametrize('end', [' към Закона за деноминация на лева',
                                 '\nкъм Закона за изменение и допълнение\nна Закона за далекосъобщенията'])
def test_truncated_dated_cross_act_extract_is_a_heading_not_the_last_paragraph(end):
    note = 'ПРЕХОДНИ И ЗАКЛЮЧИТЕЛНИ РАЗПОРЕДБИ' + end + '\n(ДВ, бр. 20 от 1999 г.)'
    ps, rows = parse(LAW + '\n' + note)
    assert ps[-2]['path'] == ['q2', 'par:9']
    assert ps[-1]['kind'] == 'heading'
    assert rows[-1] == note


@pytest.mark.parametrize('tail', ['ПРЕХОДНИ РАЗПОРЕДБИ', 'Преходни разпоредби към Закона\nПравило.',
                                  'Преходни разпоредби към Закона\nПравило.\n(ДВ, бр. 20 от 1999 г.)'])
def test_no_undated_or_operational_stub(tail):
    assert not parse(LAW + '\n' + tail)[0]


@pytest.mark.parametrize('term', ['„Регламент (ЕС) № 2/2014";', '„Регламент (ЕС) № 2/2014”.'])
def test_inline_name_with_local_close(term):
    ps, _ = parse(LAW.replace('отношенията.', 'отношенията, наричан по-нататък ' + term))
    assert ['art:2'] in [p.get('path') for p in ps]
    assert ['art:3'] not in [p.get('path') for p in ps]


@pytest.mark.parametrize('replacement', [
    'думите "длъжността" се заменят с "дирекция "Служба по заетостта".',
    'накрая се добавя "в съответната дирекция "Бюро по труда".',
])
def test_nested_name_at_end_of_replacement(replacement):
    ps, rows = parse(LAW.split('§ 2.')[0] + '§ 2. В чл. 3 ' + replacement + '\n§ 3. Ново правило.')
    assert rows[-2].strip().endswith(replacement)
    assert ps[-1]['path'] == ['par:3']


@pytest.mark.parametrize('quote,end', [('„', '“'), ('"', '"')])
def test_continued_insertion_around_quoted_name(quote, end):
    ps, rows = parse(LAW.split('§ 2.')[0] + '§ 2. Създава се нов параграф:\n' + quote +
                     '§ 3. В чл. 3 се добавя "дирекция "Бюро по труда".\n§ 4. Ново правило.' + end +
                     '\n§ 3. Срокове.')
    assert rows[-2].startswith('§ 2.') and '§ 4.' in rows[-2]
    assert ps[-1]['path'] == ['par:3']


@pytest.mark.parametrize("definition", [
    '13. "Договор с клауза "условие" е договор, сключен вчера.',
    '§ 2. Законът влиза в сила от деня на обнародването му в "Държавен вестник", '
    'с изключение на § 1 относно заличаването на думите "или "специалист", които влизат в сила утре.',
])
def test_nested_definition_or_deletion_before_new_excerpts(definition):
    text = LAW.split('Преходни и З')[0] + definition + '\nПреходни разпоредби към Закона за пример\n§ 61. Допълнение.'
    ps, rows = parse(text)
    assert ps[-1].get('path') == ['q1', 'par:61']
    assert rows[-2].startswith('Преходни разпоредби')


@pytest.mark.parametrize('numbers', [[''], [' № 1', ' № 2']])
def test_terminal_annexes_after_transitional_paragraph(numbers):
    text = LAW + ''.join('\nПриложение' + n + ' към чл. 3, т. 1 (Ново – ДВ, бр. 1)\nСписък\n1. Данни.'
                        for n in numbers)
    ps, rows = parse(text)
    assert [p['kind'] for p in ps[-len(numbers):]] == ['annex'] * len(numbers)
    assert ps[-len(numbers)-1]['path'] == ['q2', 'par:9']
    for p, t in zip(ps[-len(numbers):], rows[-len(numbers):]):
        assert [c['kind'] for c in p['children']] == ['heading', 'note']
        assert t.startswith('Приложение') and t.endswith('1. Данни.')


@pytest.mark.parametrize('tail', [
    'Приложение към чл. 1 (Ново - ДВ, бр. 1)',
    'Приложение № 2 към чл. 1\nТекст.', 'Приложение към чл. 1\nЧл. 1. Образец.',
    'Приложение към чл. 1\nТекст.\n§ 10. Друг текст.',
    'Приложение към чл. 1 се отменя.\nОснование.',
    'Приложение № 1 към чл. 1\nКод.\nПриложение № 1 към чл. 2\nДруго.',
])
def test_no_speculative_or_incomplete_attachment(tail):
    assert not parse(LAW + '\n' + tail)[0]


@pytest.mark.parametrize('prefix', ['', '(*)'])
def test_new_act_extract_after_transitional_clause(prefix):
    ps, rows = parse(LAW + '\n' + prefix + 'ЗАКОН за изменение и допълнение на Закона за пример '
                     '(ДВ, бр. 59 от 2013 г., в сила от 5.07.2013 г.) ..........\n§ 3. Промяна.')
    assert ps[-1].get('path') == ['q3', 'par:3']
    assert rows[-2].startswith(prefix + 'ЗАКОН')


@pytest.mark.parametrize('title', ['ЗАКОН за изменение на Указа',
                                   'ЗАКОН за изменение на Закона се приема.'])
def test_no_implicit_act_extract(title):
    assert not parse(LAW + '\n' + title + '\n§ 4. Промяна.')[0]


@pytest.mark.parametrize('sep', [' ', '\n'])
def test_supplementary_and_final_title_before_paragraph_one(sep):
    title = 'ДОПЪЛНИТЕЛНИ И ЗАКЛЮЧИТЕЛНИ' + sep + 'РАЗПОРЕДБИ'
    ps, rows = parse(LAW.split('Допълнителни')[0] + title + '\n§ 1. Отменят се:\n1. Точка 5.')
    assert [p.get('path') for p in ps[-3:]] == [['art:2'], None, ['par:1']]
    assert ps[-2]['kind'] == 'heading' and rows[-2].strip() == title


def test_application_of_civil_law_is_an_article_caption_not_an_attachment():
    text = '''ЗАКОН за пример
Чл. 1. Условия.
Форма
Чл. 2. Договорът се сключва в писмена форма.
Приложение на гражданското законодателство
Чл. 3. Правило.
Прекратяване
Чл. 4. Срок.'''
    ps, rows = parse(text)
    assert ps[-2]['path'] == ['art:3'] and ps[-2]['label'] == 'Чл. 3.'
    assert rows[-2] == 'Приложение на гражданското законодателство\nЧл. 3. Правило.'
    for wrong in (text.replace('гражданското законодателство', 'Конвенцията'),
                  text.replace('Форма\n', '').replace('Прекратяване\n', ''),
                  text.replace('Чл. 3.', 'Списък\nЧл. 3.')):
        assert not parse(wrong)[0]


@pytest.mark.parametrize('heading', [
    'Раздел I Търговски пълномощници Прокурист (търговски управител)',
    'Раздел ХI Търговска тайна (Загл. ново - ДВ, бр. 103 от 1993 г.)\nОбхват',
    'Раздел IIa (Нов – ДВ, бр. 105 от 2016 г.)\nПомощник-синдик',
    'Раздел III Акции Номинална стойност на акциите.Купюри',
    'Глава петнадесета "а" (Нова – ДВ, бр. 66 от 2023 г.)\nОБЩИ ПОЛОЖЕНИЯ',
    'ЧАСТ ТРЕТА (Нова - ДВ, бр. 83 от 1996 г.)\nТЪРГОВСКИ СДЕЛКИ',
    'Глава тридесет и осма (Предишна глава тридесет и четвърта - ДВ, бр. 83 от 1996 г.)\nПРАВИЛА',
    'Глава тридесет и втора ЧЕК',
    'Глава петдесет и първа (Предишна глава четиридесет и седма - ДВ, бр. 83 от 1996 г.)\n'
    'ВЪЗСТАНОВЯВАНЕ В ПРАВА (Загл. изм. - ДВ, бр. 38 от 2006 г.)',
    'Раздел IIб\nПРАВИЛА',
])
def test_annotated_division_is_not_an_article_caption(heading):
    ps, rows = parse('ЗАКОН за пример\nЧл. 1. Условия.\nСрок\nЧл. 2. Един ден.\n'
                     'Форма\nЧл. 3. Писмена.\n' + heading + '\nЧл. 4. Правило.')
    assert rows[-3:] == ['Форма\nЧл. 3. Писмена.', heading, 'Чл. 4. Правило.']
    assert ps[-2]['kind'] == 'heading' and ps[-2]['role'] == 'division_heading'
    assert ps[-1]['path'] == ['art:4']


@pytest.mark.parametrize('continuation', [
    'Раздел IV от глава първа се отменя.',
    'Раздел IV Нов текст\n(1) Условие.',
    'Раздел IV Нов текст\nТова е текст.',
    'Раздел IV Нов текст\nПриложно поле:',
    '„Първи ред\nРаздел IV Нов текст\nПоследен ред.“',
])
def test_division_requires_article_context(continuation):
    ps, rows = parse('ЗАКОН за пример\nЧл. 1. Правило.\n' + continuation + '\nЧл. 2. Срок.')
    assert not any(p['kind'] == 'heading' for p in ps)
