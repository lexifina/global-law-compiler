"""Slovak 'Článok N' articles (AST wave 2, F5): the article word the scanner lacks is read as 'Čl. N' in the scan
only; the label stays as printed. Excerpts of held sources (articles shortened): l:sk-liptovsky-mikulas vzn
2016/5-2016 and 2015/10-2015, l:sk-poprad nariadenie 2015/17-2015."""
import pytest
from .test_merged_parts import build, provisions


FRONT = '---\ntitle: "VZN o podmienkach držania psov"\nlanguage: "sk"\n---\n'

DOGS = FRONT + '''č. 5 /2016/VZIM
o podmienkach držania psov na území města Liptovský Mikuláš
Město Liptovský Mikuláš na základe ustanovenia § 6 zákona SNR č. 369/1990 Zb. o obecnom zriadení vydáva toto
všeobecne záväzné nariadenie.

## Článok 1

Úvodné ustanovenia
1.     Predmetom tohto všeobecne záväzného nariadenia sú podmienky držania a vodenia psov na území města.

## Článok 2

Úhrada za vydanie náhradnej známky
1.     V prípade odcudzenia, zničenia alebo straty evidenčnej známky vydá město náhradnú evidenčnú známku.

## Článok 3

Podrobnosti o vodení psa
1.     Každý pes musí byť na verejne prístupných miestach riadne označený evidenčnou známkou.
'''

AMENDING = FRONT + '''č. 10/2015/VZN
Město Liptovský Mikuláš na základe ustanovenia § 6 zákona SNR č. 369/1990 Zb. vydáva tento dodatok.

## Článok 1

VZN č. 5/2015 sa mení a dopĺňa takto:
1. Článok 2 Vymedzenie pojmov písm. c) znie: „c) voľný pohyb psa je pohyb psa bez vôdzky“.
2. Článok 10 vrátane nadpisu znie:


## Článok 10

Priestupky

Priestupky prejednáva město Liptovský Mikuláš, odbor právny městského úradu.


## Článok 2

Záverečné ustanovenie
Tento dodatok nadobúda účinnosť 15. dňom od vyvesenia na úradnej tabuli.
'''


def test_clanok_articles_split():
    rows, _ = build(DOGS, 'l:sk-liptovsky-mikulas')
    assert provisions(rows) == [('Článok %d' % n, ['art:%d' % n]) for n in (1, 2, 3)]


def test_named_new_wording_stays_in_the_amending_article():
    rows, _ = build(AMENDING, 'l:sk-liptovsky-mikulas')
    assert [p for _, p in provisions(rows)] == [['art:1'], ['art:2']]
    data = AMENDING.encode()
    first = [n for n in rows if n['kind'] == 'provision'][0]
    assert 'odbor právny' in data[first['segments'][0][1]:first['segments'][-1][2]].decode()


@pytest.mark.parametrize('a,b,n', [
    ('## Článok 2\n', '## Článok 2\nČlánok 2\n', 3),                       # the label printed again (sk-poprad 17-2015)
    ('## Článok 3\n', 'Článok 3 sa mení takto:\n', 2),                     # a sentence about an article
    ('## Článok 3\n', '## Čl. 4\n\nČlánok 1\n', 3),                        # an attachment starting again at 1
])
def test_clanok_controls(a, b, n):
    rows, _ = build(DOGS.replace(a, b), 'l:sk-liptovsky-mikulas')
    assert len(provisions(rows)) == n


# l:sk-busovce nariadenie 2019/4-2019 (held source, shortened): each paragraph's label printed again under its
# markdown heading
ECHO = '''---
title: "VZN č.4/2019 ktorým sa zrušujú niektoré všeobecne záväzné nariadenia obce"
language: "sk"
---
OBEC BUŠOVCE
Všeobecne záväzné nariadenie obce Bušovce č. 4/2019, ktorým sa zrušujú niektoré všeobecne záväzné nariadenia obce


## §1

§1

(1)   Toto všeobecne záväzné nariadenie ruší Všeobecne záväzné nariadenie obce Bušovce č. 6/2011 o moratóriu.


## §2

§2

(1) Toto nariadenie bolo schválené Obecným zastupiteľstvom v Bušovciach.


## §3

§3

(1) Toto nariadenie nadobúda účinnosť pätnástym dňom od vyvesenia.
'''


def test_label_echo_under_its_heading_opens_no_second_paragraph():
    rows, _ = build(ECHO, 'l:sk-busovce')
    assert [p for _, p in provisions(rows)] == [['par:1'], ['par:2'], ['par:3']]


@pytest.mark.parametrize('second,folded', [('§2', True), ('§ 2.', True), ('Obsah', False), ('## §2', False)])
def test_label_echo_controls(second, folded):
    from compiler.frontends.landact import operands
    lines = ['## §2', '', second, '(1) Text.']
    chunks = [dict(path=['par:2'], context=[], a=0, b=2), dict(path=['par:2'], context=[], a=2, b=4)]
    assert (len(operands.echoes(lines, chunks)) == 1) == folded
