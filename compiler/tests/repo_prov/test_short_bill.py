"""Short amendments use the final article for commencement, not a subscription."""
import pytest

from compiler.frontends.repo_prov import embedded as em, folder


TITLE = 'П Р Е Д Л О Г\nЗ А К О Н\nО ИЗМЕНИ ЗАКОНА О ЕВИДЕНЦИЈИ'
LAW = 'У Закону о евиденцији („Службени гласник РС”, број 11/17) у члану 4. '
CHANGE = LAW + 'речи: „три дана” замењују се речима: „пет дана”.'
REPLACE = LAW + 'став 2. мења се и гласи:'
EFFECT = 'Овај закон ступа на снагу осмог дана од дана објављивања у „Службеном гласнику Републике Србије”.'
SOURCE = '\n'.join([TITLE, 'Члан 1.', CHANGE, 'Члан 2.', EFFECT])
TEXT = 'predlog/13/123-23/tekst.md'
REASONS = TEXT.replace('tekst', 'obrazlozenje')


def parse(text, *, unit='n:rs', at_end=True, sibling=REASONS, flag=None, reasons='ОБРАЗЛОЖЕЊЕ\nРазлози.'):
    A = folder.as_text((text + '\n').encode())
    c = dict(file=TEXT, path=['text'])
    if flag:
        c[flag] = True
    files = [(TEXT, None, None, None, A, None), (sibling, None, None, None, reasons.encode(), None)]
    idx = em._member_index(files, {TEXT: [c], sibling: [dict(file=sibling, path=['obrazlozenje'])]}, unit)
    parts = em.split_file(A, 0, len(A)-1, 'provision', dict(c, _members=idx), unit=unit, last=at_end) or []
    if parts:
        assert em._covers(A, 0, len(A)-1, parts)
    return [(p['kind'], p.get('path'), p.get('label'), A[p['s']:p['e']].decode()) for p in parts]


@pytest.mark.parametrize('sep', ['\n', '\r\n'])
@pytest.mark.parametrize('change', [CHANGE, LAW+'став 2. брише се.', CHANGE.replace('”', 'ˮ')])
def test_two_printed_articles(sep, change):
    assert parse(SOURCE.replace(CHANGE, change).replace('\n', sep)) == [
        ('preamble', None, None, TITLE), ('provision', ['art:1'], 'Члан 1.', 'Члан 1.\n'+change),
        ('provision', ['art:2'], 'Члан 2.', 'Члан 2.\n'+EFFECT)]


@pytest.mark.parametrize('body', ['„Рок је пет дана.”.', '„Рок је пет дана.”'])
def test_replacement_before_commencement(body):
    assert parse(SOURCE.replace(CHANGE, REPLACE+'\n'+body)) == [
        ('preamble', None, None, TITLE), ('provision', ['art:1'], 'Члан 1.', 'Члан 1.\n'+REPLACE),
        ('quote', None, None, body), ('provision', ['art:2'], 'Члан 2.', 'Члан 2.\n'+EFFECT)]


@pytest.mark.parametrize('old,new', [
    ('ИЗМЕНИ', 'ПОТВРЂИВАЊУ'), ('Члан 2.', 'Члан 4.'), ('Члан 2.', 'Члан 2. став 2.'),
    ('Службени гласник', 'Пример'), ('објављивања', 'потписивања'), ('замењују', 'наводе'),
    ('речи: „три дана”', 'према извештају'), ('„пет дана”', 'из извештаја'),
    (CHANGE, CHANGE+' ПРИЛОГ.'), (CHANGE, CHANGE+' Члан 3. Нови назив.'),
    ('три дана”', 'три дана'), (EFFECT, EFFECT+'\nПРИЛОГ'), (CHANGE, REPLACE+'\n„Текст.'),
    (CHANGE, REPLACE+'\n„Рок.”\nПРИЛОГ\n„Остало.”'), (CHANGE, REPLACE+'\nЧлан 6. Рок је пет дана.'),
    (CHANGE, CHANGE+'\nОБРАЗАЦ'), (CHANGE, '„'+CHANGE), (CHANGE, REPLACE+'\n„ПРИЛОГ\nТекст.”')])
def test_not_a_proven_pair(old, new):
    assert not any(p[1] == ['art:2'] for p in parse(SOURCE.replace(old, new)))


@pytest.mark.parametrize('options', [dict(unit='s:rs'), dict(sibling='obrazlozenje.md'), dict(at_end=False),
                                     dict(reasons='ДРУГИ ДОКУМЕНТ'), *[dict(flag=k) for k in
                                     ('form', 'contents', 'context', 'join', 'reserved', 'label_raw')]])
def test_requires_matched_members(options):
    assert not any(p[1] == ['art:2'] for p in parse(SOURCE, **options))
