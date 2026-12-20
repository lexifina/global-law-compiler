"""Resolution and attached regulations: paragraph style can change at the annex."""
import pytest
from compiler.frontends.landact import series
from .test_ordinals import read


ACT = ('UCHWAŁA NR 3\n## § 1.\nUstala się regulamin.\n## § 2.\n'
       'Wykonanie uchwały powierza się zarządowi.\n## § 3.\nUchwała wchodzi w życie.\n')
ANN = 'Załącznik do Uchwały Nr 3\nREGULAMIN\nRozdział I\nPostanowienia ogólne\n'


@pytest.mark.parametrize('first', ['§1', '## § 1.'])
@pytest.mark.parametrize('sep', [' ', '', '  '])
@pytest.mark.parametrize('ending', ['', '## § 5.\nStatut określa tryb postępowania.\n'])
def test_markdown_to_plain(first, sep, ending):
    doc = (ACT + ANN + first + '\n1. Regulamin określa zasady.\n    §' + sep + '2\n\nOśrodek działa.\n'
           'Rozdział II\nZadania\n§3\n1.Organizację określa statut.\n  § 4\nŁączny koszt wynosi 100 zł.\n' + ending)
    rows = read('l:pl-sample', doc)
    marks = [(l, t.strip()) for k, l, t in rows if k == 'provision']
    assert [l for l, _ in marks] == ['§ 1.', '§ 2.', '§ 3.', first.removeprefix('## '),
                                    '§' + sep + '2', '§3', '§ 4'] + ['§ 5.'] * bool(ending)
    assert marks[4][1].endswith('Ośrodek działa.')
    assert any(k in ('division', 'heading') and 'Rozdział II' in t for k, _, t in rows)


@pytest.mark.parametrize('head', ['Rozdział 4.', 'ROZDZIAŁ IV.', 'DZIAŁ II.'])
@pytest.mark.parametrize('title', [
    '1. Organizacja wewnętrzna oraz tryb pracy organów Gminy.',
    'Granice i sposoby zagospodarowania terenów objętych ochroną,\n\nna podstawie innych przepisów,\n'
    'a także terenów górniczych i obszarów zalewowych oraz terenów\n   wyróżnionych w planie\n   województwa',
])
def test_wrapped_chapter(head, title):
    doc = ACT + ' ' * 42 + head + '\n' + title + '\n## § 4.\nOkreśla się zasady.\n'
    rows = read('l:pl-sample', doc)
    assert not any(k == 'provision' and head in t for k, _, t in rows)
    assert any(k in ('division', 'heading') and head in t for k, _, t in rows)


@pytest.mark.parametrize('prefix,nums,body', [
    (ACT, [1, 2, 3], 'Treść.'), (ACT + ANN, [1, 2], 'Treść.'), (ACT + ANN, [2, 3, 4], 'Treść.'),
    (ACT + ANN, [1, 3, 4], 'Treść.'), (ACT + ANN, [1, 2, 3], 'ust. 2 stosuje się'),
    (ACT + ANN, [1, 2, 3], 'Tekst               § 7. Inne'), (ANN, [1, 2, 3], 'Treść.'),
    (ACT + ANN, [1, 2, 3], 'Tekst ........... 10'),
])
def test_no_reference_or_table_run(prefix, nums, body):
    doc = prefix + ''.join(f'§{n}\n{body}\n' for n in nums)
    for country in ['pl', 'de']:
        assert not list(series.read(doc.splitlines(), country, True))


@pytest.mark.parametrize('line', ['Uchwały, o jakich mowa w § 8 ust. 2',
                                  '1. Stypendium      szkolne przyznane w formie świadczenia',
                                  'Pracownik wyznaczony przez zarząd             w uzgodnieniu z',
                                  '\n' * 8 + '1.   Otwarcie sesji następuje po wypowiedzeniu:',
                                  '1. Po wyczerpaniu porządku obrad prowadzący ogłasza „ Zamykam ....'])
def test_justified_paragraph_after_established_series(line):
    tail = ''.join(f'§{i}\nTreść.\n' for i in range(1, 5)) + f'§ 5\n{line}\n§ 6\nTreść.'
    rows = read('l:pl-sample', ACT + ANN + tail)
    assert [l for k, l, _ in rows if k == 'provision'][-2:] == ['§ 5', '§ 6']


@pytest.mark.parametrize('line', ['1. Koszt               § 7. Tekst', 'Treść ... 10',
                                  'Treść             Załącznik nr 2', 'ust. 2 stosuje się'])
def test_justification_guard(line):
    tail = ''.join(f'§{i}\nTreść.\n' for i in range(1, 5)) + f'§ 5\n{line}\n§ 6\nTreść.'
    assert len(list(series.read((ACT + ANN + tail).splitlines(), 'pl', True))) == 4


def test_inline_chapter_before_markdown():
    head = 'Rozdział 5. Zasady i tryb działania Komisji Rewizyjnej.'
    rows = read('l:pl-sample', ACT + head + '\n## § 4.\nTreść.\n')
    assert any(k in ('division', 'heading') and head in t for k, _, t in rows)
