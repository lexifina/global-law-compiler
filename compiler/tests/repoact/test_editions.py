"""Printed headings, marginal matter and interrupted bodies in held editions."""
import pytest

from .test_shared_boundaries import _nodes


def parse(source, unit, lang='en'):
    rows, _ = _nodes(source, unit, lang=lang)
    by_kind = {}
    for n, _ in rows:
        pieces = [source.encode()[a:b].decode() for _, a, b, _ in n['segments']]
        by_kind.setdefault(n['kind'], []).append('\n'.join(pieces))
    return by_kind


def test_chapter_and_agency():
    h = '# Chapter 100-X-2: Scope\n\n**Agency:** Agency\n\n'
    r = '## 100-X-2-.01 Rule\n\n(1) Text.\n\n**Author:** Agency\n**History:** Filed.\n'
    d = parse(h + r + r.replace('.01', '.02'), 's:us-al')
    assert len(d['provision']) == len(d['note']) - 1 == 2
    assert d['provision'][0].startswith('## 100-X-2-.01') and d['provision'][1].endswith('Text.')
    assert len(parse(h + r, 's:us-al')['note']) == 2


@pytest.mark.parametrize('unit,cite', [('s:us-ca', 'Cal. Code Regs. Tit. 2 , § 76.1'),
                                      ('s:us-ok', 'Okla. Admin. Code § 1:1992-4')])
def test_filing(unit, cite):
    h = '# ' + cite + ' - Scope\n\nBody.\n\n### Notes\n\n'
    d = parse(h + cite + '\n\nFiled.\n', unit)
    assert d['provision'] == ['Body.'] and d['note'][0].endswith('Filed.')
    assert 'note' not in parse(h + 'Write here.', unit)


def test_enactment():
    h = '# Ordinance\n\n..title\nZones\n..body\nBE IT ORDAINED BY THE COUNCIL OF KANSAS CITY:\n'
    t = 'Section A. That text:\nSection 12-3A-456. That item.\nSection B. That finding.\n'
    d = parse(h + t + '..end\nApproved as to form:\n', 'l:us-mo-local')
    assert d['provision'] == t.splitlines()


def test_code_series():
    h = '# ARTICLE I. GENERAL PROVISIONS (4-1-010 et seq.)\n\n'
    t = '4-1-010 Scope.\n\nText.\n(Added Coun. J. 1-1-00)\n'
    d = parse(h + t + t.replace('010', '020'), 'l:us-il-local')
    assert len(d['provision']) == 2 and d['provision'][1].startswith('4-1-020')


def test_supplement():
    h = '# 20.200.1000 Title.\n\nText.\n\n(Ord. 123.)\n\n'
    d = parse(h + '2025-Supplement 1 T20:123\n$\\S 20.200.1005$\n', 'l:us-ca-local')
    assert d['furniture'] == ['2025-Supplement 1 T20:123']
    assert d['heading'][-1].endswith('1005$')


@pytest.mark.parametrize('unit,mark', [
    ('l:us-il-local', 'Ver,2018-I Page 4 of 15'),
    ('l:us-il-local', 'VCI-.20I8-I Page 2 of 15'),
    ('l:us-pr-local', 'ORDENANZA NUM. 1\nSERIE 2010-2011\nPAG. 2'),
    ('l:us-pr-local', '-2-'),
    ('l:us-wi-local', '-885-'),
    ('l:cz', 'Strana 3 Věstník právních předpisů Ústeckého kraje Částka 1/2010'),
    ('l:cz', 'âástka 1/2010 Vûstník právních pﬁedpisÛ Ústeckého kraje Strana 4'),
    ('l:de', 'Hallesches Stadtrecht, veröffentlicht im Amtsblatt Nr. 1 Seite 1\n\nOrdnung SR 3.04-2'),
    ('n:im', 'Article 5 Services Order 2014\n\nPage 2 SD 2014/0359 c'),
])
def test_interrupted(unit, mark):
    d = parse('Rights and\n\n' + mark + '\n\nduties.', unit)
    assert d['furniture'] == [mark]
    assert d['provision'] == ['Rights and\nduties.']


def test_page_sequence():
    t = ''.join(f'This text continues.\n\n{i}\n\n' for i in range(1, 11))
    assert '9' in parse(t, 'l:cz')['furniture']
    assert 'furniture' not in parse('This text continues.\n\n9\n', 'l:cz')


def test_disclosure_mast():
    t = 'CITY OF CHICAGO\nECONOMIC DISCLOSURE STATEMENT AND AFFIDAVIT'
    d = parse(t + '\nAPPENDIX B\nCertification.', 'l:us-il-local')
    assert t in d['heading'] and d['annex'] == ['APPENDIX B\nCertification.']


def test_permit():
    t = ('Document Tracking Sheet\nTitle\nORDINANCE\nLicense\n'
         'Se It Ordained by the City Council ofthe City of Chicago:\n'
         'Permission and authority are hereby given.\nAlderman\n1st Ward\nPage 1\nLetter.')
    d = parse(t, 'l:us-il-local')
    assert d['provision'] == ['Permission and authority are hereby given.']
    assert 'Page 1' in d['furniture'] and 'Letter.' in d['annex']


def test_officer():
    d = parse('Section 1. Action.\nSection 2. Effective upon publication.\n'
              'Officer Name\nAlderman, 3rd Ward', 'l:us-il-local')
    assert d['provision'][-1].endswith('publication.')


@pytest.mark.parametrize('s', ['FORTY-SIXTH CONGRESS. Sess. II. CH. 264-268. 1880. 590',
                               'FORTY-SECOND CONGRESS. Sess. II. Ch. 206, 207, 213. 1872.160'])
def test_congress(s):
    d = parse(f'That the amount forwarded {s}by mail shall be credited.', '2:us-sal')
    assert d['provision'] == ['That the amount forwarded\nby mail shall be credited.']
    assert d['furniture'] == [s]


def test_marginal_repeat():
    note = 'Agents to wind up affairs.'
    t = 'That National' + note + 'Vol. 2, p. 1. Agricultural Credit Corporations may act.'
    d = parse(t + '\n\n' + note + '\n\nVol. 2, p. 1.', '2:us-sal')
    assert 'National\nAgricultural' in d['provision'][0]
    assert note in ''.join(d['note'])
    assert 'note' not in parse(t, '2:us-sal')


@pytest.mark.parametrize('title', ['Az Országgyűlés 1/2000. (I. 1.) OGY határozata',
                                   'Az Országgyűlés\n1/2000. (I. 1.) OGY\nhatározata'])
def test_printed_hu_subject(title):
    header = '# ' + title.replace('\n', ' ') + '\n\nMagyar Közlöny 2000. évi 1. szám\n\n---\n\n'
    d = parse(header + title + '\naz ülésről*\nAz Országgyűlés határoz.\n', '2:hu-kozlony', 'hu')
    assert d['heading'][-1].endswith('ülésről*')
    assert d['provision'][0].startswith('Az Országgyűlés határoz.')


def test_hu_issue_imprint():
    h = 'A Magyar Közlönyt az Igazságügyi Minisztérium szerkeszti.\nFelelős kiadó: kiadó.'
    d = parse('1. §\nSzöveg.\n\n' + h + '\n2. §\nMás.\n', '2:hu-kozlony', 'hu')
    assert h in d['furniture']


def test_provincial_notice_without_body():
    t = ('REGIONE TRENTINO-ALTO ADIGE (PROVINCIA DI BOLZANO)\nLEGGE PROVINCIALE 1 gennaio 2012, n. 1\n'
         'Norme.\n(GU n.4 del 28-1-2012)\n(Pubblicata nel Supplemento)\n(Omissis).')
    d = parse(t, 's:it-bz', 'it')
    assert not d.get('provision') and d['heading'][-1].endswith('Norme.')
    assert d['note'][-1].endswith('(Omissis).')


def test_ratification_landmarks():
    t = ('РОССИЙСКАЯ ФЕДЕРАЦИЯ\n\nФЕДЕРАЛЬНЫЙ ЗАКОН\n\nО ратификации Конвенции\n\n'
         'Принят Государственной Думой 1 мая 2001 года\n\nОдобрен Советом Федерации 3 мая 2001 года\n\n'
         'Ратифицировать Конвенцию.')
    d = parse(t, 'n:ru', 'ru')
    assert d['provision'] == ['Ратифицировать Конвенцию.']
    assert d['heading'][-1].endswith('Конвенции')


def test_padome_list():
    t = ('LATVIJAS REPUBLIKAS MINISTRU PADOMES LĒMUMS Nr. 1\nPar noteikumiem\n'
         'Latvijas Republikas Ministru Padome nolemj:\n1. Apstiprināt.\n2. Izdarīt.\n2.1. Noteikt.')
    d = parse(t, '2:lv-vestnesis', 'lv')
    assert d['provision'] == ['1. Apstiprināt.', '2. Izdarīt.\n2.1. Noteikt.']
    assert d['heading'][-1].endswith('noteikumiem')


def test_topic_slashes_and_citation():
    t = 'عقوبات /الفصل الثاني: الجرائم/مادة 10/\n\nـ على المحكمة.\n\n(أساس 12 قرار 1 تاريخ 1/1/1999 صفحة 370)'
    d = parse(t, 'n:sy', 'ar')
    assert d['provision'] == ['ـ على المحكمة.']
    assert d['heading'][-1].endswith('10/') and d['note'][-1].endswith('370)')


def test_rubrics_and_page():
    t = ('القضية : 12 أساس لعام 2000\nقرار : 1 لعام 2000\nالمبدأ : أصول\nالنص\n'
         'النظر بالطعن :\nحيث\nلذلك تقرر بالاتفاق :\n– القرار .\n♦\n794')
    d = parse(t, 'n:sy', 'ar')
    assert d['provision'] == ['النص', 'حيث', '– القرار .']
    assert len(d['heading']) == 3 and d['furniture'][-1].endswith('794')


def test_unordered_consolidation_and_inline_pages():
    h = '<!-- Consolidated text as compiled by Raptarchis. -->\n\nΝΟΜΟΣ\n\n'
    p = 'Σελ. 490,452(β) Τεύχος 1163-Σελ. 66 - 107 Σχέδιο Πόλεως 23.Ε.α.67'
    t = 'Άρθρ.1.-Πόροι ' + p + ' του.\n\nΆρθρ.8.-Κανόνας.\n\nΆρθρ.2.-Κείμενο.'
    d = parse(h + t, 'n:gr', 'el')
    assert len(d['provision']) == 3 and d['furniture'] == [p]
    assert d['provision'][0].endswith('του.') and d['provision'][1].startswith('Άρθρ.8.')


@pytest.mark.parametrize('unit,lang,s', [
    ('n:sy', 'ar', 'نص\nالقضية : 1\n10/10/2000'),
    ('n:gr', 'el', 'Νόμος.\nΆρθρ.2.-Κείμενο. Σελ. 490,452.'),
    ('2:hu-kozlony', 'hu', 'Az első.\nFelelős kiadó: kiadó.\nA második.'),
    ('s:us-ca', 'en', '# Code\n\nLaw.\n\n### Notes\n\nIllustration.'),
])
def test_reference_not_edition_boundary(unit, lang, s):
    assert len(parse(s, unit, lang)['provision']) == 1


def test_ocr_tracking_sheet_and_ward_folio():
    t = ('# O2018-1\n\nCity of Chicago\nOffice of the City Clerk\nDocument Tracking Slieet\n'
         'Type: Ordinance\nORDINANCE\nPermission granted.\nAlderman\nDistrict 27*^ Ward\nPage 1')
    assert parse(t, 'l:us-il-local')['furniture'][-1] == 'Page 1'


def test_interrupted_schedule_with_alternating_print():
    a = 'SCHEDULE Services Order 2014\n\nPage 4 SD 2014/0001 c'
    b = 'Services Order 2014 Explanatory Note\n\nc SD 2014/0001 Page 5'
    t = 'Statutory Document No. 2014/0001\n1 Title\nFirst.\n2 Scope\nSecond.\nSCHEDULE\nRIGHTS\nDuties and\n' + a + '\nrights.\n' + b
    d = parse(t, 'n:im')
    assert d['annex'] == ['SCHEDULE\nRIGHTS\nDuties and\nrights.']
    assert d['furniture'] == [a, b]


def test_article_label_on_final_line():
    d = parse('Νόμος\nΆρθρο 1\nΚείμενο.\nΆρθρο 2\n', 'n:gr', 'el')
    assert d['provision'] == ['Άρθρο 1\nΚείμενο.', 'Άρθρο 2']


@pytest.mark.parametrize('page,right', [('63 Stat. 638', ' employees'), ('63 STAT. 639', 'officers'),
                                        ('63 STAT. 640', '20 USC 301')])
def test_session_folio_and_citation(page, right):
    body = ('Under the Act (63 Stat. 115), and 62 Stat. 840, by any ' + page + right + ' serving in the district.')
    rows, _ = _nodes(body, '2:us-sal', path='statutes-at-large/vol-063/pl-4.md')
    assert [t for n, t in rows if n['kind'] == 'furniture'] == [page]
    p = [n for n, t in rows if n['kind'] == 'provision']
    assert len(p) == 1 and len(p[0]['segments']) == 2
    assert 'furniture' not in parse(body, '2:us-sal')


def test_displays_before_legislative_history():
    title = '## An Act\nTo designate a facility.\nDec. 21, 2018\n[H.R. 1]\n'
    body = '## Designation.—\nThe name shall stand.\n## References.—\nAny reference is changed.\n'
    end = 'Approved December 21, 2018.\n## LEGISLATIVE HISTORY—H.R. 1:\nConsidered and passed.'
    d = parse(title + body + end, '2:us-sal')
    assert len(d['heading']) == 3 and len(d['provision']) == 2
    assert d['note'][-1].startswith('## LEGISLATIVE HISTORY')
    assert d['furniture'] == ['Approved December 21, 2018.']


def test_joint_resolution():
    title = '## JOINT RESOLUTION\nTo extend a program.\nJune 11, 1868.\n'
    pre = ('Be it resolved by the Senate and House of Representatives of the United States '
           'of America in Congress assembled,')
    body = 'That the grant shall be renewed.'
    d = parse(title + pre + '\n' + body + '\nApproved, June 11, 1868.', '2:us-sal')
    assert d['preamble'] == [pre] and d['provision'] == [body]


def test_veto_overridden():
    title = '## An Act\nTo provide funding.\nSept. 10, 1975\n[H.R. 111]\n'
    body = '## OFFICE OF EDUCATION\n## Personnel\nFor necessary expenses, $20,000,000.\n'
    note = ('## IN THE HOUSE OF REPRESENTATIVES,\nResolved,\nThat the said bill pass, two-thirds of the House.\n'
            '## IN THE SENATE OF THE UNITED STATES,\nResolved,\nThat the said bill pass, two-thirds of the Senate.')
    d = parse(title + body + note, '2:us-sal')
    assert d['provision'] == ['For necessary expenses, $20,000,000.']
    assert d['note'][-1] == note


def test_joint_resolution_with_law_number():
    title = '## Joint Resolution\nTo extend a program.\nMarch 1, 1930.\n[S. J. Res. 2.]\n[Pub. Res., No. 3.]\n'
    pre = 'Resolved by the Senate and House of Representatives in Congress assembled,'
    body = 'That all funds shall carry forward.'
    d = parse(title + pre + '\n' + body + '\nApproved, March 1, 1930.', '2:us-sal')
    assert d['preamble'] == [pre] and d['provision'] == [body]


def test_session_presentation_without_approval():
    title = '## An Act\nTo increase the allowance.\nMay 8, 1886\nAllowance.\n'
    body = 'That the allowance is increased.'
    end = ('Received by the President, April 27, 1886.\n'
           '[Note by the Department of State.—The foregoing act became a law without his approval.]')
    d = parse(title + body + '\n' + end, '2:us-sal')
    assert d['provision'] == [body] and d['note'][-1].startswith('[Note by')


def test_upper_case_volume_after_preposition():
    body = 'For the hire of 125 STAT. 1017 passenger cars, the funds shall remain available.'
    rows, _ = _nodes(body, '2:us-sal', path='vol-125/pl-12.md')
    assert [t for n, t in rows if n['kind'] == 'furniture'] == ['125 STAT. 1017']


def test_traffic_sheet():
    title = '# O1\n\n**Permit**\n\nCity of Chicago\nDocument Tracking Sheet\nCommittee on Traffic\n\n'
    h = 'MEMORAISIDUM FOR TRAFFIC REGULATIONS\nOVERRIDE\n'
    b = 'PROHIBITION AGAINST PARKING (Except for the Disabled)\nDays: All\nLIMITATION OF PARKING PRIVILEGES:\nHours:\n'
    d = parse(title + h + b + 'Ward Office\nAlderman, 21st Ward\n\nAugust 1, 2025\nDear Applicant:\n', 'l:us-il-local')
    assert len(d['provision']) == 2 and d['provision'][-1].endswith('Hours:')
    assert d['annex'][-1].startswith('August') and 'Alderman' in d['furniture'][-1]
    d = parse(title + 'CITY OF CHICAGO\n' + h + b + 'ALDERMAN, Ward 2\nAddress', 'l:us-il-local')
    assert 'Tracking' in d['note'][-1] and d['furniture'][-1].endswith('Address')


def test_detached_filing():
    h = '### Notes\n\nCal. Code Regs. Tit. 1 , § 135\n\n1. Amendment filed.\n'
    d = parse(h, 's:us-ca')
    assert not d.get('provision') and d['note'][-1].startswith('### Notes')


def test_pr_approval_and_forms():
    h = '# Texto\n\nArticulo 1. Uno\nTexto.\nArticulo 2. Dos\nTexto.\nArtfculo 3. Vigencia\nTexto.\n'
    d = parse(h + 'Aprobado en San Juan, Puerto Rico a 25 de abril de 2025.\nJunta\nANEJO 1.\nImpreso\nANEJ02.\nImpreso\n', 's:us-pr', 'es')
    assert len(d['provision']) == 3 and d['provision'][-1].endswith('Texto.')
    assert len(d['annex']) == 2 and d['furniture'][-1].startswith('Aprobado')


def test_suffix_paragraph():
    d = parse('### 2 §\n\nTeksti.\n\n### 2 a § Suunnitelma\n\nTeksti.\n\n### 3 §\n\nTeksti.\n','n:fi','fi')
    assert len(d['provision']) == 3 and d['provision'][1].startswith('### 2 a §')


@pytest.mark.parametrize('unit,lang,art,part', [
    ('n:cz','cs','### Článek ', '## Kapitola II\n\nText'),
    ('n:iq','ar','##### المادة ', '### الادارة و الملاك')])
def test_inter_article_rubric(unit, lang, art, part):
    d = parse(art + '1\n\nText.\n\n' + part + '\n\n' + art + '2\n\nText.\n', unit, lang)
    assert d['provision'][0].endswith('Text.') and part in d['heading']


def test_composite_pr_form():
    h = '# Texto\n\nArticulo 1. Uno\nTexto.\nArticulo 2. Dos\nTexto.\nAprobado en San Juan, Puerto Rico a 25 de abril de 2025.\nJunta\n'
    a = 'ANEJO 1.\nGobierno\nParte I. Texto.\nPagina 1 de 2\nANEJO 1.\nGobierno\nTexto.\nPagina 2 de 2\n'
    d = parse(h + a + 'ANEJO 2a.\nTexto.\nPagina 1 de 1\n', 's:us-pr', 'es')
    assert len(d['annex']) == 2 and all('Pagina' not in s for s in d['annex'])
    assert d['annex'][0].count('ANEJO') == 1 and 'Parte I' in d['annex'][0]


def test_escaped_points_and_explanatory_rubrics():
    p = '55\\.\n\nVYHLÁŠKA\n\n## ČÁST PRVNÍ.\n\n**Rozsah.**\n\n'
    p += '1\\. Text.\n\n## ČÁST DRUHÁ.\n\n## ODDÍL PRVNÍ.\n\nK § 3 nařízení.\n\n'
    p += '2\\. Text.\n\n3\\. Text.\n\n**Účinnost.**\n\n5\\. Text.\n\nMinistr\n\nPodpis v. r.\n\n<sup>*</sup>) Text.\n'
    d = parse(p, 'n:cz', 'cs')
    assert len(d['provision']) == 4 and d['provision'][-1] == '5\\. Text.'
    assert d['note'][-1].startswith('<sup>') and d['furniture'][-1].startswith('Ministr')
