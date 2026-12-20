"""Montenegrin amending decisions (AST wave 2, F5): an instruction printed as a heading ('## Član 7 mijenja se i
glasi:') and the new articles an amending article adds ('## Član 24a' after 'dodaje se novi član koji glasi:')
are text of the amending article, not articles of the act. Excerpts of held sources (articles shortened):
l:me-zabljak regulation 2023/1523, l:me-savnik regulation 2025/696, l:me-prijestonica-cetinje regulation
2025/1266."""
import pytest
from .test_merged_parts import build, provisions


FRONT = '---\ntitle: "Odluka o izmjeni Odluke"\nlanguage: "cnr"\n---\n\n'

ZABLJAK = FRONT + '''1523.
Na osnovu člana 264 Zakona o privrednim društvima, Skupština opštine Žabljak donijela je
ODLUKU
o izmjeni Odluke o osnivanju DOO „PARKING SERVIS ŽABLjAK” - Žabljak
## Član 1
U Odluci o osnivanju DOO „PARKING SERVIS ŽABLjAK” - Žabljak, član 3 mijenja se i glasi:
„Djelatnosti iz stava 1 ovog člana su djelatnosti od javnog interesa”.
## Član 2
## Član 7 mijenja se i glasi:
„Osnovni kapital Društva predstavlja novčani ulog u iznosu od 1 (jedan) Euro.
Osnovni kapital iz stava 1 ovog člana je imovina Osnivača”.
## Član 3
Ova odluka stupa na snagu danom objavljivanja u „Sl.listu Crne Gore-Оpštinski propisi”.
'''

SAVNIK = FRONT + '''696.
Skupština opštine Šavnik donijela je
ODLUKU
o izmjenama Odluke o Nagradi oslobođenja Šavnika
## Član 1
U Odluci o nagradi oslobođenja Šavnika (,,Službeni list CG - Opštinski propisi”, broj 22/19),
## član 4 stav 2 mijenja se i glasi:
,,Nagrada se može dodjeljivati pojedincima i pravnim licima koji ne žive na teritoriji Opštine
Šavnik, ako njihova ostvarenja imaju poseban značaj za Opštinu.
## Član 2
U članu 7 riječi ,,500 eura” zamjenjuju se riječima ,,1000 eura”.
## Član 3
Ova odluka stupa na snagu osmog dana od dana objavljivanja.
'''

CETINJE = FRONT + '''1266.
Skupština Prijestonice Cetinje donijela je
ODLUKU
o dopuni Odluke o oblicima socijalne i dječje zaštite
## Član 1
U Odluci o oblicima socijalne i dječje zaštite poslije tačke 3 dodaje se nova tačka 4.
## Član 2
Poslije člana 15c dodaje se novi član koji glasi:
## Član 15d
,,Naknada dijela troškova zakupnine odobrava se na period do 12 mjeseci.
Sredstva za naknadu dijela troškova zakupnine isplaćuju se u tekućem mjesecu za prethodni
mjesec”.
## Član 3
Poslije člana 24 dodaje se novi član koji glasi:
## Član 24a
,,Postupak za ostvarivanje prava na naknadu dijela troškova zakupnine pokreće Komisija.
Rok za podnošenje prijava na javni poziv je 30 dana od dana objavljivanja javnog poziva”.
## Član 4
Ova odluka stupa na snagu osmog dana od dana objavljivanja.
'''


@pytest.mark.parametrize('text,unit,label,ends', [
    (ZABLJAK, 'l:me-zabljak', 'Član 2', 'Osnivača”.'),
    (SAVNIK, 'l:me-savnik', 'Član 1', 'poseban značaj za Opštinu.'),
    (CETINJE, 'l:me-prijestonica-cetinje', 'Član 3', 'javnog poziva”.'),
])
def test_amending_headings_and_new_articles_stay_in_the_amending_article(text, unit, label, ends):
    rows, _ = build(text, unit)
    provs = [n for n in rows if n['kind'] == 'provision']
    assert [p for _, p in provisions(rows)] == [['art:%d' % n] for n in range(1, len(provs) + 1)]
    data = text.encode()
    host, = [n for n in provs if n.get('label_raw') == label]
    assert data[host['segments'][0][1]:host['segments'][-1][2]].decode().rstrip().endswith(ends)


@pytest.mark.parametrize('a,b', [
    ('## Član 2\n## Član 7 mijenja se i glasi:', '## Član 2\nU Odluci se vrše izmjene.\n## Član 3 U članu 7 riječi se brišu:'),
    ('## Član 7 mijenja se i glasi:', '## Član 3 - Osnovni kapital'),
])
def test_own_article_headings_stay(a, b):
    text = ZABLJAK.replace(a, b).replace('## Član 3\nOva', '## Član 4\nOva')
    rows, _ = build(text, 'l:me-zabljak')
    assert len(provisions(rows)) == 4


@pytest.mark.parametrize('a,b', [
    ('## Član 15d\n,,Naknada', '## Član 3\n,,Naknada'),           # the act's own next number
    ('## Član 15d\n,,Naknada', '## Član 15\nNaknada'),             # no suffix, no step back, no quotation mark
])
def test_new_article_controls(a, b):
    text = CETINJE.replace(a, b)
    if b.startswith('## Član 3'):
        text = text.replace('## Član 3\nPoslije člana 24', '## Član 4\nPoslije člana 24').replace('## Član 4\nOva', '## Član 5\nOva')
    rows, _ = build(text, 'l:me-prijestonica-cetinje')
    assert len(provisions(rows)) >= 5
