"""Lithuanian approved documents, appendices and signer blocks after V9 (F14, 18 Dec 2026): approval stamps printed
another way, a stamp without its word, documents attached without a stamp, sections numbered again inside a chapter,
chapter I's heading not printed, chapter numbers misprinted, appendices without a number, agreement notes under the
signer. Shortened from held sources (l:lt-birstono 2024/fe5baf40, l:lt-kretingos-rajono 2016/ab164490, TAR 2004/7176e14b,
l:lt-vilniaus-miesto 2015/2d9c7e90 and 2020/381d4670, l:lt-sirvintu-rajono 2016/1028b461 and 2016/af80c4a0,
l:lt-utenos-rajono 2011/sav-519066, TAR 2016/30035, TAR 2015/19787); signers' names replaced."""
import re
import pytest
from .test_adapter import bundle, rec, all_pass


def build(text, unit='l:lt-birstono'):
    b, [(_, st)] = bundle([(rec('a', unit=unit), text.encode())])
    all_pass(b)
    return list(b.rows('node')), st


def text_of(rows, text, n):
    data = text.encode()
    return '\n'.join(data[s[1]:s[2]].decode() for s in n['segments'])


HEADING = re.compile(r'(?m)^\s*(?:[IVXLC]+\s+SKYRIUS|[IVXLC]+\.\s+[A-ZĄČĘĖĮŠŲŪŽ][A-ZĄČĘĖĮŠŲŪŽ ,]{3,})\s*$')


def headings_in_provisions(rows, text):
    return [n['ext']['path'] for n in rows if n['kind'] == 'provision' and HEADING.search(text_of(rows, text, n))]


def paths(rows, kind='provision'):
    return [n['ext']['path'] for n in rows if n['kind'] == kind]


def decision(num, after):
    return ('---\ntitle: "Dėl nuostatų patvirtinimo"\nnumber: "' + num + '"\nlanguage: "lt"\n---\n'
            'BIRŠTONO SAVIVALDYBĖS TARYBA\nSPRENDIMAS\nDĖL NUOSTATŲ PATVIRTINIMO\n2024 m. liepos 11 d. Nr. ' + num + '\n'
            'Birštonas\n\nVadovaudamasi Lietuvos Respublikos vietos savivaldos įstatymo 15 straipsniu, Birštono '
            'savivaldybės taryba nusprendžia:\n'
            '1. Patvirtinti Birštono savivaldybės asmens su negalia gerovės tarybos nuostatus (pridedama).\n'
            '2. Pavesti Savivaldybės administracijai paskelbti šį sprendimą.\n\n\n'
            'Savivaldybės merė                                    Vardas Pavardė\n\n\n' + after)


DOC = '''
BIRŠTONO SAVIVALDYBĖS ASMENS SU NEGALIA GEROVĖS TARYBOS NUOSTATAI

I SKYRIUS
BENDROSIOS NUOSTATOS

1. Nuostatai reglamentuoja tarybos sudarymą ir veiklą.

2. Taryba savo veikloje vadovaujasi Lietuvos Respublikos Konstitucija.

II SKYRIUS
TARYBOS FUNKCIJOS

3. Taryba atlieka šias funkcijas.

4. Taryba teikia pasiūlymus Savivaldybės tarybai.
'''

STAMPS = [
    ('(1.3.E.)-TSE-117', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d.\nsprendimu Nr. (1.3.E.)-TSE-117\n'),
    ('V17-12', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d. sprendimu Nr. V17 – 12\n'),
    ('1-1105', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d. sprendimu Nr. 1105\n'),
    ('T-181 (E)', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d. sprendimu Nr. T-181\n'),
    ('T2-58', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d. sprendimu T2-58\n'),
    ('K-119', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d. Nr. K-119\n'),
    ('1-140', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d. sprendimas Nr. 1-140\n'),
    ('T-98', 'PAVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d.\nsprendimu Nr. T- 98\n'),
    ('T-98', 'PatvirtintA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d.\nsprendimu Nr. T-98\n'),
    ('1-1007', 'Forma patvirtinta\nBirštono savivaldybės\ntarybos 2024 m. liepos 11 d.\nsprendimu Nr. 1-1007\n'),
    # another act's number, the document printed again as amended: right after the signer
    ('T-179', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2007 m. gruodžio 20 d. sprendimu Nr. T-913\n'),
    # the number left blank in a dated stamp
    ('T-21', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2008 m. sausio 24 d.\nsprendimu Nr.\n'),
    # no stamp word: the approving body, the date and the act right after the signer
    ('T2-322', 'Birštono savivaldybės tarybos\n2009 m. birželio 30 d. sprendimu Nr. T2-194\n'
               '(Birštono savivaldybės tarybos\n2016 m. gruodžio 22 d. sprendimu Nr. T2-322 redakcija)\n'),
]


@pytest.mark.parametrize('num,stamp', STAMPS)
def test_approved_document_after_stamps_printed_another_way(num, stamp):
    text = decision(num, stamp + DOC)
    rows, _ = build(text)
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert text.encode()[ann['segments'][0][1]:].decode().startswith(stamp.split('\n')[0])
    assert paths(rows) == [['pt:1'], ['pt:2'], ['ann:1', 'pt:1'], ['ann:1', 'pt:2'], ['ann:1', 'pt:3'], ['ann:1', 'pt:4']]
    assert headings_in_provisions(rows, text) == []


def test_appendix_head_is_no_stamp():
    # the act named in the genitive over an appendix number ('... sprendimo Nr. 1-5' / '1 priedas') heads an appendix
    rows, _ = build(decision('1-6', 'Birštono savivaldybės tarybos\n2024 m. liepos 11 d. sprendimo Nr. 1-6\n1 priedas\n'
                                    + DOC))
    assert [n['ext']['path'] for n in rows if n['kind'] == 'annex'] == [['ann:p1']]


def test_stamp_of_another_act_named_as_repealed_stays_text():
    text = decision('1-6', 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2016 m. rugsėjo 30 d. sprendimu Nr. TS-144\n' + DOC)
    text = text.replace('2. Pavesti Savivaldybės administracijai paskelbti šį sprendimą.',
                        '2. Pripažinti netekusiu galios Birštono savivaldybės tarybos 2016 m. rugsėjo 30 d. '
                        'sprendimą Nr. TS-144.')
    rows, _ = build(text)
    assert not [n for n in rows if n['kind'] == 'annex']


STAMP = 'PATVIRTINTA\nBirštono savivaldybės tarybos\n2024 m. liepos 11 d.\nsprendimu Nr. 1-6\n'

SECTIONS = '''
TURTO APSKAITOS IR REALIZAVIMO TAISYKLĖS

I. BENDROSIOS NUOSTATOS

1. Taisyklės nustato turto apskaitos tvarką.

2. Taisyklės taikomos visoms institucijoms.

II. TURTO APSKAITYMAS

I. BENDROSIOS NUOSTATOS

3. Turtas apskaitomas pagal jo rūšį.

4. Apskaitos dokumentai saugomi.

II. KONFISKUOTO TURTO APSKAITYMAS

5. Konfiskuotas turtas apskaitomas atskirai.

IV. DAIKTINIŲ ĮRODYMŲ APSKAITYMAS

8. Daiktiniai įrodymai apskaitomi atskirai.

III. TURTO REALIZAVIMAS

9. Turtas realizuojamas aukcione.

10. Lėšos pervedamos į biudžetą.
'''


def test_sections_numbered_again_inside_a_chapter():
    # chapter II holds sections I, II and IV (III repealed, points 6-7 left out); chapter III follows
    text = decision('1-6', STAMP + SECTIONS)
    rows, _ = build(text)
    assert headings_in_provisions(rows, text) == []
    assert paths(rows)[2:] == [['ann:1', 'pt:%d' % n] for n in (1, 2, 3, 4, 5, 8, 9, 10)]
    divs = [n for n in rows if n['kind'] == 'division']
    par = {n['node_key']: n['parent_key'] for n in rows}
    first = lambda n: text_of(rows, text, n).strip().split('\n')[0]
    heads = {first(n): n for n in divs}
    assert par[heads['II. KONFISKUOTO TURTO APSKAITYMAS']['node_key']] == heads['II. TURTO APSKAITYMAS']['node_key']
    assert par[heads['III. TURTO REALIZAVIMAS']['node_key']] == par[heads['II. TURTO APSKAITYMAS']['node_key']]


@pytest.mark.parametrize('first', ['i. Bendrosios nuostatos\n', ''])
def test_chapter_one_heading_not_printed(first):
    doc = ('\nNUOMOS TVARKOS APRAŠAS\n\n' + first + '\n1. Aprašas nustato nuomos tvarką.\n\n2. Aprašas taikomas '
           'visam turtui.\n\nII. NUOMA NE KONKURSO BŪDU\n\n3. Turtas išnuomojamas ne konkurso būdu.\n\n4. Sutartis '
           'sudaroma raštu.\n\nIII. BAIGIAMOSIOS NUOSTATOS\n\n5. Aprašas keičiamas tarybos sprendimu.\n')
    text = decision('1-6', STAMP + doc)
    rows, _ = build(text)
    assert headings_in_provisions(rows, text) == []
    assert paths(rows)[2:] == [['ann:1', 'pt:%d' % n] for n in range(1, 6)]
    assert len([n for n in rows if n['kind'] == 'division']) == 2


def test_chapter_number_misprinted():
    # 'VI.' printed for chapter IV, then 'V.', 'VI.' (l:lt-utenos-rajono 2011/sav-519066)
    doc = '\nNUOSTATAI\n\n' + '\n'.join(
        '%s. %s\n\n%d. Tekstas apie %s.\n\n%d. Daugiau teksto.\n' % (r, t, 2 * i + 1, t.lower(), 2 * i + 2)
        for i, (r, t) in enumerate([('I', 'BENDROSIOS NUOSTATOS'), ('II', 'VEIKLOS SRITYS'), ('III', 'TEISĖS'),
                                    ('VI', 'VEIKLOS ORGANIZAVIMAS'), ('V', 'SAVIVALDA'), ('VI', 'DARBUOTOJAI')]))
    text = decision('1-6', STAMP + doc)
    rows, _ = build(text)
    assert headings_in_provisions(rows, text) == []
    assert len([n for n in rows if n['kind'] == 'division']) == 6


FORM = '''
Paraiška teikiama raštu.
PARAIŠKA DĖL RENGINIO STATUSO SUTEIKIMO
I. INFORMACIJA APIE RENGINIO ORGANIZATORIŲ
Pavadinimas ____________
II. INFORMACIJA APIE RENGINĮ
Data ____________
'''


@pytest.mark.parametrize('head,label', [
    ('______________\n\nRenginio statuso suteikimo\ntvarkos aprašo\npriedas\n\n(Paraiškos forma)\n', 'priedas'),
    ('\n\nRenginio statuso suteikimo\ntvarkos aprašo\npriedas\n\n(Paraiškos forma)\n', 'priedas'),
    ('\n\nPriedas Nr. 1\n\n(Paraiškos forma)\n', 'Priedas Nr. 1'),
])
def test_appendix_without_a_number_after_the_last_point(head, label):
    text = decision('1-6', STAMP + DOC + head + FORM)
    rows, _ = build(text)
    assert headings_in_provisions(rows, text) == []
    app, = [n for n in rows if n['kind'] == 'annex' and n['ext'].get('path') == ['ann:1', 'ann:p1']]
    assert app['label_raw'] == label
    assert 'PARAIŠKA' in text_of(rows, text, app) or any(
        'PARAIŠKA' in text_of(rows, text, n) for n in rows if n.get('parent_key') == app['node_key'])


def test_decision_appendix_without_a_number():
    # the decision's one appendix: 'Širvintų rajono savivaldybės tarybos' / date / 'sprendimo Nr. 1-285' / 'priedas'
    app = ('Birštono savivaldybės tarybos\n2024 m. liepos 11 d.\nsprendimo Nr. 1-6\npriedas\n\n\n'
           'PLĖTROS PROGRAMA\n\nI. BENDROSIOS NUOSTATOS\n\n1. Programa nustato tikslus.\n\n2. Programa vykdoma '
           'ketverius metus.\n\nII. PROGRAMOS TIKSLAI\n\n3. Tikslas yra didinti būstų skaičių.\n\n4. Tikslai '
           'įgyvendinami etapais.\n')
    text = decision('1-6', app).replace('1. Patvirtinti', 'Patvirtinti').replace('2. Pavesti', 'Pavesti')
    rows, _ = build(text)
    ann, = [n for n in rows if n['kind'] == 'annex']
    assert ann['label_raw'] == 'priedas' and ann['ext']['path'] == ['ann:p1']
    assert headings_in_provisions(rows, text) == []
    assert [p for p in paths(rows) if p[0] == 'ann:p1'] == [['ann:p1', 'pt:%d' % n] for n in range(1, 5)]


CONTRACT = '''NVO KONFEDERACIJOS IR
BIRŠTONO SAVIVALDYBĖS BENDRADARBIAVIMO SUTARTIS

2016 m.                 d.  Nr.
Birštonas

1. Konfederacija ir Savivaldybė sudaro šią sutartį.

I. SUTARTIES OBJEKTAS

2. Bendradarbiavimas švietimo projektuose.

3. Šalys keičiasi informacija.

II. ŠALIŲ ĮSIPAREIGOJIMAI

4. Šalys įsipareigoja bendradarbiauti.

5. Sutartis galioja penkerius metus.
'''


@pytest.mark.parametrize('attached', [True, False])
def test_document_attached_without_a_stamp(attached):
    text = decision('1-6', CONTRACT)
    if not attached:
        text = text.replace(' (pridedama)', '')
    rows, _ = build(text)
    anns = [n for n in rows if n['kind'] == 'annex']
    if attached:
        assert [n['ext']['path'] for n in anns] == [['ann:1']]
        assert [p for p in paths(rows) if len(p) == 1] == [['pt:1'], ['pt:2']]
        assert headings_in_provisions(rows, text) == []
    else:                                        # the act does not say it attaches it: as before
        assert anns == []


@pytest.mark.parametrize('tail', [
    'SUDERINTA\nLietuvos statistikos departamento\n2015 m. lapkričio 24 d. raštu Nr. SD-857\n',
    '',
])
def test_signer_and_agreement_note_are_closing(tail):
    text = decision('1-6', tail)
    text = text.replace('Savivaldybės merė                                    Vardas Pavardė',
                        'MINISTRAS PIRMININKAS                                    VARDAS PAVARDĖ')
    rows, _ = build(text)
    last = [n for n in rows if n['kind'] == 'provision'][-1]
    assert 'PIRMININKAS' not in text_of(rows, text, last) and 'SUDERINTA' not in text_of(rows, text, last)
    clo = [n for n in rows if n['kind'] == 'furniture']
    assert clo and 'PIRMININKAS' in text_of(rows, text, clo[-1])


def test_part_end_mark_ends_the_document():
    # the official export's part end mark after the last point: a form follows; its numbered clauses go on with the
    # document's numbers (TAR 2021/04609) and are no points of it
    form = ('part_8dfd23d5013e4cc1ac773c80ad0a5975_end\n\n'
            'Valstybinės žemės perdavimo laikinai neatlygintinai naudotis Klaipėdos valstybiniame jūrų uoste tvarkos '
            'aprašo priedas\n\n(Pavyzdinė sutartis)\n\nSUTARTIS\n\n5. Panaudos davėjas perduoda žemę.\n\n'
            '6. Panaudos gavėjas ją naudoja.\n')
    text = decision('1-6', STAMP + DOC + '\n' + form)
    rows, _ = build(text)
    assert paths(rows)[2:] == [['ann:1', 'pt:%d' % n] for n in range(1, 5)]
    app, = [n for n in rows if n['kind'] == 'annex' and n['ext'].get('path') == ['ann:1', 'ann:p1']]
    assert app['label_raw'] == 'priedas'


@pytest.mark.parametrize('lines', [5, 7])
def test_appendix_head_with_a_long_name(lines):
    # the document's name wrapped over five or more lines above 'priedas' opens the appendix (TAR 2023/02461)
    name = '\n'.join(['Informacijos apie teritorijas, kuriose,', 'atsižvelgiant į nacionalinio saugumo',
                      'reikalavimus, taikomi vėjo', 'elektrinių statybos apribojimai, teikimo,',
                      'vėjo elektrinių statybos vietų šiose', 'teritorijose derinimo ir kompensacijų',
                      'mokėjimo tvarkos aprašo'][-lines:])
    text = decision('1-6', STAMP + DOC + '\n\n' + name + '\npriedas\n\n(Sutarties formos pavyzdys)\n' + FORM)
    rows, _ = build(text)
    app, = [n for n in rows if n['kind'] == 'annex' and n['ext'].get('path') == ['ann:1', 'ann:p1']]
    assert text.encode()[app['segments'][0][1]:].decode().startswith(name.split('\n')[0])


def test_endorsement_note_closing_statutes():
    # statutes end with the school council's endorsement ('PRITARTA' / ... / 'protokoliniu nutarimu'): closing, not
    # text of the last point (l:lt-utenos-rajono 2012/sav-519037)
    note = 'PRITARTA\nGimnazijos tarybos\n2012-08-03 posėdžio\nprotokoliniu nutarimu (protokolo Nr. 5)\n'
    text = decision('1-6', STAMP + DOC + '\n______________\n\n' + note)
    rows, _ = build(text)
    last = [n for n in rows if n['kind'] == 'provision'][-1]
    assert last['ext']['path'] == ['ann:1', 'pt:4'] and 'PRITARTA' not in text_of(rows, text, last)
    assert any('PRITARTA' in text_of(rows, text, n) for n in rows if n['kind'] == 'furniture')


def test_office_words_alone_between_two_signers():
    # 'Laikinai einantis' / 'teisingumo ministro pareigas   Name' under the first signer (TAR 2016/27749)
    text = decision('1-6', '').replace(
        'Savivaldybės merė                                    Vardas Pavardė\n',
        'Laikinai einantis Ministro Pirmininko pareigas          Vardas Pavardė\n\n\nLaikinai einantis\n'
        'teisingumo ministro pareigas                     Kitas Asmuo\n')
    rows, _ = build(text)
    last = [n for n in rows if n['kind'] == 'provision'][-1]
    assert 'Laikinai' not in text_of(rows, text, last)


def test_chapter_numbers_in_greek_capitals():
    # 'Ι. BENDROSIOS NUOSTATOS' printed with Greek capital iota (l:lt-sirvintu-rajono 2016/0654a9a0)
    doc = DOC.replace('I SKYRIUS\nBENDROSIOS', 'Ι. BENDROSIOS').replace('II SKYRIUS\nTARYBOS', 'ΙΙ. TARYBOS')
    text = decision('1-6', STAMP + doc)
    rows, _ = build(text)
    assert len([n for n in rows if n['kind'] == 'division']) == 2
    assert [p for p in paths(rows) if p[0] == 'ann:1'] == [['ann:1', 'pt:%d' % n] for n in range(1, 5)]


def test_document_attached_without_a_stamp_before_its_appendices():
    # the attached rules, then their appendix under its own head: both read (l:lt-sirvintu-rajono 2017/54a52780)
    app = ('\n\nBirštono savivaldybės tarybos nuostatų\n1 priedas\n\n(Prašymo forma)\nPRAŠYMAS\n'
           'Vardas, pavardė ____________\n')
    text = decision('1-6', DOC.lstrip('\n') + app)
    rows, _ = build(text)
    assert [n['ext']['path'] for n in rows if n['kind'] == 'annex'] == [['ann:1'], ['ann:p1']]
    assert [p for p in paths(rows) if len(p) == 1] == [['pt:1'], ['pt:2']]
    assert headings_in_provisions(rows, text) == []
