"""A draft and its reasons in separate, co-located source members."""
import pytest

from compiler.frontends.repo_prov import embedded as em, folder


BILL = '''ПРЕДЛОГ
З А К О Н
О ИЗМЕНАМА ЗАКОНА О ЕВИДЕНЦИЈИ
Члан 1.
Мења се назив.
Члан 2.
Овај закон ступа на снагу осмог дана од дана објављивања.'''
MEMO = '''ОБРАЗЛОЖЕЊЕ
I. УСТАВНИ ОСНОВ ЗА ДОНОШЕЊЕ ЗАКОНА
Уставни основ је утврђен законом.
II. РАЗЛОЗИ ЗА ДОНОШЕЊЕ ЗАКОНА
Разлози.
III. ОБЈАШЊЕЊЕ ПОЈЕДИНАЧНИХ РЕШЕЊА
Члан 1. Предлога закона мења назив.
Члан 2. уређује ступање на снагу.
IV. ПРОЦЕНА ФИНАНСИЈСКИХ СРЕДСТАВА
Нису потребна средства.'''
SURVEY = '''V. ПРЕГЛЕД ОДРЕДАБА ЗАКОНА КОЈЕ СЕ МЕЊАЈУ
Члан 8.
Ранији назив.
Члан 9. Нова одредба.'''
FORM = '''ОБРАЗАЦ ИЗЈАВЕ О УСКЛАЂЕНОСТИ ПРОПИСА
1. Овлашћени предлагач:
Члан 3. Није применљиво.'''
TABLE = 'ТАБЕЛА УСКЛАЂЕНОСТИ\n1. Назив прописа'
ROOT = 'predlog/14/123-24/'


def parse(text, bill=BILL, *, unit='n:rs', root=ROOT, sibling=ROOT, flag=None,
          other=None, name='obrazlozenje.md', extra=False, key='obrazlozenje', last=True):
    A, B = folder.as_text((text+'\n').encode()), folder.as_text(bill.encode())
    f, g = root+name, sibling+'tekst.md'
    c, d = dict(file=f, path=[key]), dict(file=g, path=['text'])
    if flag:
        c[flag] = True
    if other:
        d[other] = True
    files = [(f, None, None, None, A, None), (g, None, None, None, B, None)]
    if extra:
        files.append(files[-1])
    ix = em._member_index(files, {f: [c], g: [d]}, unit)
    pieces = em.split_file(A, 0, len(A)-1, 'provision', dict(c, _members=ix), unit=unit, last=last) or []
    if pieces:
        assert em._covers(A, 0, len(A)-1, pieces)
    return [(p['kind'], p.get('role'), A[p['s']:p['e']].decode()) for p in pieces]


@pytest.mark.parametrize('sep', ['\n', '\r\n'])
@pytest.mark.parametrize('title', ['ОБРАЗЛОЖЕЊЕ', 'О Б Р А З Л О Ж Е Њ Е'])
def test_companion_reasons_and_comparative_text(title, sep):
    memo = MEMO.replace('ОБРАЗЛОЖЕЊЕ', title)
    t = '\n\n'.join([memo, SURVEY, FORM, TABLE])
    parts = parse(t.replace('\n', sep))
    assert [k for k, _, _ in parts] == ['note']*6 + ['quote', 'note', 'note']
    assert all(r == 'explanatory_note' for _, r, _ in parts[:6])
    assert parts[0][2] == title
    assert parts[3][2].endswith('Члан 2. уређује ступање на снагу.')
    assert parts[5][2] == SURVEY.splitlines()[0]
    assert parts[6][2] == SURVEY.split('\n', 1)[1]
    assert parts[7][2] == FORM and parts[8][2] == TABLE


def test_reasons_not_a_provision_even_without_survey():
    parts = parse(MEMO, BILL.replace('ПРЕДЛОГ\nЗ А К О Н', 'П Р Е Д Л О Г З А К О Н'))
    assert len(parts) == 5 and all(k == 'note' for k, _, _ in parts)
    assert parts[-1][2].endswith('Нису потребна средства.')


@pytest.mark.parametrize('kw', [dict(unit='l:rs'), dict(sibling='predlog/11/123-24/'), dict(extra=True),
                               dict(name='tekst2.md'), dict(key='art:3'), dict(last=False),
                               dict(root='zakon/', sibling='zakon/'),
                               *[dict(flag=f) for f in ['contents', 'form', 'context', 'join', 'reserved']],
                               *[dict(other=f) for f in ['contents', 'form', 'context', 'join', 'reserved']]])
def test_unbound_or_marked_member(kw):
    assert not any(role == 'explanatory_note' for _, role, _ in parse(MEMO, **kw))


@pytest.mark.parametrize('bill', [BILL[8:], BILL.replace('Члан 2.', 'Члан 4.'), BILL.split('Овај')[0],
                                  BILL.replace('Члан 1.', 'Члан 1. Назив'), BILL+'\nПРИЛОГ'])
def test_require_bill_opening_and_return(bill):
    assert not any(role == 'explanatory_note' for _, role, _ in parse(MEMO, bill))


@pytest.mark.parametrize('text', [MEMO.split('\n', 1)[1], MEMO.replace('III.', 'V.'), MEMO.replace('РАЗЛОЗИ', 'ОДРЕДБЕ'),
                                  MEMO+'\nПРЕДЛОГ\nЗАКОН\nЧлан 1.', MEMO+'\nПРИЛОГ 1',
                                  MEMO+'\n'+SURVEY.splitlines()[0], MEMO+'\n'+FORM+'\n'+SURVEY])
def test_unproven_notes_or_mixed_frames(text):
    assert not any(role == 'explanatory_note' for _, role, _ in parse(text))


def test_wrapped_comparison_title_and_mixed_script_declaration():
    title = 'ПРЕГЛЕД ОДРЕДАБА ЗАКОНА О ЕВИДЕНЦИЈИ\nКОЈЕ СЕ МЕЊАЈУ, ОДНОСНО\nДОПУЊУЈУ'
    extract = 'IV ОБРАЗАЦ УПИСА\nЧлан 4.\nУпис.'
    form = 'ИЗЈАВA О УСКЛАЂЕНОСТИ ПРОПИСА\n1. Овлашћени предлагач:'
    parts = parse('\n'.join([MEMO, title, extract, form]))
    assert [(k, t) for k, _, t in parts[-3:]] == [('note', title), ('quote', extract), ('note', form)]


@pytest.mark.parametrize('tail', ['Прилог 1. ИЗВЕШТАЈ', 'ПРЕГЛЕД ОДРЕДАБА ЗАКОНА О УПИСУ\nЧлан 1. Текст.',
                                  'ТАБЕЛЕ УСКЛАЂЕНОСТИ ЗА Директиву', 'ПРЕГЛЕД ОДРЕДБЕ ЗАКОНА',
                                  'Члан 3.\nОвај закон ступа на снагу сутра.', 'З А К О Н\nО НАЗИВУ'])
def test_unresolved_trailing_material(tail):
    assert not any(role == 'explanatory_note' for _, role, _ in parse(MEMO+'\n'+tail))
