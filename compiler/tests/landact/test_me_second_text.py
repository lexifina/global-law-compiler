"""A Montenegrin municipal act printed again in Albanian after its signature (AST wave 2, F7): the Albanian text is
one language-version part (preamble, articles Neni 1..n, its own sign-off), not more articles of the act; the
Montenegrin sign-off before it is closing matter. Excerpt of a held source (articles shortened): l:me-tuzi
regulation 2026/1170."""
from .test_merged_parts import build

ME = '''---
title: "Odluka o izmjenama Odluke o kriterijumima za dodjelu stipendija u Opštini Tuzi"
language: "cnr"
---

1170.
Na osnovu člana 38 stav 1 tačka 2 Zakona o lokalnoj samoupravi, Skupština opštine Tuzi, na sjednici održanoj
dana 15. 7. 2026. godine, donijela je
ODLUKU
o izmjenama Odluke o kriterijumima za dodjelu stipendija u Opštini Tuzi
## Član 1
U Odluci o kriterijumima za dodjelu stipendija u Opštini Tuzi u članu 3 stav 1 mijenja se i glasi:
„Pravo na stipendiju mogu ostvariti redovni studenti.”
## Član 2
Ova odluka stupa na snagu osmog dana od dana objavljivanja u „Službenom listu Crne Gore – Opštinski propisi”.
Broj: 02-016/26-5678/1
Tuzi, 15. 7. 2026. godine
Skupština opštine Tuzi
Predsjednik skupštine,
Fadil Kajoshaj, s.r.
Bazuar në nenin 38, paragrafin 1, pikën 2 të Ligjit për vetëqeverisjen lokale, Kuvendi i Komunës së Tuzit, në
seancën e mbajtur më 15.07.2026, miratoi:
VENDIM
mbi ndryshimin e vendimit mbi kriteret për dhënien e bursave në komunën e Tuzit
## Neni 1
Në Vendimin mbi kriteret për dhënien e bursave në komunën e Tuzit neni 3 paragrafi 1 ndryshohet.
## Neni 2
Ky vendim hyn në fuqi në ditën e tetë nga data e publikimit të tij në "Fletën Zyrtare të Malit të Zi".
Numër: 02-016/26-5678/1
Tuz, 15.07.2026
Kuvendi i komunës së Tuzit
Kryetari,
Fadil Kajoshaj, d.v.
'''


def _tree(text):
    rows, st = build(text, 'l:me-tuzi')
    data = text.encode()
    get = lambda n: data[n['segments'][0][1]:n['segments'][-1][2]].decode()
    root, = [n for n in rows if n['kind'] == 'instrument']
    kids = lambda p: sorted((n for n in rows if n['parent_key'] == p['node_key']), key=lambda n: n['ord'])
    return rows, root, kids, get


def test_albanian_text_is_one_language_part():
    rows, root, kids, get = _tree(ME)
    top = [(n['kind'], (n.get('ext') or {}).get('role')) for n in kids(root) if n['kind'] != 'note']
    assert top == [('preamble', None), ('provision', None), ('provision', None), ('furniture', 'closing'),
                   ('annex', 'language_version')]
    closing = [get(n) for n in kids(root) if n['kind'] == 'furniture']
    assert closing == ['Broj: 02-016/26-5678/1\nTuzi, 15. 7. 2026. godine\nSkupština opštine Tuzi\n'
                       'Predsjednik skupštine,\nFadil Kajoshaj, s.r.']
    part, = [n for n in kids(root) if n['kind'] == 'annex']
    assert part['ext']['lang'] == 'sq' and part['ext']['path'] == ['ann:sq']
    inner = kids(part)
    assert [n['kind'] for n in inner] == ['preamble', 'provision', 'provision', 'furniture']
    assert get(inner[0]).startswith('Bazuar në nenin 38') and get(inner[-1]).endswith('Fadil Kajoshaj, d.v.')
    assert [(n['label_raw'], n['ext']['path']) for n in inner if n['kind'] == 'provision'] == [
        ('Neni 1', ['ann:sq', 'art:1']), ('Neni 2', ['ann:sq', 'art:2'])]


def test_controls_keep_the_articles():
    for text in (ME.replace('Fadil Kajoshaj, s.r.\n', ''),                          # no signature before it
                 ME.replace('## Neni 2', '## Neni 3'),                                # Albanian numbering not 1..n
                 ME.replace('## Neni 2', '## Neni 2\nTekst.\n## Neni 3').replace('Bazuar në', 'Sipas')):
        rows, root, kids, get = _tree(text)
        assert not [n for n in rows if n['kind'] == 'annex']
