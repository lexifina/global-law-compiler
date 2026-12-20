"""A Slovak VZN with no articles (or one) held as one text (AST wave 2, F7): the title block, the legal basis, the
enacting verb 'vydáva' and the title it enacts are the preamble; the text after it is one provision (the act's only
article where it opens with one). Excerpts of held sources (shortened): l:sk-trencin vzn 2026/14-2026,
l:sk-poprad nariadenie 2025/15-2025, l:sk-trnava nariadenie 2014/429."""
from .test_merged_parts import build

SK = '''---
title: "VZN č. 14/2026, ktorým sa mení a dopĺňa VZN č. 26/2024"
language: "sk"
---

Mesto Trenčín na základe samostatnej pôsobnosti podľa článku 68 Ústavy Slovenskej republiky a podľa zákona
č. 178/1998 Z.z. o podmienkach predaja výrobkov a poskytovania služieb na trhových miestach
vydáva
všeobecne záväzné nariadenie mesta Trenčín č.14/2026, ktorým sa mení
a dopĺňa všeobecne záväzné nariadenie mesta Trenčín č. 26/2024 ktorým sa
schvaľuje Trhový poriadok príležitostného trhu.

Všeobecne záväzné nariadenie č. 26/2024 sa mení a dopĺňa nasledovne:
1. V čl. 2 sa dopĺňa nový ods. 5, ktorý znie: „5. Predaj je povolený.“
2. Toto nariadenie nadobúda účinnosť pätnástym dňom od jeho vyvesenia na úradnej tabuli mesta.

Mgr. Richard Rybníček v.r.
primátor mesta
'''


def _top(text, unit='l:sk-trencin'):
    rows, st = build(text, unit)
    data = text.encode()
    get = lambda n: data[n['segments'][0][1]:n['segments'][-1][2]].decode()
    root, = [n for n in rows if n['kind'] == 'instrument']
    top = sorted((n for n in rows if n['parent_key'] == root['node_key'] and n['kind'] != 'note'), key=lambda n: n['ord'])
    return [(n['kind'], n.get('label_raw'), get(n)) for n in top]


def test_preamble_ends_after_the_enacted_title():
    top = _top(SK)
    assert [k for k, _, _ in top] == ['preamble', 'provision', 'furniture']
    assert top[0][2].startswith('Mesto Trenčín') and top[0][2].endswith('príležitostného trhu.')
    assert top[1][2].startswith('Všeobecne záväzné nariadenie č. 26/2024 sa mení')


def test_one_article_is_labelled():
    text = SK.replace('Všeobecne záväzné nariadenie č. 26/2024 sa mení', '## Článok 1\nČlánok 1\nVšeobecne záväzné '
                      'nariadenie č. 26/2024 sa mení')
    top = _top(text)
    assert [(k, lab) for k, lab, _ in top] == [('preamble', None), ('provision', 'Článok 1'), ('furniture', None)]


def test_controls_stay_one_text():
    body = SK[SK.index('Všeobecne záväzné nariadenie č. 26/2024'):SK.index('Mgr. Richard')]
    for text in (SK.replace('vydáva\n', 'ktorým sa vydáva\n'),                    # the title of another act
                 SK.replace('vydáva\n', 'Ing. Peter Novák v.r.\nvydáva\n'),       # a verb after a signature
                 SK.replace(body, '')):                                           # nothing but the sign-off after it
        top = _top(text)
        assert not [k for k, _, _ in top if k == 'preamble']


def test_page_footers_are_furniture():
    # l:sk-banska-bystrica vzn 2024/6-2024, l:sk-povazska-bystrica vzn 2008/15-2008: page footers inside the text
    from compiler.frontends.landact import running
    for line in ('Strana 2 z 7', 'Strana 2 zo 7', 'Strana 2/7', 'VZN 4/2011 Strana 2 z 7', 'ZD 15/2008 2 z 5',
                 'ZD 15/2008 2z5', 'ZD č. 06/2024                        Strana 127'):
        data = ('Text.\n' + line + '\nText.\n').encode()
        assert list(running.spans('sk', data, 0, len(data))) == [(6, 6 + len(line.encode()))]
    for line in ('Strana 3', '1 z 5', 'Strana 2 z 7 ods. 1', 'zmluvná Strana 2 z 7'):   # a party, a share, text
        data = ('Text.\n' + line + '\nText.\n').encode()
        assert not list(running.spans('sk', data, 0, len(data)))
    text = SK.replace('1. V čl. 2', 'ZD 14/2026 Strana 2 z 3\n1. V čl. 2')
    rows, _ = build(text, 'l:sk-trencin')
    folios = [n for n in rows if n['kind'] == 'furniture' and (n.get('ext') or {}).get('role') == 'folio']
    assert len(folios) == 1


def test_ocr_title_after_the_verb():
    # l:sk-poprad nariadenie 2022/8-2022: "závázné" (OCR for záväzné) in the enacted title
    text = SK.replace("všeobecne záväzné nariadenie mesta Trenčín č.14/2026", "Všeobecne závázné nariadenie mesta Trenčín č.14/2026")
    top = _top(text)
    assert top[0][0] == "preamble" and top[0][2].endswith("príležitostného trhu.")
