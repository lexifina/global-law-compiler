"""Council enactments: titles before marks and apparatus after the body."""
import pytest

from .test_shared_boundaries import _nodes


BODY = 'ODLUKA\nI OPŠTE ODREDBE\n## Član 1\nPrvi dio\n'
PAGE = 'Pravni ekspert doo, Podgorica    1\n\nKatalog propisa 2024\n'
TAIL = ('Broj: 02-016/21-24\nBijelo Polje, 23.12.2021. godine\n'
        'Skupština opštine Bijelo Polje\nPredsjednik\n')


def parse(text, unit='l:me-bijelo-polje'):
    nn, stats = _nodes(text, unit, lang='sr')
    assert stats['provisions'] == 2
    return [(n['ext']['path'][-1], part.strip(), len(n['segments'])) for n, part in nn]


def test_council():
    rows = parse(BODY + PAGE + 'nastavak.\nII - OSTVARIVANJE\nSARADNJE\n1.1. Prava\n'
                 '## Član 2\nStupa na snagu.\n' + TAIL + 'NAPOMENA IZDAVAČA:\nPrilozi.\n'
                 'Pravni ekspert doo, Podgorica 2\n')
    assert ('art:1', '## Član 1\nPrvi dio', 2) in rows
    assert ('art:2', '## Član 2\nStupa na snagu.', 1) in rows
    assert ('furn:signature', TAIL.strip(), 1) in rows
    assert ('note:publication', 'NAPOMENA IZDAVAČA:\nPrilozi.', 1) in rows
    assert sum(p == 'furn:page' for p, _, _ in rows) == 2
    assert [s for p, s, _ in rows if p.startswith('heading:')] == [
        'I OPŠTE ODREDBE', 'II - OSTVARIVANJE\nSARADNJE', '1.1. Prava']


@pytest.mark.parametrize('last', ['2.3. preko VI klase 0,90', '4) Neplodno 0,25%',
                                  'Iznos (€/m2)    44,00     35,20'])
def test_table_not_title(last):
    rows = parse(BODY + last + '\n' + PAGE + '## Član 2\n' + PAGE + 'Nastavak.\nBroj: 02-11\n')
    assert ('art:1', (BODY[BODY.index('##'):] + last), 1) in rows
    assert ('art:2', '## Član 2', 2) in rows
    assert not any(p == 'furn:signature' for p, _, _ in rows)


def test_other_publisher():
    rows = parse(BODY + '## Član 2\nStupa na snagu.\n' + TAIL, 'l:rs-test')
    assert not any(p == 'furn:signature' for p, _, _ in rows)


def test_numbered_zones_within_article():
    rows = parse(BODY + 'PRVA ZONA\nOpis.\nDRUGA ZONA\nOpis.\n## Član 2\nKraj.')
    assert ('art:1', '## Član 1\nPrvi dio', 3) in rows
    assert ('heading:title', 'DRUGA ZONA', 1) in rows
