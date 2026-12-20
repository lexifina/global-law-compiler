import pytest

from compiler.tests.landact.test_adapter import bundle, rec


@pytest.mark.parametrize("country,interrupt,marker", [
    ("id", "     PRESIDEN\n     REPUBLIK INDONESIA\n        - 4 -", "PRESIDEN"),
    ("id", "Diunduh dari jdih.example.go.id pada 15 Desember 2026\n\n   -2-", "Diunduh"),
    ("de", "Geschäftsordnung           Seite 2 von 4\nder Gemeinde Berg", "Geschäftsordnung"),
    ("de", "Hausordnung              Seite 2", "Seite"),
    ("br", "Rua da Cidade – Bahia\nCEP: 00000-000 – CNPJ: 00\n\nPágina: 13", "Página:"),
    ("br", "Página 1 de 1", "Página"), ("br", "Página 2de34", "Página"),
    ("us", "(1) Terms. [[Page 110 STAT. 1632]] (2) Scope.", "[[Page"),
    ("pl", "- 2 -", "- 2 -"),
    ("ca", "     -2-", "-2-"),
    ("aw", "Pagina 5 Afkondigingsblad van Aruba 1996 no. 4", "Pagina"),
    ("fr", "délibération 08/03/2021    Page 1         20/01/2022", "Page"),
])
def test_interruptions_not_enacted_words(country, interrupt, marker):
    text = ("# Order\n\n## Article 1\n\nOpening words apply to the following:\n\n" + interrupt +
            "\n\ncontinuation.\n\n## Article 2\n\nEnd.").encode()
    b, _ = bundle([(rec("order", "l:" + country + "-local"), text)])
    def owners(part):
        j = text.index(part.encode())
        return [n for n in b.rows('node') if n['kind'] not in ('instrument', 'division')
                and any(a <= j < z for _, a, z, _ in n['segments'])]
    assert [n['kind'] for n in owners(marker)] == ['furniture']
    assert owners("Opening words apply to the following:") == owners("continuation")
    assert [n['kind'] for n in owners('continuation')] == ['provision']


@pytest.mark.parametrize('country,line', [('us', '110 STAT. 1632'), ('de', 'Gebühr je Seite 1'),
                                          ('br', 'Conforme Página: 13'), ('id', '-2.5')])
def test_citation_fee_and_decimal(country, line):
    text = ('# Order\n\n## Article 1\n\nText\n' + line + '\ncontinued.\n\n## Article 2\n\nEnd.').encode()
    b, _ = bundle([(rec('order', 'l:' + country + '-local'), text)])
    assert any(n['kind'] == 'provision' and any(line.encode() in text[x:y] for _, x, y, _ in n['segments'])
               for n in b.rows('node'))
