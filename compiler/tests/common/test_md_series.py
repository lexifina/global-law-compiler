"""common.md_series: provision markers read from markdown headings (F1, wave 2). Lines are from land-act,
repository-act and repository-provision documents of the wave-2 samples."""
import pytest
from compiler.frontends.common import md_series as M


@pytest.mark.parametrize('line, kind, n, suffix', [
    ('## 1.', '', 1, ''), ('## 1. Allgemeines', '', 1, ''), ('## I. Zweckbestimmung', 'roman', 1, ''),
    ('## XIV. Inkrafttreten', 'roman', 14, ''), ('## Článok 1', 'clanok', 1, ''), ('## Члан 3', 'clan', 3, ''),
    ('# Članak 1.', 'clan', 1, ''), ('## 1-modda. Maqsad', 'modda', 1, ''), ('### 1 §', 'par', 1, ''),
    ('## § 3a', 'par', 3, 'a'), ('## Section 2', 'sec', 2, ''), ('## Art. 1º', 'art', 1, ''),
    ('###### ARTICULO 2º.', 'art', 2, ''),
    ('## Art, 6° - Texto', 'art', 6, ''), ('## Điều 1.Tạp chí', 'dieu', 1, ''), ('## Pasal 71', 'pasal', 71, ''),
    ('#### 1 straipsnis. Įstatymo paskirtis', 'straipsnis', 1, ''), ('## 1. gr.', 'gr', 1, ''),
])
def test_markers(line, kind, n, suffix):
    m = M.marker(line)
    assert (m.kind, m.n, m.suffix) == (kind, n, suffix)


@pytest.mark.parametrize('line', [
    '## 72', '## 1.1 Allgemeine Veranstaltungen', '## IX.I. Allgemeines', '## SECTION 2.702', '## Sec. 20-141-11. X',
    '## 9-10.01', '## 635-X-7-.01 Repayment Terms', '## “Sec. 162-202. Vehicle requirements.', '## Díl 1',
    '## Hoofdstuk 1. Wijziging', '## Chapter 2', '## PART I Title', '## Příloha č. 1', '## Section A. Statutory',
    '## Ausnahmen', '## 부 칙', 'Article 1', '## II MANDATE', '## §    4.', '## ARTÍCULO        8.    SANCIONES.', '## Pasal 2 ayat (2)', '## § 2. ust. 2',
])
def test_not_markers(line):
    assert M.marker(line) is None


def test_plain_opener():
    assert M.marker('ARTÍCULO 7. PROHIBICIONES', md=False).n == 7
    assert M.marker('Short title', md=False) is None


def test_follows():
    a = M.marker('## § 3')
    assert M.follows(a, M.marker('## § 3a')) and M.follows(a, M.marker('## § 4'))
    assert M.follows(M.marker('## § 3a'), M.marker('## § 4'))
    assert not M.follows(a, M.marker('## § 3')) and not M.follows(a, M.marker('## § 6'))
    assert M.follows(a, M.marker('## § 6'), gap=2)


def test_missed_needs_the_next_provision():
    body = ['## Art. 1', 'a', '## Art. 2', 'b', '## Art. 3', 'c']
    assert M.missed(body, 0, 4, M.marker(body[0]), M.marker(body[4])) == [2]
    assert M.missed(body, 0, 4, M.marker(body[0]), M.marker('## Art. 4')) == []
    assert M.missed(body, 0, 4, M.marker(body[0]), None) == []


def test_whole_series_restart_needs_annex():
    body = ['Intro', '## 1.', 'a', '## 2.', 'b', 'SCHEDULE', '## 1.', 'c', '## 2.', 'd']
    run = M.whole_series(body, 0, lambda t: t == 'SCHEDULE')
    assert [i for i, _ in run] == [1, 3, 5] and run[-1][1] is None
    assert M.whole_series(body, 0, lambda t: False) is None


def test_whole_series_gap_refuses():
    assert M.whole_series(['## 1.', 'a', '## 3.', 'b'], 0) is None


def test_whole_series_tie_refuses():
    assert M.whole_series(['## 1.', 'x', '## § 1', '## 2.', '## § 2'], 0) is None


def test_article_designator_outranks_other_counts():
    # 'Art. 1º' over '§ 1º', '§ 2º': the paragraphs of one article are no count of provisions
    assert M.whole_series(['Art. 1º', 'Texto.', '## § 1º Um.', '## § 2º Dois.'], 0, plain=True) is None
    run = M.whole_series(['## 1.', 'x', '## Článok 1', '## 2.', '## Článok 2'], 0)
    assert [m.kind for _, m in run] == ['clanok', 'clanok']


def test_plain_lines():
    body = ['Capitolul I', 'Articolul 1. Obiectul', 'a', 'Articolul 2. Poliţia', 'b']
    assert [i for i, _ in M.whole_series(body, 0, plain=True)] == [1, 3]
    assert M.whole_series(body, 0) is None
    assert M.whole_series(['Art. 1,', 'Art. 2'], 0, plain=True) is None
    assert M.division_line('Capitolul I DISPOZIŢII GENERALE') and M.division_line('II. ПОСЕБАН ДЕО')
    assert not M.division_line('Articolul 1. Obiectul') and not M.division_line('I. Zweckbestimmung der Anlage')
