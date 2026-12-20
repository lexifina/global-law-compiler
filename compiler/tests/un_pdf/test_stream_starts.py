"""Treaty article runs in different scripts: raw labels, stream guards and ends."""
from test_page_matter import tree, page, BODY
from compiler.frontends.un_pdf import adapter as M
import pytest


RU = 'Настоящее соглашение применяется на территории договаривающихся государств.'


def provisions(leaves):
    return [(n['label_raw'], n['ext']['number']) for n, _ in leaves if n['kind'] == 'provision']


@pytest.mark.parametrize('a,b', [('Статья 1', 'Статья 2'), ('Статья первая', 'Статья 2'),
                                 ('СТАТЬЯ I', 'СТАТЬЯ II'), ('Статья 1. Цели', 'Статья 2. Область действия')])
def test_numbered_displays(a, b):
    leaves = tree(page('    ' + a, RU, '', '    ' + b, RU))
    assert provisions(leaves) == [(a.split('.')[0], 1), (b.split('.')[0], 2)]
    assert [t for n, t in leaves if n['kind'] == 'provision'] == [a + '\n' + RU, b + '\n' + RU]
    assert not M.textless(a.encode())


def test_independent_alternating_runs():
    leaves = tree(page('  Article 1', BODY), page('  Статья 1', RU),
                  page('  Article 2', BODY), page('  Статья 2', RU))
    assert provisions(leaves) == [('Article 1', 1), ('Статья 1', 1), ('Article 2', 2), ('Статья 2', 2)]
    assert all(('Статья' in t) == (RU in t) for _, t in leaves)


@pytest.mark.parametrize('boundary,kind', [
    ('В УДОСТОВЕРЕНИЕ ЧЕГО представители подписали Соглашение.', 'unparsed'),
    ('Совершено в Вене 14 декабря.', 'unparsed'),
    ('ПРИЛОЖЕНИЕ I', 'unparsed'), ('Приложение 11', 'unparsed'),
    ('ГЛАВА II. ПРИМЕНЕНИЕ', 'heading'), ('Раздел 2', 'heading'), ('ЧАСТЬ ПЕРВАЯ', 'heading')])
def test_display_or_attestation_ends_run(boundary, kind):
    leaves = tree(page('Статья 1', RU, '', 'Статья 2', RU, '', '   ' + boundary, RU))
    assert len(provisions(leaves)) == 2
    assert [n['kind'] for n, t in leaves if boundary in t] == [kind]


def test_six_uses_both_neighbours():
    lead = [s for i in range(1, 6) for s in (f'Статья {i}', RU, '')]
    leaves = tree(page(*lead, '    Статья б', RU, '', 'Статья 7', RU))
    assert provisions(leaves)[-2:] == [('Статья б', 6), ('Статья 7', 7)]
    assert [n['label_raw'] for n, _ in leaves if n['ext'].get('number_repaired')] == ['Статья б']
    for seq in [(*lead, 'Статья б', RU), (*lead[:9], 'Статья б', RU, 'Статья 5', RU),
                (*lead, 'Статья б', RU, 'Статья б', RU, 'Статья 7', RU)]:
        assert not any(n['ext'].get('number_repaired') for n, _ in tree(page(*seq)))


@pytest.mark.parametrize('line', ['Статья 2 данного документа', 'Статья 2, пункт 4',
                                  'Статья 2 - Аннулировать и заменить', 'СТАТЬЯ 2            Статья 2',
                                  'Совершено в полном соответствии с правилами.', 'Приложение 11 к документу'])
def test_reference_and_amendment_not_a_display(line):
    leaves = tree(page('Статья 1', RU, line, RU, '', 'Статья 2', RU))
    assert provisions(leaves) == [('Статья 1', 1), ('Статья 2', 2)]
    assert line in next(t for n, t in leaves if n['kind'] == 'provision')


def test_orphan_and_compact_contents_are_not_runs():
    assert not provisions(tree(page('Статья 1', RU)))
    assert not provisions(tree(page('СОДЕРЖАНИЕ', 'Статья 1. Цели', 'Статья 2. Порядок', 'Статья 3. Сроки')))
