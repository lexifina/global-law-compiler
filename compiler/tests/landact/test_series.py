"""Rejoin visibly consecutive displays without inventing boundaries on references."""
import pytest

from .test_branch_labels import readings


def paths(body, country):
    return [p for p, _ in readings(body, 'l:' + country + '-example')]


def test_marked_article_without_stop_in_series():
    text = ('## Điều 1. Nội dung.\n## Điều 2. Nội dung.\n## Điều 3\n'
            '1. Nội dung.\n2. Nội dung.\n## Điều 4. Nội dung.')
    assert readings(text, '2:vn-example') == [('art:' + str(n), 'Điều ' + str(n)) for n in range(1, 5)]


def test_unmarked_wrapped_reference_is_not_a_display():
    text = '## Điều 1. Nội dung.\ntại\nĐiều 2\ncủa Luật này.\n## Điều 2. Nội dung.'
    assert readings(text, '2:vn-example') == [('art:1', 'Điều 1'), ('art:2', 'Điều 2')]


def test_ordinals_with_expanded_space():
    text = 'Art. 1º)FIJASE el plazo.\nArt. 2º) MODIFÍQUESE el plazo.\nArt.   3º)REGISTRESE.'
    assert readings(text, 'l:ar-example') == [('art:1', 'Art. 1º'), ('art:2', 'Art. 2º'), ('art:3', 'Art.   3º')]


def test_superscript_zero_and_echo():
    text = 'Art. 1⁰ O prazo começa hoje.\n## Art. 2\nArt. 2º Este decreto entra em vigor.'
    assert readings(text, 'l:br-example') == [('art:1', 'Art. 1⁰'), ('art:2', 'Art. 2')]


@pytest.mark.parametrize('prefix', ['Art.   5º', 'Art. 5⁰'])
def test_expanded_ordinal_citation(prefix):
    assert paths(f'Art. 1º O prazo do\n{prefix} da Lei termina hoje.\nArt. 2º Fica aprovado.', 'br') == [
        'art:1', 'art:2']


def test_spaced_print_series_between_plain_anchors():
    headings = ['Pasal 9', 'Pasal    10', 'Pasal    1 1', 'Pasal 1 2', 'Pasal   13']
    text = '\n'.join(h + '\n\n\n\nAyat pertama.\nPasal     12 huruf a.' for h in headings)
    assert readings(text, 'l:id-example') == [('art:' + str(n), h) for n, h in enumerate(headings, 9)]


@pytest.mark.parametrize('gap', ['Pasal    1 1', 'Pasal    1 0 huruf a', 'Pasal    10 ...'])
def test_no_guesses_for_gaps_references_or_page_carries(gap):
    assert paths('Pasal 9\nIsi.\n' + gap + '\nIsi.\nPasal 11\nIsi.', 'id') == ['art:9', 'art:11']


LONG = 'Verslag over de werkzaamheden en de uitvoering van de besluiten genomen in het vorige kalenderjaar'


def test_matching_section_including_long_consecutive_titles_and_final_article():
    text = '\n'.join(f'## Section {n}\n\nArtikel {n} {title}\n\nTekst.'
                     for n, title in enumerate(['Algemeen', LONG, LONG, 'Besluit', LONG], 1))
    assert paths(text, 'nl') == ['art:1', 'art:2', 'art:3', 'art:4', 'art:5']


def test_unpaired_titles_and_contents():
    text = ('## Section 1\nArtikel 1 Eerste\nTekst.\n## Section 2\nArtikel 2 Tweede\nTekst.\n'
            f'Artikel 3 {LONG}\nArtikel 4 {LONG} ......... 24')
    assert paths(text, 'nl') == ['art:1', 'art:2']


def test_plain_paragraphs_between_marked_displays_with_run_on_first_clause():
    text = ('§ 1.1. Pierwszy.\n## § 2.\nDrugi.\n§ 3.1. Trzeci.\n§ 4.Czwarty.\n'
            '## § 5.\nPiąty.\n§ 6.Teren.\n## § 7.\nOstatni.')
    assert paths(text, 'pl') == ['par:' + str(n) for n in range(1, 8)]


@pytest.mark.parametrize('line', ['§ 2.1. zmienia się', '2. § 2. Uchyla się', '§ 2 ust. 1', '§ 2.2. Zmiany.',
                                  '§ 2.1. Pierwsza.\n§ 2.1. Druga.', '§ 2.1. Projekt ....... 16'])
def test_nested_amendments_and_repeated_displays(line):
    assert paths(f'## § 1.\nTekst.\n{line}\n## § 3.\nTekst.', 'pl') == ['par:1', 'par:3']


def test_wrapped_lowercase_reference_does_not_supply_an_article():
    assert paths('Pasal 9\nIsi dalam\nPasal    10\nayat (1).\nPasal 11\nIsi.', 'id') == ['art:9', 'art:11']
