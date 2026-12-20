"""Croatian county gazettes: division headings and captions between articles, inserted
articles, a reference broken onto a heading line, running page heads and the closing."""
from .test_shared_boundaries import _nodes

PRE = 'Na temelju članka 43. Statuta, Skupština donosi\n\nODLUKU\no visini naknade\n\nI. OPĆE ODREDBE\n\n'
TAIL = ('KLASA: 120-01/10-01/09\nURBROJ: 2163/1-01/4-10-3\nPazin, 2. kolovoza 2010.\n\n'
        'ŽUPANIJSKA SKUPŠTINA ISTARSKE ŽUPANIJE\nPredsjednik\nDino Kozlevac, v.r.\n')
PAGE = 'Broj 10/10. SLUŽBENE NOVINE ISTARSKE ŽUPANIJE Stranica 1144'


def parse(text, unit='s:hr-istria', provisions=None):
    nn, stats = _nodes(text, unit, lang='hr')
    if provisions is not None:
        assert stats['provisions'] == provisions
    return [(n['ext']['path'][-1], part.strip(), len(n['segments'])) for n, part in nn]


def test_headings_captions_and_closing():
    rows = parse(PRE + '## Članak 1.\n\nPrvi.\n\nII. TEMELJNA NAČELA\nDJELOVANJA\n\n1. Općenito\n\n'
                 '## Članak 2.\n\nDrugi.\n' + PAGE + '\nnastavak.\n\nPrestanak koncesije\n\n'
                 '## Članak 3.\n\nStupa na snagu.\n\n' + TAIL, provisions=3)
    assert [s for p, s, _ in rows if p.startswith('heading:')] == [
        'I. OPĆE ODREDBE', 'II. TEMELJNA NAČELA\nDJELOVANJA', '1. Općenito', 'Prestanak koncesije']
    assert ('art:1', '## Članak 1.\n\nPrvi.', 1) in rows
    assert ('art:2', '## Članak 2.\n\nDrugi.', 2) in rows  # resumes after the page head
    assert ('furn:page', PAGE, 1) in rows
    assert ('art:3', '## Članak 3.\n\nStupa na snagu.', 1) in rows
    assert ('furn:signature', TAIL.strip(), 1) in rows


def test_seat_lines_open_the_closing():
    tail = 'REPUBLIKA HRVATSKA\nISTARSKA ŽUPANIJA\n\nKlasa: 550-01/13-01/18\nOsijek, 27. studenoga 2013.\nŽupan\n'
    rows = parse(PRE + '## Članak 1.\n\nPrvi.\n\n## Članak 2.\n\nStupa na snagu.\n\n' + tail,
                 's:hr-osijek-baranja', provisions=2)
    assert ('furn:signature', tail.strip(), 1) in rows


def test_inserted_article_and_broken_reference():
    rows = parse(PRE + '## Članak 70.\n\nTekst.\n\n## Članak 70.a\n\nUmetnuti.\n\n'
                 '## Članak 71.\n\nU Odluci (broj 17/18.)\n## članak 1.\n\nmijenja se i glasi: "Novo."\n',
                 provisions=3)
    arts = [(p, s) for p, s, _ in rows if p.startswith('art:')]
    assert [s.split('\n')[0] for _, s in arts] == ['## Članak 70.', '## Članak 70.a', '## Članak 71.']
    assert arts[1][1] == '## Članak 70.a\n\nUmetnuti.'
    assert arts[2][1].endswith('mijenja se i glasi: "Novo."')


def test_enumeration_inside_article_is_not_a_heading():
    rows = parse(PRE + '## Članak 1.\n\nRadna mjesta:\n\nI. RUKOVODITELJ\n\nII. SAVJETNIK\n\n'
                 '## Članak 2.\n\nKraj.\n', provisions=2)
    assert [s for p, s, _ in rows if p.startswith('heading:')] == ['I. OPĆE ODREDBE']


def test_sentence_after_a_sentence_is_not_a_caption():
    rows = parse(PRE + '## Članak 1.\n\nPrvi.\nRješenja u upravnim postupcima donose se u izvorniku\n\n'
                 '## Članak 2.\n\nKraj.\n', provisions=2)
    assert [s for p, s, _ in rows if p.startswith('heading:')] == ['I. OPĆE ODREDBE']


def test_other_publisher_untouched():
    rows = parse(PRE + '## Članak 1.\n\nStupa na snagu.\n\n' + TAIL, 's:hu-test')
    assert not any(p == 'furn:signature' and s.startswith('KLASA') for p, s, _ in rows)


def test_bilingual_registry_and_cited_registry():
    tail = 'KLASA/CLASSE: 024-01/22-02/04\nURBROJ/N.PROT: 2163-01/3-22-01\nPazin, 14. srpnja 2022.\n'
    body = ('## Članak 2.\n\nPrestaje važiti Odluka\nKLASA: 372-03/19-01/01,\nURBROJ: 2163/1-01/4-19-03 '
            'od 28. lipnja 2019.\n\n')
    rows = parse(PRE + '## Članak 1.\n\nPrvi.\n\n' + body + tail, provisions=2)
    assert ('furn:signature', tail.strip(), 1) in rows
    assert ('art:2', body.strip(), 1) in rows


def test_statement_of_reasons_and_remedy_are_notes():
    rows = parse(PRE + '## Članak 1.\n\nPrvi.\n\n## Članak 2.\n\nStupa na snagu.\n\nObrazloženje\n'
                 '1. Razlozi.\nURBROJ: 2163-08-01/1-24- 37 od 27.11.2024.\n\nUPUTA O PRAVNOM LIJEKU: Žalba.\n\n'
                 + TAIL, provisions=2)
    assert ('art:2', '## Članak 2.\n\nStupa na snagu.', 1) in rows
    assert ('note:explanation', 'Obrazloženje\n1. Razlozi.\nURBROJ: 2163-08-01/1-24- 37 od 27.11.2024.', 1) in rows
    assert ('note:remedy', 'UPUTA O PRAVNOM LIJEKU: Žalba.', 1) in rows
    assert ('furn:signature', TAIL.strip(), 1) in rows


def test_cited_article_marks_continued_in_lower_case():
    rows = parse(PRE + '## Članak 1.\n\nOdluka se mijenja:\n\n## Članak 1.\n\nkojim se određuje iznos.\n\n'
                 '## Članak 2.\n\nkojim se određuje drugi iznos.\n\n## Članak 2.\n\nOstalo ostaje.\n', provisions=2)
    arts = [s for p, s, _ in rows if p.startswith('art:')]
    assert len(arts) == 2 and arts[0].endswith('kojim se određuje drugi iznos.')


def test_run_on_and_two_line_captions():
    rows = parse(PRE + '## Članak 1.\n\nPrvi.\n• Javna objava poziva\n1. Izravno ugovaranje\n\n'
                 '## Članak 2.\n\nDrugi.\n\nProvedba postupka nabave vrijednosti od 20.000,00 kuna, a manje od\n'
                 '100.000,00 kuna\n\n## Članak 3.\n\nKraj.\n', provisions=3)
    assert [s for p, s, _ in rows if p.startswith('heading:')][1:] == [
        '1. Izravno ugovaranje', 'Provedba postupka nabave vrijednosti od 20.000,00 kuna, a manje od\n100.000,00 kuna']
