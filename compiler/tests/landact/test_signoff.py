"""Municipal sign-off blocks (AST wave 2, F5): the act number, place and date, office, signature and posting
record after the last article of a Montenegrin or Slovak act are closing matter, not article text; matter printed
after the signature is an attachment. Excerpts of held sources (articles shortened): l:me-zabljak regulation
2023/1523, l:me-andrijevica regulation 2023/63, l:sk-komarno vzn 2009/7, l:sk-zvolen vzn 2025/244,
l:sk-prievidza vzn 1995/30."""
import pytest
from .test_merged_parts import build

from compiler.frontends.landact import signoff


ME = '''---
title: "Odluka o izmjeni Odluke o osnivanju DOO „Parking servis Žabljak” - Žabljak"
language: "cnr"
---

1523.
Na osnovu člana 264 Zakona o privrednim društvima („Sl.list CG”, br. 65/20), Skupština opštine Žabljak, na
sjednici održanoj 31.08.2023. godine, donijela je
ODLUKU
o izmjeni Odluke o osnivanju DOO „PARKING SERVIS ŽABLjAK” - Žabljak
## Član 1
Djelatnosti iz stava 1 ovog člana su djelatnosti od javnog interesa.
## Član 2
Ova odluka stupa na snagu danom objavljivanja u „Sl.listu Crne Gore-Оpštinski propisi”.
Broj: 01-016/23-525
Žabljak, 31.08.2023.godine
Skupština opštine Žabljak
Predsjednik Skupštine,
Ivan Popović, s.r.
'''

ME_CYR = '''---
title: "Одлука о привременом финансирању"
language: "sr"
---

63.
На основу члана 38 Закона о локалној самоуправи Скупштина општине Андријевица донијела је
ОДЛУКУ
о привременом финансирању потреба Буџета општине Андријевица
## Члан 1
Овом одлуком уређује се привремено финансирање потрошачких јединица за период јануар-март 2024. године.
## Члан 2
Ова одлука ступа на снагу даном објављивања у ``Службеном листу ЦГ – Oпштински
прописи``, а примјењиваће се од 01.01.2024. године.

Број:016- 160/2023-02/1
Андријевица, 28.12.2023. године
Скупштина општине Андријевица
Предсједник,
Младен Ђукић, с.р.
'''

SK = '''---
title: "Všeobecne záväzné nariadenie Mesta Komárno číslo 7/2009"
language: "sk"
---

Mestské zastupiteľstvo v Komárne podľa § 6 ods. 1 zákona č. 369/1990 Zb. o obecnom zriadení vydáva toto
všeobecne záväzné nariadenie:

## Článok 1

Školský obvod Komárno pre plnenie povinnej školskej dochádzky v druhom stupni pre obce Čalovec a Kameničná.


## Článok 2


(1) Na tomto VZN sa uznieslo Mestské zastupiteľstvo v Komárne dňa 21. mája 2009.

(2) Toto VZN nadobúda účinnosť dňom 10. júna 2009.


Komárno dňa 21. mája 2009



MUDr. Tibor Bastrnák
primátor mesta


Vyvesené: 21. mája 2009
Zvesené:
'''

SK_REGISTER = '''---
title: "Všeobecne záväzné nariadenie mesta Zvolen č. 244/2025"
language: "sk"
---

Mestské zastupiteľstvo vo Zvolene sa podľa § 6 ods. 1 zákona č. 369/1990 Zb. uznieslo na tomto VZN:

## §1

Toto VZN upravuje podmienky výberu pamätihodností mesta Zvolen a ich zápisu do evidencie.

## §2

Toto VZN nadobúda účinnosť 15. dňom odo dňa jeho vyvesenia na úradnej tabuli mesta Zvolen.




Ing. Vladimír Maňka
primátor

EVIDENCIA PAMÄTIHODNOSTÍ MESTA ZVOLEN
Register nehnuteľných pamätihodností
1          Mestská tržnica          Námestie SNP
'''


def _parts(text, unit):
    rows, _ = build(text, unit)
    data = text.encode()
    get = lambda n: data[n['segments'][0][1]:n['segments'][-1][2]].decode()
    last = [n for n in rows if n['kind'] == 'provision'][-1]
    closing = [n for n in rows if n['kind'] == 'furniture' and (n.get('ext') or {}).get('role') == 'closing']
    return rows, get(last), [get(n) for n in closing], get


@pytest.mark.parametrize('text,unit,ends,starts', [
    (ME, 'l:me-zabljak', 'Gore-Оpštinski propisi”.', 'Broj: 01-016/23-525\nŽabljak'),
    (ME_CYR, 'l:me-andrijevica', 'од 01.01.2024. године.', 'Број:016- 160/2023-02/1\nАндријевица'),
    (SK, 'l:sk-komarno', 'účinnosť dňom 10. júna 2009.', 'Komárno dňa 21. mája 2009'),
])
def test_signoff_after_the_last_article_is_closing(text, unit, ends, starts):
    _, last, closing, _ = _parts(text, unit)
    assert last.endswith(ends)
    assert len(closing) == 1 and closing[0].startswith(starts)
    assert closing[0].rstrip().endswith(('s.r.', 'с.р.', 'Zvesené:'))


def test_matter_after_the_signature_is_an_attachment():
    rows, last, closing, get = _parts(SK_REGISTER, 'l:sk-zvolen')
    assert last.endswith('na úradnej tabuli mesta Zvolen.')
    assert closing == ['Ing. Vladimír Maňka\nprimátor']
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert get(ann).startswith('EVIDENCIA PAMÄTIHODNOSTÍ MESTA ZVOLEN')


def test_date_closing_an_open_sentence_stays_in_the_article():
    # l:sk-prievidza vzn 1995/30: the date ends the sentence on the line before the signature
    text = SK.replace('(2) Toto VZN nadobúda účinnosť dňom 10. júna 2009.\n\n\nKomárno dňa 21. mája 2009\n\n\n\n'
                      'MUDr. Tibor Bastrnák', '(2) Doplnok č. 2 nadobudol účinnosť dňa\n16.07.2002\nIng. Ivan V A Ň O, v. r.')
    _, last, closing, _ = _parts(text, 'l:sk-komarno')
    assert last.endswith('nadobudol účinnosť dňa\n16.07.2002')
    assert closing[0].startswith('Ing. Ivan V A Ň O, v. r.\nprimátor mesta')


@pytest.mark.parametrize('tail', [
    '\n16.07.2002\n',                                                     # a date alone is no sign-off
    '\nUgovor iz stava 2 ovog člana u ime Opštine zaključuje\npredsjednik Opštine.\n',   # the office in a sentence
    '\nMesto Komárno\nKameničná\n',                                         # names without office or signature
])
def test_signoff_controls(tail):
    text = SK[:SK.index('\n\n\nKomárno dňa')] + tail
    rows, last, closing, _ = _parts(text, 'l:sk-komarno')
    assert not closing and last.rstrip().endswith(tail.strip().split('\n')[-1])
    assert not [n for n in rows if n['kind'] == 'annex']


@pytest.mark.parametrize('line,kind', [
    ('Broj: D 32-016/25-97', 'num'), ('Numër: 01-041/26-4398/1', 'num'), ('Br.: 01-346', 'num'),
    ('Cetinje, 7. 7. i 10. 7. 2026. godine', 'pdate'), ('V Trnave dňa 14.9.2017', 'pdate'), ('25. 5. 2002.', 'date'),
    ('Predsjednica skupštine,', 'office'), ('primátor mesta prednosta MsÚ', 'office'), ('Kryetari,', 'office'),
    ('JUDr. Peter Bročka, LL.M., v. r.', 'sign'), ('Lindon Gjelaj, d.v.', 'sign'), ('JUDr.Zdenko Trebuľa', 'titled'),
    ('Ing. Štefan Bošnák, v.r.    Ing. Juraj Tibenský, v.r.', 'sign'), ('Účinné od: 23.3.2001', 'posted'),
    ('predsjednika opštine.', None), ('Toto VZN nadobúda účinnosť dňom 10. júna 2009.', None),
    ('Spoločné ustanovenia', None), ('Numër: 14 – 816/3', 'num'), ('Prej: 15.04.2021', 'pdate'), ('Shkup', 'word'),
    ('М-r Zahir Bekteshi d.v.с.р.', 'sign'), ('Tekst I spastruar', 'posted'),
])
def test_signoff_line_kinds(line, kind):
    assert signoff.kind(line) == kind


# l:mk-cair statute 2021/14 – 816-3 (held source, the last article and the sign-off)
MK = '''---
title: "Statuti i Komunës Çair"
language: "sq"
---
STATUT I KOMUNËS ÇAIR
I. DISPOZITAT E PËRGJITHSHME
## Neni 1
Me këtë Statut rregullohen kufijtë dhe kompetencat e Komunës Çair.

## Neni 124

Me hyrjen në fuqi të këtij Statuti ndalet vlerja e Statutit të mëparshëm.

## Neni 125

Ky Statut hyn në fuqi ditën e 8-të prej ditës së shpalljes në “Fletën zyrtare të Komunës Çair”.

Numër: 14 – 816/3






Prej: 15.04.2021






Shkup








Kryetari i Këshillit të Komunës së Çairit
М-r Zahir Bekteshi d.v.с.р.

Tekst I spastruar
Kryetar i Komisionit për Rregullativë
Maria Kondovska Veljovska d.v.с.р.
'''


def test_statute_sign_off_and_title_front():
    rows, last, closing, get = _parts(MK, 'l:mk-cair')
    assert last.endswith('“Fletën zyrtare të Komunës Çair”.')
    assert len(closing) == 1 and closing[0].startswith('Numër: 14 – 816/3') and closing[0].endswith('Veljovska d.v.с.р.')
    heads = [get(n) for n in rows if n['kind'] == 'heading' and (n.get('ext') or {}).get('role') == 'division_head']
    assert ' '.join(heads).split() == 'STATUT I KOMUNËS ÇAIR I. DISPOZITAT E PËRGJITHSHME'.split()
    assert not [n for n in rows if n['kind'] == 'preamble']



def test_berane_date_and_board_lines():
    # l:me-berane regulation 2023/1240 and 2025/23: "год." after the date, the board of trustees as the body
    assert signoff.kind("Беране, 05. 07. 2023. год.") == "pdate"
    assert signoff.kind("Одбор повјереника Општине Беране") == "body"


def test_untitled_signer_before_more_matter():
    # l:sk-banska-bystrica vzn 2009/9-2009, l:sk-busovce nariadenie 2020/1: the mayor's name without title or "v.r."
    rows, last, closing, get = _parts(SK_REGISTER.replace('Ing. Vladimír Maňka', 'Ivan Saktor'), 'l:sk-zvolen')
    assert last.endswith('na úradnej tabuli mesta Zvolen.')
    assert closing == ['Ivan Saktor\nprimátor']
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert get(ann).startswith('EVIDENCIA PAMÄTIHODNOSTÍ MESTA ZVOLEN')
