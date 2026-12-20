"""Merged parts (AST wave 2, F4): preamble and operative part in one provision, articles inside the article
before them. Excerpts of held sources: s:ni-costa-caribe-norte resolucion-regional 2010/08-04-11-2010 and
04-03-11-2010, l:mk-cair statute 2021/14 – 816-3, l:br-itapoa decreto 2023/6.177."""
import pytest
from .test_adapter import bundle, rec, all_pass


FRONT = '---\ntitle: "Resolución"\nlanguage: "es"\n---\n\n'

NI_ARTO = FRONT + '''"RESTITUCIÓN DE DERECHOS DE
TRABAJADORES DEL CONSEJO REGIONAL AUTÓNOMO DEL ATLÁNTICO NORTE AL
RÉGIMEN INTEGRAL DEL INSS (6.25%)."
RESOLUCIÓN No. 08-04-11-2010, Aprobada el 04 de Noviembre
del 2010
El Consejo Regional Autónomo del Atlántico Norte, en uso de sus
facultades conferidas por la Constitución Política de la República,
ha dictado la siguiente Resolución sobre:
CONSIDERANDO
I
Que la Constitución Política de la República, dota a todos los
trabajadores nicaragüenses que reúnan los requisitos de ley, del
derecho a los beneficios ofrecidos por un Régimen Integral de
Salud.
II
Que el Consejo Regional Autónomo en sesión celebrada en el
municipio de Bonanza el día 22 de Marzo del año 2002, aprobó su
Reglamento Administrativo Interno.
Por Tanto:
RESUELVE
Arto. 1.- Aprobar e Incorporar a partir de Enero 2011, a todas las
trabajadoras y trabajadores, empleadas y empleados, sin distingo
alguno, del Consejo Regional Autónomo al régimen de afiliación
integral del Seguro Social.
Arto. 2.- Mandatar a la administración del Consejo Regional
Autónoma del Atlántico Norte, según sus funciones y competencias de
normas y procedimientos administrativos, a establecer las
diligencias pertinentes con el INSS y el MHCP.
Arto. 3.- Delegar a los funcionarios responsables de recursos
humanos y al asesor económico que determinen el origen del fondo
para el pago del complemento porcentual patronal.
Dado en la ciudad de Bilwi, Municipio de Puerto Cabezas Sede
Administrativo de la Regional de la Región Autónoma del Atlántico
Norte, a los Cuatro días del mes de Noviembre del año Dos Mil
Diez.
Téngase como Resolución
¡Publíquese y ejecútese!
'''

NI_UNICO = FRONT + '''APROBAR LA POLÍTICA DE IGUALDAD
DE GÉNERO EN EL CONTEXTO DE LOS PUEBLOS INDÍGENAS Y COMUNIDADES
ÉTNICAS DE LA REGIÓN AUTÓNOMA DEL ATLÁNTICO NORTE.
RESOLUCIÓN No. 04-03-11-2010, Aprobada el 03 de Noviembre
del 2010
CONSIDERANDO
I
Que la Constitución Política de la República de Nicaragua establece
la igualdad incondicional de todos los nicaragüenses.
II
Que el Estatuto de Autonomía reconoce la participación de las
mujeres en los órganos de administración regional.
Por Tanto:
RESUELVE
ÚNICO: Aprobar la política de Género Regional, para hacer funcionar
la igualdad de género en el contexto de los Pueblos Indígenas y
Comunidades étnicas como una herramienta para operativizar los
Objetivos planteados en el Estatuto de Autonomía y su Reglamento.
Dado en la ciudad de Bilwi, Municipio de Puerto Cabezas Sede
Administrativo de la Regional de la Región Autónoma del Atlántico
Norte, a los días tres del mes de Noviembre del año Dos Mil
Diez.
Téngase como Resolución
¡Publíquese y Cúmplase!
'''

MK = '''---
title: "STATUTI I KOMUNËS ÇAIR"
language: "sq"
---

## Neni 38

Komisioni për marëdhënie mes bashkësive i shqyrton Çështjet të cilat kanë të bëjnë me marëdhëniet mes bashkësive.

## Neni 39

Komisioni për Statut dhe Rregullativë ngreh iniciativë dhe i studion mendimet, propozimet dhe sugjerimet që i përkasin Statutit të Komunës.
Kryetari i Komisionit për statut, sipas funksionit është kryetari i Këshillit.

Neni 39 – a
Komisioni për Rregullativë:
Shqyrton kërkesat për dhënie të interpretimit autentik dhe përpilon propozime të interpretimit autentik të vendimeve;
Vërteton tekste të korrigjuara të Vendimeve dhe akteve tjera të Këshillit, nëse për atë me akte autorizohet;


## Neni 40

Komisioni për arsim dhe kulturë:

Shqyrton programet mësimore, planin financiar dhe llogarinë përfundimtare të shkollave fillore ;

Neni 40-a
Komisioni për veprimtari shoqërore:

Shqyrton çështje në lidhje me zhvillimin e sportit, zhvillimin dhe përmirësimin e kulturës fizike dhe aktivitete rekreative;

Neni 40-b
Në komunën Çair formohet Këshilli Rinorë si trup këshilldhënës në suaza të çështjeve rinore.

Neni 40-ç
Këshilli Rinorë numron 7 anëtarë.

## Neni 41

Kryetarin dhe anëtarët e komisioneve i zgjedh Këshilli i Komunës në propozim të Komisionit për zgjedhje dhe emërime.
'''

BR = '''---
title: "Decreto nº 6.177"
language: "pt"
---

DECRETO Nº 6.177, DE 2023

## Art. 1

Art. 1º O horário de funcionamento do Mercado Público Municipal, em caráter excepcional, será das 08:00 às 23:00 horas.

## Art. 2

Art. 2º. As despesas com limpeza do Mercado Público Municipal nos dias descritos no Art. 1º serão dos permissionários.

## Art. 3

Art. 3º. Poderão permanecer na parte interna do Mercado Municipal clientes até o limite de lotação.

Art. 4ª. Após as 22:00 horas o recolhimento das mesas e cadeiras da área externa são de
responsabilidade dos permissionários.

## Art. 5

Art. 5º. Em caso de comunicação de desrespeito pelos permissionários dos horários contidos neste Decreto, a fiscalização atuará.

## Art. 6

Art. 6º. Este Decreto entra em vigor na data de sua publicação.
'''


def build(text, unit):
    b, [(_, st)] = bundle([(rec('a', unit=unit), text.encode())])
    all_pass(b)
    rows = list(b.rows('node'))
    return rows, st


def provisions(rows):
    return [(n.get('label_raw'), (n.get('ext') or {}).get('path')) for n in rows if n['kind'] == 'provision']


def test_arto_articles_follow_the_recitals():
    rows, st = build(NI_ARTO, 's:ni-costa-caribe-norte')
    assert not st['whole_text'] and st['preamble'] == 1
    assert provisions(rows) == [('Arto. 1', ['art:1']), ('Arto. 2', ['art:2']), ('Arto. 3', ['art:3'])]
    pre, = [n for n in rows if n['kind'] == 'preamble']
    first = min(n['segments'][0][1] for n in rows if n['kind'] == 'provision')
    assert pre['segments'][-1][2] <= first


@pytest.mark.parametrize('a,b', [('Arto. 1.- Aprobar', 'Arto. 1 de la Ley 28 aprobar'),
                                 ('Arto. 2.- Mandatar', 'Arto. 2 de la misma ley, mandatar')])
def test_arto_reference_lines_open_no_article(a, b):
    rows, _ = build(NI_ARTO.replace(a, b), 's:ni-costa-caribe-norte')
    labels = [lab for lab, _ in provisions(rows)]
    assert labels.count('Arto. 1') + labels.count('Arto. 2') <= 1


def test_sole_article_after_resuelve():
    rows, st = build(NI_UNICO, 's:ni-costa-caribe-norte')
    assert not st['whole_text'] and st['preamble'] == 1
    assert provisions(rows) == [('ÚNICO', ['art:unico'])]
    closing = [n for n in rows if n['kind'] == 'furniture']
    assert closing and closing[0]['ext'].get('role') == 'closing'


@pytest.mark.parametrize('a,b', [('Por Tanto:\n', ''),
                                 ('RESUELVE\n', 'RESUELVE\nRESUELVE\n'),
                                 ('ÚNICO: Aprobar', 'Aprobar'),
                                 ('Diez.\n', 'Diez.\nÚNICO: Publíquese.\n')])
def test_sole_needs_recitals_one_verb_and_one_article(a, b):
    text = NI_UNICO.replace(a, b)
    if a == 'Por Tanto:\n':
        text = text.replace('CONSIDERANDO\n', '')
    rows, st = build(text, 's:ni-costa-caribe-norte')
    assert ('ÚNICO', ['art:unico']) not in provisions(rows)


def test_inserted_articles_between_headings():
    rows, _ = build(MK, 'l:mk-cair')
    assert provisions(rows) == [('Neni 38', ['art:38']), ('Neni 39', ['art:39']), ('Neni 39 – a', ['art:39-a']),
                                ('Neni 40', ['art:40']), ('Neni 40-a', ['art:40-a']), ('Neni 40-b', ['art:40-b']),
                                ('Neni 40-ç', ['art:40-ç']), ('Neni 41', ['art:41'])]


@pytest.mark.parametrize('a,b', [('Neni 39 – a\nKomisioni', 'Neni 39 – a\nkomisioni'),   # a wrapped reference
                                 ('Neni 39 – a\n', 'Neni 12 – a\n'),                      # not the open article
                                 ('Neni 39 – a\n', 'Ligji 39 – a\n')])                    # not the heading unit
def test_inserted_article_controls(a, b):
    rows, _ = build(MK.replace(a, b), 'l:mk-cair')
    assert not any(path[0].startswith('art:39-') or path[0].startswith('art:12-') for _, path in provisions(rows))
    assert ('Neni 40-a', ['art:40-a']) in provisions(rows)


def test_headless_ordinal_article_after_its_predecessor():
    rows, _ = build(BR, 'l:br-itapoa')
    assert [p for _, p in provisions(rows)] == [['art:%d' % i] for i in range(1, 7)]
    assert ('Art. 4ª', ['art:4']) in provisions(rows)


@pytest.mark.parametrize('a,b', [('Art. 4ª. Após', 'Art. 9ª. Após'),          # not the next number
                                 ('## Art. 5\n', '## Art. 4\n')])            # a heading holds the number
def test_headless_ordinal_controls(a, b):
    rows, _ = build(BR.replace(a, b), 'l:br-itapoa')
    labels = [lab for lab, _ in provisions(rows)]
    assert 'Art. 4ª' not in labels and 'Art. 9ª' not in labels


# l:pl-lack uchwala 2022/pl-mz-2022-0-9218 (held source; the quoted § 3 shortened)
PL_AMEND = """---
title: "Uchwała nr XXVIII/294/2022 Rady Gminy Łąck z dnia 30 sierpnia 2022 r."
language: "pl"
---
Na podstawie art. 42 ust. 7 ustawy z dnia 26 stycznia 1982 r. – Karta Nauczyciela (t.j. Dz. U. z 2021 r. poz. 1762; zm.:
Dz. U. z 2022 r. poz. 935 i poz. 1116.) Rada Gminy Łąck, uchwala co następuje:
## § 1.
 W uchwale nr XI/212/2021 Rady Gminy Łąck z dnia 29 czerwca 2021 r. w sprawie zasad udzielania
i rozmiaru obniżek tygodniowego obowiązkowego wymiaru godzin zajęć nauczycielom, którym powierzono
stanowiska kierownicze, obowiązujących w przedszkolach
i szkołach, prowadzonych przez Gminę Łąck § 3 otrzymuje brzmienie:
## § 3.
 Określa się tygodniowy obowiązkowy wymiar godzin zajęć: pedagogów, pedagogów specjalnych,
psychologów, logopedów, terapeutów pedagogicznych, doradców zawodowych;
 - według następujących norm:
## § 2.
 Wykonanie uchwały powierza się Wójtowi Gminy Łąck.

## § 3.
 Uchwała wchodzi w życie po upływie 14 dni od dnia ogłoszenia w Dzienniku Urzędowym
Województwa Mazowieckiego.
"""

# l:us-sioux-falls ordinance 2003/39-03 (held source; rate tables and two sections left out)
US_AMEND = """---
title: "Ordinance 39-03"
language: "en"
---
AN ORDINANCE OF THE CITY OF SIOUX FALLS, SD, AMENDING THE REVISED
ORDINANCES OF THE CITY REVISING CERTAIN WATER RATES.
BE IT ORDAINED BY THE CITY OF SIOUX FALLS, SD:
## Section 1.
Section 1. That Sections 41-57, 41-58, and 41-66 of the Revised Ordinances
of Sioux Falls, SD, are hereby amended to read as follows:
## Sec. 41-57.
Sec. 41-57. Schedule.
         The schedule of rates to be charged by the city for water furnished by the city to
consumers thereof shall be as set out in this division.
## Sec. 41-58.
Sec. 41-58. Residential—Inside city limits.
       The following rates are hereby established for consumers taking water from the city
water system within the city limits for residential purposes:
## Sec. 41-66.
Sec. 41-66. Fire service.
       The charge for fire service shall be as set out in this division.
## Section 2.
Section 2. This ordinance shall be effective on June 5, 2003.
"""

# l:ca-brampton bylaw 2019/010-2019 (held source): the replaced 'Section 3' carries the amending by-law's
# own next number, so it is not certain from the structure alone and stays as printed
CA_AMEND = """---
title: "To Amend Municipal Officials By-law 84-2008, as amended"
language: "en"
---
THE CORPORATION OF THE CITY OF BRAMPTON

BY-LAW

## Section 1
1. That Section 2 of By-law 84-2008 be amended by deleting the name and the duties of the position for
all purposes under the Municipal Act, 2001, City by-laws and policies.

## Section 2
2. Section3 of By-law 84-2008, as amended, be deleted and replaced as follows:

## Section 3
3.         That Bruce Zvaniga be appointed as Commissioner, Public Works
                 and Engineering Department.


ENACTED and PASSED this 23rd day of January, 2019.
"""


def _provs(rows):
    return [(n['ext']['path'][0], n['segments'][0][1], n['segments'][-1][2]) for n in rows if n['kind'] == 'provision']


def test_quoted_paragraph_stays_in_the_amending_paragraph():
    rows, _ = build(PL_AMEND, 'l:pl-lack')
    provs = _provs(rows)
    assert [p[0] for p in provs] == ['par:1', 'par:2', 'par:3']
    assert 'Określa się tygodniowy' in PL_AMEND.encode()[provs[0][1]:provs[0][2]].decode()


def test_quoted_sections_stay_in_the_amending_section():
    rows, _ = build(US_AMEND, 'l:us-sioux-falls')
    assert [p[0] for p in _provs(rows)] == ['sec:1', 'sec:2']


@pytest.mark.parametrize('a,b', [('§ 3 otrzymuje brzmienie:', '§ 3 stosuje się odpowiednio.'),   # no instruction
                                 ('Gminę Łąck § 3 otrzymuje', 'Gminę Łąck § 5 otrzymuje')])     # another unit named
def test_quoted_fold_controls(a, b):
    rows, _ = build(PL_AMEND.replace(a, b), 'l:pl-lack')
    assert [p[0] for p in _provs(rows)] == ['par:1', 'par:3', 'par:2', 'par:3']


def test_successor_number_is_not_folded():
    rows, _ = build(CA_AMEND, 'l:ca-brampton')
    assert [p[0] for p in _provs(rows)] == ['sec:1', 'sec:2', 'sec:3']


def test_list_after_as_follows_is_no_amendment():
    text = US_AMEND.replace('are hereby amended to read as follows:', 'are as follows:')
    rows, _ = build(text, 'l:us-sioux-falls')
    assert 'sec:41-57' in [p[0] for p in _provs(rows)]


def test_execution_formula_before_the_place_line_is_closing():
    # s:ni-costa-caribe-norte 2010/05-03-11-2010 prints 'Téngase como Resolución / ¡Publíquese y Cúmplase!'
    # before 'Dado en ...'
    tail = ('Téngase como Resolución\n¡Publíquese y Cúmplase!\nDado en la ciudad de Bilwi, Municipio de Puerto '
            'Cabezas Sede\nAdministrativo de la Regional de la Región Autónoma del Atlántico\nNorte, a los días '
            'tres del mes de Noviembre del año Dos Mil Diez.\n')
    text = NI_UNICO[:NI_UNICO.index('Dado en')] + tail
    rows, _ = build(text, 's:ni-costa-caribe-norte')
    art, = [n for n in rows if n['kind'] == 'provision']
    closing, = [n for n in rows if n['kind'] == 'furniture']
    data = text.encode()
    assert data[closing['segments'][0][1]:].decode().startswith('Téngase como Resolución')
    assert 'Téngase' not in data[art['segments'][0][1]:art['segments'][-1][2]].decode()


# l:lt-vilniaus-miesto decision 2021/02c8101051bc11ec862fdcbc8b3e3e05 (held source; points and the approved
# regulations shortened)
LT = '''---
title: "Dėl Vilniaus miesto jaunimo reikalų tarybos nuostatų patvirtinimo"
number: "1-1239"
language: "lt"
---
VILNIAUS MIESTO SAVIVALDYBĖS
TARYBA
SPRENDIMAS
DĖL VILNIAUS MIESTO JAUNIMO REIKALŲ TARYBOS NUOSTATŲ PATVIRTINIMO
2021 m. lapkričio 17 d.   Nr. 1-1239
Vilnius
Vadovaudamasi Lietuvos Respublikos jaunimo politikos pagrindų įstatymo 5 straipsnio 3 dalimi, Vilniaus miesto savivaldybės taryba nusprendžia:
1. Patvirtinti Vilniaus miesto jaunimo reikalų tarybos nuostatus (pridedama).
2. Pripažinti netekusiu galios Vilniaus miesto savivaldybės tarybos 2019 m. rugsėjo 12 d. sprendimą Nr. 1-212.
Mero pavaduotojas                                                                                       Tomas Gulbinas
PATVIRTINTA
Vilniaus miesto savivaldybės tarybos
2021 m. lapkričio 17 d.
sprendimu Nr. 1-1239
VILNIAUS MIESTO JAUNIMO REIKALŲ TARYBOS NUOSTATAI
I. BENDROSIOS NUOSTATOS
1.  Vilniaus miesto jaunimo reikalų tarybos nuostatai (toliau – Nuostatai) nustato Vilniaus miesto jaunimo reikalų tarybos sudarymo tvarką.
2.  Nuostatai parengti vadovaujantis Savivaldybių jaunimo reikalų tarybų pavyzdiniais nuostatais.
II. JAUNIMO REIKALŲ TARYBOS VEIKLOS TIKSLAI IR FUNKCIJOS
3.   Jaunimo reikalų tarybos veiklos tikslai:
3.1. nagrinėti su jaunimo politika Savivaldybėje susijusius klausimus;
'''


def test_approved_document_after_the_signer_is_an_annex():
    rows, st = build(LT, 'l:lt-vilniaus-miesto')
    ann, = [n for n in rows if n['kind'] == 'annex']
    data = LT.encode()
    assert data[ann['segments'][0][1]:].decode().startswith('PATVIRTINTA\nVilniaus miesto')
    assert all(n['segments'][-1][2] <= ann['segments'][0][1] for n in rows if n['kind'] == 'provision'
               and not n['ext']['path'][0].startswith('ann:'))


def test_approved_document_reads_into_chapters_and_points():
    # the approved regulations hold chapters (I., II.) and points numbered on through them (F7)
    rows, _ = build(LT, 'l:lt-vilniaus-miesto')
    data = LT.encode()
    get = lambda n: data[n['segments'][0][1]:n['segments'][-1][2]].decode()
    ann, = [n for n in rows if n['kind'] == 'annex']
    kids = lambda p: sorted((n for n in rows if n['parent_key'] == p['node_key']), key=lambda n: n['ord'])
    assert [n['kind'] for n in kids(ann)] == ['heading', 'division', 'division']
    assert get(kids(ann)[0]).startswith('PATVIRTINTA') and get(kids(ann)[0]).endswith('NUOSTATAI')
    one, two = kids(ann)[1:]
    assert [get(n) for n in kids(one) if n['kind'] == 'heading'] == ['I. BENDROSIOS NUOSTATOS']
    assert [(n['label_raw'], n['ext']['path']) for n in kids(one) + kids(two) if n['kind'] == 'provision'] == [
        ('1.', ['ann:1', 'pt:1']), ('2.', ['ann:1', 'pt:2']), ('3.', ['ann:1', 'pt:3'])]
    assert get(kids(two)[-1]).endswith('susijusius klausimus;')




@pytest.mark.parametrize('second', ['III. JAUNIMO REIKALŲ TARYBOS VEIKLOS TIKSLAI IR FUNKCIJOS',   # II repealed, left out
                                    'II. SKYRIUS  JAUNIMO REIKALŲ TARYBOS VEIKLOS TIKSLAI'])     # dotted SKYRIUS line
def test_approved_document_chapter_forms(second):
    text = LT.replace('II. JAUNIMO REIKALŲ TARYBOS VEIKLOS TIKSLAI IR FUNKCIJOS', second)
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert [n['kind'] for n in rows if n['parent_key'] == ann['node_key']] == ['heading', 'division', 'division']


@pytest.mark.parametrize('verb,first', [
    ('taryba n u s p r e n d ž i a patvirtinti nuostatus (pridedama).', 'patvirtinti nuostatus'),   # l:lt-kauno-rajono 2013
    ('taryba nusprendžia\npatvirtinti nuostatus (pridedama).', 'patvirtinti nuostatus'),           # l:lt-neringos 2021
])
def test_lt_verb_without_colon_ends_the_preamble(verb, first):
    text = (LT.replace('taryba nusprendžia:\n1. Patvirtinti Vilniaus miesto jaunimo reikalų tarybos nuostatus (pridedama).\n'
                       '2. Pripažinti netekusiu galios Vilniaus miesto savivaldybės tarybos 2019 m. rugsėjo 12 d. sprendimą '
                       'Nr. 1-212.\n', verb + '\n'))
    rows, st = build(text, 'l:lt-vilniaus-miesto')
    data = text.encode()
    get = lambda n: data[n['segments'][0][1]:n['segments'][-1][2]].decode()
    top = [n for n in rows if n['kind'] in ('preamble', 'provision') and n['ext']['path'][0] in ('pre', 'text')]
    assert [n['kind'] for n in top] == ['preamble', 'provision'] and not st['whole_text']
    assert get(top[0]).rstrip().endswith(('n u s p r e n d ž i a', 'nusprendžia')) and get(top[1]).startswith(first)
    assert [n for n in rows if n['kind'] == 'annex']


def test_decision_appendices_after_its_points():
    # 2:lt-seimas-government-resolutions-04 historic 1131100NUTA00000961: '1 priedas' after the decision's points
    text = LT[:LT.index('PATVIRTINTA')] + '1 priedas\n(Lietuvos Respublikos Vyriausybės\n2013 m. spalio 23 d. nutarimo Nr. 961\n' \
        'redakcija)\nPAŽYMOS PAVYZDYS\n\n2 priedas\nFORMA\n'
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    anns = [(n.get('label_raw'), n['ext']['path']) for n in rows if n['kind'] == 'annex']
    assert anns == [('1 priedas', ['ann:p1']), ('2 priedas', ['ann:p2'])]

@pytest.mark.parametrize('signers', [
    'Energetikos ministras,\nlaikinai einantis ekonomikos ir inovacijų ministro pareigas      Žygimantas Vaičiūnas',
    'Aplinkos ministras, pavaduojantis\nžemės ūkio ministrą      Valentinas Mazuronis',
    'Direktoriaus pavaduotoja,      Violeta Latvienė\npavaduojanti direktorių',
    'L. E. MINISTRO PIRMININKO PAREIGAS      GEDIMINAS KIRKILAS'])
def test_signer_office_on_two_lines_is_closing(signers):
    # 2:lt-seimas-government-resolutions tar 2020/13032, 2014/144b2e14..., national-normative-01 2026/09010 (F10)
    first, *rest = signers.split('\n')
    text = LT.replace('Mero pavaduotojas', 'Ministras Pirmininkas').replace('Tomas Gulbinas\n', 'Tomas Gulbinas\n' + signers + '\n')
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    data = text.encode()
    closing = [data[n['segments'][0][1]:n['segments'][-1][2]].decode() for n in rows
               if n['kind'] == 'furniture' and (n.get('ext') or {}).get('role') != 'folio']
    assert any(x.startswith('Ministras Pirmininkas') and x.rstrip().endswith(signers.split('\n')[-1]) for x in closing)


def test_signer_line_above_a_printed_rule_is_closing():
    # 2:lt-seimas-government-resolutions historic decisions: the signer, then a rule line, then the approved document
    text = LT.replace('Tomas Gulbinas\n', 'Tomas Gulbinas\n\n______________\n')
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    data = text.encode()
    closing = [data[n['segments'][0][1]:n['segments'][-1][2]].decode() for n in rows
               if n['kind'] == 'furniture' and (n.get('ext') or {}).get('role') != 'folio']
    assert any(x.startswith('Mero pavaduotojas') and x.endswith('______________') for x in closing)

def test_approved_document_points_after_change_notes_and_its_appendix():
    # consolidated TAR texts (2:lt-seimas-government-resolutions-04 tar 2018/12063): a change note without end stop
    # before the next point, blank lines between points; the appendix after the last point is an annex inside it
    text = LT.replace('2.  Nuostatai parengti', 'Punkto pakeitimai:\nNr. 1356, 2018-12-27, paskelbta TAR\n\n'
                      '2.  Nuostatai parengti') + '4. Taryba renkasi kas ketvirtį.\n\nNuostatų\n1 priedas\nPRAŠYMO FORMA\n'
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    data = text.encode()
    get = lambda n: data[n['segments'][0][1]:n['segments'][-1][2]].decode()
    inner = [n for n in rows if n['kind'] in ('provision', 'annex') and n['ext']['path'][0] == 'ann:1']
    assert [(n["kind"], n.get("label_raw"), n["ext"]["path"]) for n in inner] == [
        ('annex', None, ['ann:1']), ('provision', '1.', ['ann:1', 'pt:1']), ('provision', '2.', ['ann:1', 'pt:2']),
        ('provision', '3.', ['ann:1', 'pt:3']), ('provision', '4.', ['ann:1', 'pt:4']),
        ('annex', '1 priedas', ['ann:1', 'ann:p1'])]
    assert get(inner[-1]).startswith('Nuostatų\n1 priedas\nPRAŠYMO FORMA')   # its head names the document (F10)

@pytest.mark.parametrize('a,b', [('sprendimu Nr. 1-1239\nVILNIAUS', 'sprendimu Nr. 1-212\nVILNIAUS'),  # another act
                                 ('taryba nusprendžia:\n1. Patvirtinti', 'taryba\nPatvirtinti'),        # no operative words
                                 ('sprendimu Nr. 1-1239\nVILNIAUS', 'sprendimu\nVILNIAUS')])            # no number
def test_approval_stamp_controls(a, b):
    text = LT.replace(a, b)
    if a.startswith('taryba'):
        text = text.replace('2. Pripažinti', 'Pripažinti')
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    assert not [n for n in rows if n['kind'] == 'annex']


# 2:co-national-decrees-resolutions-normogramas resolucion CREG 140 de 2014 (held source, the quoted article shortened): the instruction is
# printed in the amending article's own heading line
CO = '''---
title: "Resolución 140 de 2014"
language: "es"
---
RESOLUCIÓN 140 DE 2014

LA COMISIÓN DE REGULACIÓN DE ENERGÍA Y GAS

RESUELVE:

## ARTÍCULO 1o. Modificar el artículo 12 de la Resolución CREG 063 de 2013, el cual queda así:

## Artículo 12. Condiciones Técnicas. Los requisitos y consideraciones técnicas serán los establecidos en el Reglamento.

## ARTÍCULO 2o. VIGENCIA DE LA PRESENTE RESOLUCIÓN. La presente resolución rige a partir de su publicación.
'''


def test_instruction_in_the_amending_heading():
    # layout level: the full build of this excerpt fails C04 content keys on the parent commit too
    from compiler.frontends.landact import adapter
    lines, fm, front, chunks, whole = adapter.layout(CO, 'co')
    assert [c['path'][0] for c in chunks] == ['pre', 'art:1o', 'art:2o']
    assert 'Artículo 12.' in '\n'.join(lines[chunks[1]['a']:chunks[1]['b']])


@pytest.mark.parametrize('a,b', [('PATVIRTINTA\n', 'Patvirtinta\n'),
                                 ('sprendimu Nr. 1-1239\n', 'sprendimu Nr. 1-212\n(Vilniaus miesto savivaldybės tarybos\n'
                                  '2021 m. lapkričio 17 d. sprendimo Nr. 1-1239\nredakcija)\n')])
def test_approval_stamp_variants(a, b):
    # title-case stamp line; the act's own number given as the edition of an earlier approval
    rows, _ = build(LT.replace(a, b), 'l:lt-vilniaus-miesto')
    assert len([n for n in rows if n['kind'] == 'annex']) == 1


def test_signer_line_before_the_approved_document_is_closing():
    rows, _ = build(LT, 'l:lt-vilniaus-miesto')
    data = LT.encode()
    closing, = [n for n in rows if n['kind'] == 'furniture' and (n.get('ext') or {}).get('role') == 'closing']
    assert data[closing['segments'][0][1]:closing['segments'][-1][2]].decode().strip().startswith('Mero pavaduotojas')
    assert not any('Gulbinas' in data[n['segments'][0][1]:n['segments'][-1][2]].decode()
                   for n in rows if n['kind'] == 'provision')


def test_signer_cut_needs_office_and_name_apart():
    text = LT.replace('Mero pavaduotojas                                                                                       Tomas Gulbinas',
                      'Mero pavaduotojas Tomas Gulbinas')
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    assert not [n for n in rows if n['kind'] == 'furniture' and (n.get('ext') or {}).get('role') == 'closing']


# 2:co-ica-national-resolutions resolution 2020/72221 (held source, articles shortened)
CO_ICA = '''---
title: "Resolución 72221 de 2020"
language: "es"
---
RESOLUCIÓN No. 72221

## ARTÍCULO 6. OBLIGACIONES. Se debe cumplir con lo siguiente:
           6.1. Sembrar únicamente semilla autorizada por el ICA.

## ARTÍCULO 7. PROHIBICIONES Los agricultores y distribuidores de cultivares
           7.2.3. Conservar, guardar o almacenar cualquier semilla de cultivos
                  genéticamente modificados con el fin de utilizarlas para cualquier
                  otro uso distinto al acordado con el titular del cultivar.

## ARTÍCULO        8.    SANCIONES. El incumplimiento de cualquiera de las
  disposiciones de la presente Resolución se sancionará de conformidad con lo
  establecido en los artículos 156 y 157 de la Ley 1955 de 2019.


## ARTÍCULO 9. INSPECCION, VIGILANCIA Y CONTROL OFICIAL. Los
  funcionarios del ICA tendrán el carácter de Inspectores de Policía Sanitaria.
'''


def test_spaced_article_designation_is_its_own_article():
    rows, _ = build(CO_ICA, '2:co-ica-national-resolutions')
    provs = [(n.get('label_raw'), n['ext']['path'][0]) for n in rows if n['kind'] == 'provision']
    assert [p for _, p in provs] == ['art:6', 'art:7', 'art:8', 'art:9']
    assert provs[2][0].startswith('ARTÍCULO        8')


def test_lt_decision_points_after_the_enacting_verb():
    rows, st = build(LT, 'l:lt-vilniaus-miesto')
    assert st['preamble'] == 1
    assert [(n['label_raw'], n['ext']['path']) for n in rows if n['kind'] == 'provision'
            and not n['ext']['path'][0].startswith('ann:')] == [('1.', ['pt:1']), ('2.', ['pt:2'])]


@pytest.mark.parametrize('a,b', [('2. Pripažinti', '3. Pripažinti'),                       # a gap in the points
                                 ('taryba nusprendžia:\n1. Patvirtinti', 'taryba nusprendžia:\nPatvirtinti')])
def test_lt_decision_controls(a, b):
    rows, _ = build(LT.replace(a, b), 'l:lt-vilniaus-miesto')
    assert not any((n.get('ext') or {}).get('path', [''])[0].startswith('pt:2') for n in rows)


def test_lt_unnumbered_operative_text_follows_the_preamble():
    text = LT.replace('taryba nusprendžia:\n1. Patvirtinti', 'taryba nusprendžia:\nPatvirtinti').replace('2. Pripažinti', 'Pripažinti')
    rows, st = build(text, 'l:lt-vilniaus-miesto')
    pre, = [n for n in rows if n['kind'] == 'preamble']
    prov, = [n for n in rows if n['kind'] == 'provision' and not n['ext']['path'][0].startswith('ann:')]
    data = text.encode()
    assert data[pre['segments'][0][1]:pre['segments'][-1][2]].decode().rstrip().endswith('nusprendžia:')
    assert data[prov['segments'][0][1]:].decode().startswith('Patvirtinti Vilniaus')
    assert not st['whole_text']


# l:sk-trencin vzn 2024/18-2024 (held source, articles and the market rules shortened)
SK = '''---
title: "všeobecne záväzné nariadenie Mesta Trenčín č. 18/2024"
language: "sk"
---
- schválené Mestským zastupiteľstvom v Trenčíne dňa 29.05.2024 uznesením č. 621,
účinnosť: 14.06.2024
Mesto Trenčín na základe samostatnej pôsobnosti podľa článku 68 Ústavy Slovenskej
republiky
vydáva
všeobecne záväzné nariadenie Mesta Trenčín č. 18/2024, ktorým sa schvaľuje
Trhový poriadok príležitostného trhu „Car At Festival“
## Článok 1
Úvodné ustanovenie
Mesto Trenčín týmto Všeobecne záväzným nariadením (ďalej len VZN) schvaľuje
Trhový poriadok príležitostného trhu „Car At Festival“.
## Článok 2
Záverečné ustanovenia
1. Toto VZN bolo schválené Mestským zastupiteľstvom v Trenčíne dňa 29.5.2024
a nadobúda účinnosť pätnástym dňom od jeho vyvesenia na úradnej tabuli mesta.

Mgr. Richard Rybníček v.r.
primátor mesta
Príloha č. 1 k VZN č. 18/2024

TRHOVÝ PORIADOK
príležitostného trhu „Car At Festival“

## §1

Určenie priestranstva

1. Trhový poriadok platí pre príležitostný trh „Car At Festival“.

## §2

Druh predávaných výrobkov a poskytovaných služieb

1. Na príležitostnom trhu je povolený predaj výrobkov.

## §3

Podmienky predaja

1. Predávajúci je povinný dodržiavať trhový poriadok.
'''


def test_sk_attachment_after_the_act_articles():
    rows, _ = build(SK, 'l:sk-trencin')
    assert [(n['label_raw'], n['ext']['path'][0]) for n in rows if n['kind'] == 'provision'] == [
        ('Článok 1', 'art:1'), ('Článok 2', 'art:2')]
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert SK.encode()[ann['segments'][0][1]:].decode().startswith('Príloha č. 1 k VZN')


@pytest.mark.parametrize('head,label,path', [
    ('Príloha č. l', 'Príloha č. l', 'ann:1'),      # l:sk-poprad 2015/02: the figure 1 read as a letter (OCR) (F10)
    ('Príloha', 'Príloha', 'ann:c1'),                # l:sk-kosice 2018: the one attachment without a number (F10)
    ('## Príloha', 'Príloha', 'ann:c1')])            # l:sk-zilina 2026 dodatok 1
def test_sk_attachment_head_forms(head, label, path):
    text = SK.replace('Príloha č. 1 k VZN č. 18/2024\n', head + '\n')
    rows, _ = build(text, 'l:sk-trencin')
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert (ann['label_raw'], ann['ext']['path']) == (label, [path])
    assert text.encode()[ann['segments'][0][1]:].decode().startswith(head)


def test_sk_part_lines_over_a_sentence_case_title_are_divisions():
    # l:sk-kosice nariadenie 14 (DTMK): 'Časť II.' / 'Definície' over '## §2', held inside §1 before (F10)
    text = SK.replace('## Článok 1\n', 'Časť I.\n\nÚvodné časti\n\n## Článok 1\n').replace(
        '## Článok 2\n', 'Časť II.\n\nZáverečné časti\n\n## Článok 2\n')
    rows, _ = build(text, 'l:sk-trencin')
    data = text.encode()
    divs = [n for n in rows if n['kind'] == 'division']
    heads = [data[h['segments'][0][1]:h['segments'][-1][2]].decode().split('\n')[0] for d in divs for h in rows
             if h['kind'] == 'heading' and h['parent_key'] == d['node_key']]
    assert heads == ['Časť I.', 'Časť II.']
    assert not any('Časť II.' in data[n['segments'][0][1]:n['segments'][-1][2]].decode() for n in rows
                   if n['kind'] == 'provision')


def test_sk_listed_attachments_are_no_heads():
    text = SK.replace('Príloha č. 1 k VZN č. 18/2024\n', 'Príloha č. 1     Trhový poriadok\n')
    rows, _ = build(text, 'l:sk-trencin')
    assert not [n for n in rows if n['kind'] == 'annex']


# 2:lt-seimas-national-normative-01 tar 2017/17211 (held source; the amended text and the signer shortened): an order
# whose points carry the verb printed spaced ('1. P a k e i č i u', '2. N u s t a t a u') (F5)
LT_SPACED = '''---
title: "Dėl Valstybinės atominės energetikos saugos inspekcijos viršininko 2015 m. gegužės 27 d. įsakymo Nr. 22.3-103 pakeitimo"
language: "lt"
---
VALSTYBINĖS ATOMINĖS ENERGETIKOS SAUGOS INSPEKCIJOS VIRŠININKAS
ĮSAKYMAS DĖL ValstybinĖs atominės energetikos saugos inspekcijos viršininko 2015 m. gegužės 27 d. įsakymO Nr. 22.3-103
2017 m. spalio 31 d. Nr. 22.3-202
Vilnius


1. P a k e i č i u Branduolinės saugos reikalavimų BSR-3.2.1-2015 3.7 papunktį ir jį išdėstau taip:


„3.7.   Branduolinės saugos reikalavimai BSR-1.9.1-2017.“


2. N u s t a t a u, kad šis įsakymas įsigalioja 2018 m. vasario 6 dieną.
'''


def test_lt_order_points_with_spaced_verbs():
    rows, _ = build(LT_SPACED, 'l:lt-test')
    assert [p for _, p in provisions(rows)] == [['pt:1'], ['pt:2']]
    assert [n for n in rows if n['kind'] == 'preamble']


def test_lt_spaced_verb_control():
    rows, _ = build(LT_SPACED.replace('1. P a k e i č i u', '1. P a k e i t i m a s'), 'l:lt-test')
    assert [p for _, p in provisions(rows)] != [['pt:1'], ['pt:2']]


def test_lt_lower_case_spaced_verb_inside_the_enacting_sentence():
    # 2:lt-seimas-national-normative-01 tar 2019/16410 (shortened): 'Vadovaudamasis ...,' / 't v i r t i n u ... (pridedama).'
    text = LT_SPACED.replace("""1. P a k e i č i u Branduolinės saugos reikalavimų BSR-3.2.1-2015 3.7 papunktį ir jį išdėstau taip:


„3.7.   Branduolinės saugos reikalavimai BSR-1.9.1-2017.“


2. N u s t a t a u, kad šis įsakymas įsigalioja 2018 m. vasario 6 dieną.""",
                             """Vadovaudamasis Lietuvos Respublikos branduolinės energijos įstatymo 22 straipsniu,
t v i r t i n u Vaizduojamojo meno paslaugų sektoriaus profesinį standartą (pridedama).""")
    rows, _ = build(text, 'l:lt-test')
    assert [p for _, p in provisions(rows)] == [['text']]
    assert [n for n in rows if n['kind'] == 'preamble']


def test_lt_document_approved_by_a_spaced_verb_is_an_annex():
    # 2:lt-seimas-national-normative-01 tar 2019/16410 (shortened): the approved standard after the signer
    text = LT_SPACED.replace("""1. P a k e i č i u Branduolinės saugos reikalavimų BSR-3.2.1-2015 3.7 papunktį ir jį išdėstau taip:


„3.7.   Branduolinės saugos reikalavimai BSR-1.9.1-2017.“


2. N u s t a t a u, kad šis įsakymas įsigalioja 2018 m. vasario 6 dieną.""",
                             """Vadovaudamasis Lietuvos Respublikos branduolinės energijos įstatymo 22 straipsniu,
t v i r t i n u Vaizduojamojo meno paslaugų sektoriaus profesinį standartą (pridedama).

PATVIRTINTA
Kvalifikacijų ir profesinio mokymo plėtros
centro direktoriaus 2019 m. spalio 11 d.
įsakymu Nr. V1-177

VAIZDUOJAMOJO MENO PASLAUGŲ SEKTORIAUS PROFESINIS STANDARTAS
I SKYRIUS
BENDROSIOS NUOSTATOS
1. Profesinis standartas apibrėžia sektoriaus kvalifikacijas.""")
    rows, _ = build(text, 'l:lt-test')
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert text.encode()[ann['segments'][0][1]:].decode().startswith('PATVIRTINTA\nKvalifikacijų')



# F10: chapter lines in other letter case, numbers the source leaves out, appendices with their own chapters
@pytest.mark.parametrize('first,second', [
    ('I skyrius\nBENDROSIOS NUOSTATOS', 'II skyrius\nJAUNIMO REIKALŲ TARYBOS VEIKLOS TIKSLAI'),   # tar 2016/01573
    ('I. Bendrosios nuostatos', 'II. Jaunimo reikalų tarybos veiklos tikslai ir funkcijos'),     # sentence case
])
def test_approved_document_chapter_case_forms(first, second):
    text = LT.replace('I. BENDROSIOS NUOSTATOS', first).replace(
        'II. JAUNIMO REIKALŲ TARYBOS VEIKLOS TIKSLAI IR FUNKCIJOS', second)
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert [n['kind'] for n in rows if n['parent_key'] == ann['node_key']] == ['heading', 'division', 'division']


def test_approved_document_numbers_left_out_and_point_without_number():
    # '3.' printed as '5.' (3, 4 not printed anywhere later): the point keeps its printed number
    rows, _ = build(LT.replace('3.   Jaunimo', '5.   Jaunimo'), 'l:lt-vilniaus-miesto')
    assert [(n.get('label_raw'), n['ext']['path']) for n in rows if n['kind'] == 'provision'
            and n['ext']['path'][0] == 'ann:1'][-1] == ('5.', ['ann:1', 'pt:5'])
    # point 3 printed without its number, its sub-point 3.1. numbered (l:lt-silales-rajono 2023): it opens at its lead-in
    text = LT.replace('3.   Jaunimo reikalų tarybos veiklos tikslai:', 'Jaunimo reikalų tarybos veiklos tikslai:')
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    last = [n for n in rows if n['kind'] == 'provision' and n['ext']['path'][0] == 'ann:1'][-1]
    assert (last.get('label_raw'), last['ext']['path']) == (None, ['ann:1', 'pt:3'])
    assert text.encode()[last['segments'][0][1]:].decode().startswith('Jaunimo reikalų tarybos veiklos tikslai:')


def test_appendix_with_its_own_chapters_is_read_inside_the_approved_document():
    # l:lt-vilniaus-miesto 2021 (a model agreement as 1 priedas): its chapters and points; a chapter without points
    # (the parties' signatures) holds its text; the head starts at the document's name above '1 priedas'
    text = LT + ('4. Taryba renkasi kas ketvirtį.\n\nNuostatų\n1 priedas\nSUSITARIMO FORMA\nI. SUSITARIMO DALYKAS\n'
                 '1. Šalys susitaria dėl kaimynijos tvarkymo.\n2. Susitarimas galioja vienus metus.\nII. ŠALIŲ PARAŠAI\n'
                 'Savivaldybė      Kaimynija\n')
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    app, = [n for n in rows if n['kind'] == 'annex' and n['ext']['path'] == ['ann:1', 'ann:p1']]
    assert app['label_raw'] == '1 priedas'
    assert text.encode()[app['segments'][0][1]:].decode().startswith('Nuostatų\n1 priedas')
    assert [n['ext']['path'] for n in rows if n['kind'] == 'provision' and n['ext']['path'][:2] == ['ann:1', 'ann:p1']] == [
        ['ann:1', 'ann:p1', 'pt:1'], ['ann:1', 'ann:p1', 'pt:2'], ['ann:1', 'ann:p1', 'txt:2']]
    assert len([n for n in rows if n['kind'] == 'division' and n['parent_key'] == app['node_key']]) == 2


@pytest.mark.parametrize('a,b', [('PATVIRTINTA\n', 'PRITARTA\n'),                        # a council endorses statutes
                                 ('sprendimu Nr. 1-1239\nVILNIAUS', 'sprendimu Nr. 1–1239\nVILNIAUS'),   # en dash
                                 ('2021 m. lapkričio 17 d.\nsprendimu', '2021-11-17sprendimu')])   # date glued
def test_approval_stamp_forms(a, b):
    rows, _ = build(LT.replace(a, b), 'l:lt-vilniaus-miesto')
    assert len([n for n in rows if n['kind'] == 'annex']) == 1


def test_lt_order_of_two_officers_and_quoted_title_line():
    # an order two officers sign together ('1. P a k e i č i a m e'); a title line opening with the quoted title of
    # the act it amends closes its quotation before the verb (tar 2018/01923)
    text = LT_SPACED.replace('1. P a k e i č i u', '1. P a k e i č i a m e').replace('2. N u s t a t a u', '2. N u s t a t o m e')
    rows, _ = build(text, 'l:lt-test')
    assert [p for _, p in provisions(rows)] == [['pt:1'], ['pt:2']]
    quoted = '22.3-103\n„BRANDUOLINĖS SAUGOS REIKALAVIMŲ“ PAKEITIMO\n'
    rows, _ = build(LT_SPACED.replace('22.3-103\n', quoted, 1), 'l:lt-test')
    assert [p for _, p in provisions(rows)] == [['pt:1'], ['pt:2']]
    rows, _ = build(LT_SPACED.replace('22.3-103\n', quoted.replace('“', ''), 1), 'l:lt-test')   # left open: control
    assert [p for _, p in provisions(rows)] != [['pt:1'], ['pt:2']]


def test_approved_form_fields_are_no_heading():
    # tar 2017/05487 (medicine licence forms): 50-66 lines of form fields before point 1 are no heading (F10)
    fields = ''.join('Laukas %s\nField %s\n' % (chr(65 + i), chr(65 + i)) for i in range(16))
    text = LT.replace('VILNIAUS MIESTO JAUNIMO REIKALŲ TARYBOS NUOSTATAI\n',
                      'VILNIAUS MIESTO JAUNIMO REIKALŲ TARYBOS NUOSTATAI\n' + fields)
    rows, _ = build(text, 'l:lt-vilniaus-miesto')
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert not [n for n in rows if n['parent_key'] == ann['node_key']]


def test_lt_roman_numerals_read_from_the_right():
    from compiler.frontends.landact import merged
    assert [merged._roman(x) for x in ('IV', 'XIV', 'XIX', 'IIX', 'VIII')] == [4, 14, 19, 8, 8]


# l:me-budva 2026/1608 (shortened): the general and the special part of a budget decision are part headings (F10)
ME_BUDGET = '''---
title: "Odluka o budžetu Opštine za 2026. godinu"
language: "sr-Latn"
---
Na osnovu člana 28 Zakona o finansiranju lokalne samouprave, Skupština Opštine, na sjednici održanoj 20. decembra 2025. godine, donijela je
ODLUKU
O BUDŽETU OPŠTINE ZA 2026. GODINU
I - OPŠTI DIO
## Član 1
Budžet Opštine za 2026. godinu sastoji se od primitaka i izdataka.
## Član 2
Primici budžeta utvrđuju se u iznosu od 1.000.000,00 eura.
II - POSEBNI DIO
## Član 3
Izdaci budžeta raspoređuju se po potrošačkim jedinicama.
## Član 4
Ova odluka stupa na snagu osmog dana od dana objavljivanja.
'''


@pytest.mark.parametrize('second_language', [False, True])
def test_me_budget_parts_are_divisions(second_language):
    text = ME_BUDGET + ('VENDIM\nNeni 1\nBuxheti i Komunës.\n' if second_language else '')
    rows, _ = build(text, 'l:me-budva')
    data = text.encode()
    heads = [data[n['segments'][0][1]:n['segments'][-1][2]].decode().strip() for n in rows if n['kind'] == 'heading'
             and any(d['node_key'] == n['parent_key'] and d['kind'] == 'division' for d in rows)]
    if second_language:     # a budget printed again in Albanian is read by its own rule (F7): no parts here
        assert 'I - OPŠTI DIO' not in heads
    else:
        assert heads == ['I - OPŠTI DIO', 'II - POSEBNI DIO']
