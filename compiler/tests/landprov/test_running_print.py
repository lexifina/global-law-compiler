"""Running folios break words even within single spans of a split section."""
import pytest

from _lp_util import UNIT, kind
from compiler.frontends.landprov import adapter, members, run


def check(unit, body, wanted, act="a", filename="a.md", stated=3):
    raw = body.encode()
    row = dict(act_id=act, title="t", stated=stated, corpus_path=act)
    out = adapter.build_act(dict(UNIT, unit=unit), row, {filename: raw})
    v = run.verify_one(out, "test")
    assert v["replay"] == v["validator"] == "pass", v
    assert not members.replay(out["_member_map"], [(1, act + '/' + filename, raw)], out["node"], out["_blobs"])
    expected = []
    for phrase in wanted:
        a = raw.index(phrase.encode())
        expected.append((a, a + len(phrase.encode())))
    spans = [(a, b) for n in kind(out, 'furniture') for _, a, b, _ in n['segments']]
    assert spans == expected
    for n in kind(out, 'provision'):
        for _, a, b, _ in n['segments']:
            assert not any(x < b and a < y for x, y in spans)
    return out


def municipal(body, wanted):
    return check('l:us-washington-spokane', 'Section 1. Heading\nWords.\nSection 2. Rules\n'
                 + body + '\nSection 3. Effect\nText.', wanted)


@pytest.mark.parametrize('page', [
    '176 \n\n\nMUNICIPAL  CODE  CITY  OF  SPOKANE',
    'MUNICIPAL CODE CITY OF SPOKANE. \n\n507',
    'MUNICIPAL CODE CITY OF SPOKANE  463',
    '292 \n\n~r \n\nMUNICIPAL CODE CITY OF SPOKANE',
    'MUNICIPAL CODE CITY OF SPOKANE \n\n5‘  8',
])
def test_running_municipal_page(page):
    municipal('commis-\n\n' + page + ' \n\nsion.', [page])


def test_cite_municipal_page():
    municipal('See page 176 MUNICIPAL CODE CITY OF SPOKANE for details.', [])


def test_terminal_only():
    check('l:jp-example', '第１条 目的\n本文を次へ進める。\n第２条 定義\n本文\n　次へ　\r\n',
          ['　次へ　'], filename='c057RG00000123.md', stated=2)
    check('l:jp-example', '第１条 目的\n本文\n第２条 定義\n本文を次へ進める。', [],
          filename='c057RG00000123.md', stated=2)


def statutes(body, wanted, volume=104):
    path = 'statutes-at-large/vol-%03d/pl-1-a' % volume
    return check('2:us-sal-split', 'Section 1. Heading\nWords.\nSection 2. Rules\n'
                 + body + '\nSection 3. Effect\nText.', wanted, path, path + '.md')


def test_glued_statutes_and_continuation():
    out = statutes('call-104 STAT. 1089ing this rule. 104 STAT. 1090The next rule.',
                   ['104 STAT. 1089', '104 STAT. 1090'])
    assert {'lead_in', 'between', 'closing'} <= {r for n in kind(out, 'provision') for *_, r in n['segments']}
    statutes('ment, 74 STAT. 919installations.', ['74 STAT. 919'], 74)
    statutes('Act (42 U.S.C. 110 STAT. 29977101, et seq.).', ['110 STAT. 2997'], 110)
    statutes('by 49 U.S.C.113 STAT. 100024104(a).', ['113 STAT. 1000'], 113)


def test_statutes_citations():
    statutes('See 104 STAT. 12 for details. In 104 Stat. 8 or 103 STAT. 24.', [])
    statutes('As amended (104 STAT. 8).', [])


def test_volume_and_contiguous_marginalia():
    statutes('Part 5 92 STAT. 449 U.S.C. 3109.', ['92 STAT. 449'], 92)
    statutes('Terms 89 STAT. 52842 USC 1751 continue.', ['89 STAT. 528'], 89)
    statutes('Sentences 112 STAT. 2681–251continue.', ['112 STAT. 2681–251'], 112)
    statutes('legislation 104 STAT. 421–2next page.', ['104 STAT. 421–2'], 104)
    statutes('The terms of title 591 STAT. 785 of this code.', ['91 STAT. 785'], 91)
    statutes('It applies (101 STAT. 1329 et seq.).', [], 112)
    statutes('On page 7 STAT. 1242.', [], 107)
    statutes('Note.59 STAT. 1219.', [], 90)


def test_paginated_public_and_private_print():
    def case(path, text, pages):
        check('2:us-pl-split', 'Section 1. Rules\nText.\nSection 2. Notice\n' + text
              + '\nSection 3. Effect\nFinal.', pages, path, path + '.md')
    case('public-laws/119/119-1', 'with 140 STAT. 12this condition.', ['140 STAT. 12'])
    case('public-laws/109/109-1', 'because [[Page 119 STAT. 1]] of this.', ['[[Page 119 STAT. 1]]'])
    case('public-laws/119/119-1', 'See 119 STAT. 1.', [])


def test_printed_run_not_single_citation():
    statutes('Terms 118 STAT. 5carry through 118 STAT. 6the end.', ['118 STAT. 5', '118 STAT. 6'], 119)
    statutes('Quoted (118 STAT. 5); see 118 STAT. 6 in the note.', [], 119)
    statutes('Words 118 STAT. 5 of text.', [], 119)
    municipal('shall i\n\ni66 \n\nMUNICIPAL CODE CITY OF SPOKANE \n\nstand.',
              ['i66 \n\nMUNICIPAL CODE CITY OF SPOKANE'])


@pytest.mark.parametrize('v,prefix,page,suffix', [
    (52, 'loss sustained by him', '52 Stat. 1364', 'as a result.'),
    (54, 'such Govern-', '54 Stat. 353', 'ment.'),
    (55, 'shall be unlaw', '55 Stat. 958', 'ful.'),
    (79, 'a term ', '79 Stat. 75', ' of years'),
    (76, 'a term ', '76 stat. 351', ' of years'),
    (104, 'during the sixt', '104 sTaT. 53', 'h year.'),
    (62, 'effective January ', '62 Stat. 665', '1, 1928'),
    (53, 'and June 5, ', '53 Stat. 755', '1936, as amended.'),
    (60, 'on June 14,', '60 Stat. 513', '1944 (Public Law 340).'),
    (60, 'cost of penalty mail ', '60 Stat. 510', '58 Stat. 394.39 U. S. C.'),
    (76, 'Educa-', '76 Stat. 368', '75 stat. 594.tion, and Welfare.'),
    (80, 'active duty ', '80 Stat. 982', '70A Stat. 11, 491.under the Act.'),
    (90, 'item ', '090 STAT. 2880', ' here.'),
])
def test_running_print_variants(v, prefix, page, suffix):
    statutes(prefix + page + suffix, [page], v)


def test_same_volume_statutes_references():
    statutes('Expenses. 62 Stat. 398.54 Stat. 743.of the department.', [], 62)
    statutes('As amended (72 Stat. 997; 76 Stat. 35), the sum of $9.', [], 76)
    statutes('Under Public Law 108–199; 118 Stat. 309, for projects.', [], 118)
    statutes('Limitations therein. 118 Stat. 418.\n\nin subsection.', [], 118)
    statutes('See 74 Stat. 123 and 152 Stat. 5 (52 Stat. 18).', [], 52)
    statutes('See 74 Stat. 123 and the Act (74 STAT. 1 et seq.).', [], 74)
    statutes('Act of 1944, 58 Stat. 123, as amended.', [], 58)
    statutes('Under 79 Stat. 20 or 78 Stat. 28.', [], 79)
    statutes('70 Stat. 34; 70 Stat. 138; 70A Stat. 19.', [], 70)
    statutes('In 54 Stat. 12 of that Act.', [], 54)


def test_printed_series_and_citation_suffixes():
    statutes('Act (78 Stat. 88a) and 78 Stat. 88a.', [], 78)
    statutes('See 78 Stat. 88–90 and 78 Stat. 94–99.', [], 78)
    statutes('Act, 78 Stat. 88–90 (1964).', [], 78)
    statutes('Authorizations 118 Stat. 107–120 apply.', [], 118)
    statutes('This section (Feb. 26, 1926, c. 27, § 401, 44 Stat. 88) applies.', [], 44)
    statutes('This sum of $1,50052 Stat. 129 for meals.', ['52 Stat. 129'], 52)
    statutes('This does not 64 Stat. a5possess the designation.', ['64 Stat. a5'], 64)
    statutes('That, notwithstand-71 Stat. A6ing the provisions.', ['71 Stat. A6'], 71)
    statutes('Through June 30, 1952, 65 Stat. 375 and to be consolidated.', ['65 Stat. 375'], 65)
    statutes('On active duty 73 Stat. 123$8,000.', ['73 Stat. 123'], 73)


def test_statutes_joins_vs_history():
    statutes('May 25, 1926. c. 371), § 4. 44 Stat. 63(1.)', [], 44)
    statutes('Other than an officer or 53 Stat. 1169 employee.', ['53 Stat. 1169'], 53)
    statutes('Though not 56 Stat. 1064a citizen.', ['56 Stat. 1064'], 56)
    statutes('To this end and 74 Stat. 933 “(B) the Secretary.', ['74 Stat. 933'], 74)
    statutes('Public Law 105–18 (111 Stat. 19596) is amended.', [], 111)
    statutes('As amended (72 Stat. 997 or 76 Stat. 35 et seq.).', [], 76)
    statutes('See 64 Stat. A53, as amended.', [], 64)
    statutes('As amended by 78 Stat. 88 and 78 Stat. 98.', [], 78)


@pytest.mark.parametrize('left,page,right', [
    ('the Act (5 ', '72 Stat. 229', 'U. S. C. 2131); lease of sites.'),
    ('under the Code ', '87 Stat. 814', 'D.C. Code 22–101.'),
    ('credit to ', '52 Stat. 1361', 'A. Example.'),
    ('see ', '83 Stat. 29', 'that each teacher receives notice.'),
    ('(Public Law 205, ', '64 Stat. 563', ' Eighty-first Congress).'),
    ('is hereby amended by ', '64 Stat. 321', ' deleting the amount of $50.'),
    ('Act of July ', '56 Stat. 1122', '27, 1940, therefore.'),
    ('for fiscal year ', '86 Stat. 611', '1973 appropriation for services.'),
    ('the Act (81 Stat. 266; 83 Stat. 219; ', '87 Stat. 646', '42 USC 3131, 3141, 3161.'),
])
def test_interrupted_reference(left, page, right):
    statutes(left + page + right, [page], int(page[:2]))


def test_suffix_not_a_folio():
    statutes('Under 78 Stat. 88a as amended, the Act applies.', [], 78)
    statutes('See 78 Stat. 88a et seq. for details.', [], 78)
    statutes('See 78 Stat. 88A. Refer to (78 Stat. 88b).', [], 78)
    statutes('Under 78 Stat. 88 of this Act, no extension.', [], 78)
    statutes('See 78 Stat. 88 and 78 Stat. 91 in the Act.', [], 78)
    statutes('Amended by 78 Stat. 123 (1964).', [], 78)
    statutes('Under the Act (78 Stat. 22 and 498), the sums.', [], 78)


@pytest.mark.parametrize('page,section', [(178, '55a'), (371, '618a'), (99, '278d'),
                                           (440, '7 USC 2225'), (646, '42 USC 3131')])
def test_section_number_stays_in_cross_reference(page, section):
    path = 'statutes-at-large/vol-062/pl-1-a'
    files = {'s1.md': ('Section 1. Scope\nWords 62 Stat. %d here.' % (page-1)).encode(),
             's2.md': ('Section 2. Rules\nCode (5 U. S. C. 62 Stat. %d%s) governs.' % (page, section)).encode()}
    out = adapter.build_act(dict(UNIT, unit='2:us-sal-split'),
                            dict(act_id=path, title='t', stated=2, corpus_path=path), files)
    assert run.verify_one(out, 'test')['replay'] == 'pass'
    assert [out['_blobs'][h][a:b] for n in kind(out, 'furniture') for h, a, b, _ in n['segments']] == [
        ('62 Stat. %d' % p).encode() for p in (page-1, page)]


@pytest.mark.parametrize('volume,page,left,right', [
    (57, 174, 'pension fund”', '.\n\n5 U. S. C. §§ 10–15.'),
    (61, 78, 'as amended by ', ' 24 Stat. 506; 36 Stat. 1168.section 20'),
    (63, 316, '(34 Stat. 157; ', ' D. C. Code §§ 5–601)'),
    (64, 627, '(58 Stat. 838; ', ' 62 Stat. 1105), to remain available'),
    (68, 557, 'in Public Law 155.', ' Next Project: Construction'),
    (79, 304, '(i) physical therapy ', ', (ii) a plan'),
])
def test_interleaved_running_page(volume, page, left, right):
    pages = [f'{volume} Stat. {p}' for p in (page-1, page, page+1)]
    interruption = f'{left}{pages[1]}{right}'
    statutes(interruption, [], volume)
    statutes(f'First {pages[0]} line. {interruption}. Last {pages[2]} line.', pages, volume)


@pytest.mark.parametrize('citation', [
    '(72 Stat. 145; Public Law 85–426)', 'under (72 Stat. 145 and 498)',
    'Under 72 Stat. 145a as amended', 'See 72 Stat. 145 and 73 Stat. 4',
    '(72 Stat. 145), (ii) another section', 'See 72 Stat. 145, (ii) the rules',
])
def test_citation_with_nearby_running_pages(citation):
    statutes(f'First 72 Stat. 144 line. {citation}. Last 72 Stat. 146 line.',
             ['72 Stat. 144', '72 Stat. 146'], 72)


@pytest.mark.parametrize('v,left,page,right', [
    (122, 'these lawsuits represents ', '121 STAT. 1566', ' a significant burden.'),
    (128, 'submitted for printing in the ', '127 STAT. 648', ' Congressional Record.'),
    (124, 'such an ', '123 STAT. 516', ' order.'),
])
def test_displaced_single_page(v, left, page, right):
    statutes(left + page + right, [page], v)


def test_prior_volume_reference():
    statutes('Under the Act (121 STAT. 1566), the limit applies.', [], 122)
    statutes('See the 127 STAT. 648 edition.', [], 128)
    statutes('In the 121 STAT. 1566, as amended.', [], 122)
    statutes('To the 120 STAT. 1566 edition.', [], 122)
    statutes('For the 121 Stat. 1566 provision.', [], 122)
    statutes('See 121 STAT. 1566 and the Act.', [], 122)
    statutes('Terms 121 STAT. 1566 of this Act.', [], 122)
    statutes('Under the 121 STAT. 1566 reference.', [], 122)


def compact(body, print_marks=()):
    return check('2:us-sal-split', body, print_marks, act='vol-117/a', filename='heading-00001.md', stated=None)


def test_compact_folio_abuts_section_designation():
    out = compact('## Article I\n\nSection 125\n\nRule.\n\nSection 126117 STAT. 2760\n\nMore.\n\n'
                  'Section 127\n\nSection 177 of the Compact entered into force.', ['117 STAT. 2760'])
    assert [p.get('label_raw') for p in kind(out, 'provision')] == ['Section 125', 'Section 126', 'Section 127']


def test_compact_caption_under_section():
    from _lp_util import text
    out = compact('## Article I\n\nSome text.\n\nSection 214 - Annual Report\n\nA report.\n\n'
                  'Section 215 - Trust Fund\n\nTerms.\n\nSection 216 - Grants\n\nFunds.')
    assert [p.get('label_raw') for p in kind(out, 'provision')] == [None, 'Section 214', 'Section 215', 'Section 216']
    assert [text(out, h) for h in kind(out, 'heading')][-3:] == ['Annual Report', 'Trust Fund', 'Grants']


def test_compact_signature_and_return():
    from _lp_util import text
    out = compact('## Article V\n\nSection 451\n\nThe parties agree.\n\nIN WITNESS WHEREOF, the undersigned, '
                  'duly authorized, have signed this Compact.\n\nSigned.\n\n'
                  '(b) 48 USC 1921 note.Compact of Free Association, as Amended, Between the Governments is as follows:')
    p, q = kind(out, 'provision')
    assert text(out, p).endswith('agree.') and text(out, q).startswith('(b)')
    assert text(out, kind(out, 'note')[0]).endswith('Signed.')


def test_compact_signature_is_separate_from_approval():
    from _lp_util import text
    out = compact('## Article V\n\nSection 451\n\nA rule.\n\nIN WITNESS WHEREOF, the undersigned, '
                  'duly authorized, have signed this Compact.\n\nApproved December 17, 2003.')
    assert [text(out, n).split()[0] for n in kind(out, 'note')] == ['IN', 'Approved']


def test_compact_opening():
    out = compact('## PREAMBLE\n\nAffirming the agreement:\n\nNOW, THEREFORE, MUTUALLY AGREE to continue.')
    assert not kind(out, 'provision') and len(kind(out, 'preamble')) == 1


def test_compact_distinguishes_cross_references_and_ranges():
    out = compact('## Article V\n\nSection 124\n\nSection 125 - Section 130 (repealed).\n\nSection 126 of the Compact.'
                  '\n\nSection 127 (as amended) shall apply.\n\nSection 128 - Annual Report\n\nSee section 128.')
    assert [p.get('label_raw') for p in kind(out, 'provision')] == ['Section 124']


def test_compact_titled_sections_not_from_quotation():
    out = compact('## Article V\n\nSection 101\n\nInsert:\n\n“New text.\n\nSection 102 - Grants\n\nA.\n\n'
                  'Section 103 - Education\n\nB.”')
    assert [p.get('label_raw') for p in kind(out, 'provision')] == ['Section 101']


def raw(out):
    return [p.get('label_raw') for p in kind(out, 'provision')]


@pytest.mark.parametrize('labels', [
    ('Art. 1.', 'Art. 2.', 'Art 3.'), ('Article I.', 'Article II.', 'Article III.'),
    ('Article 1.', 'Article 2.', 'Article 3.'), ('Article I.', 'Article II.', 'Artide III.'),
])
def test_embedded_articles_inside_opening(labels):
    out = check('2:us-sal-split', '## An Act\n\nTerms agreed.\n\n' +
                ''.join(t + '\n\nA condition.\n\n' for t in labels), [], filename='pre.md', stated=None)
    assert raw(out) == list(labels) and kind(out, 'preamble')


def test_embedded_articles_are_separate_series_with_execution_and_return():
    from _lp_util import text
    body = ('## Support\n\nTerms.\n\nArticle 1.\n\nOne.\n\nArticle 2.\n\nTwo.\n\nSignatures.\n\nDone at the place.\n\n'
            '## Supplemental\n\nArticle 1.\n\nRule.\n\nArticle 2.\n\nLast.\n\n“In witness whereof we sign.\n\n'
            'Signatures.\n\nThat for the purpose of executing the agreement.\n\nApproved, May 8, 1900.')
    out = compact(body)
    assert raw(out) == [None, 'Article 1.', 'Article 2.', 'Article 1.', 'Article 2.', None]
    assert [text(out, p).split()[0] for p in kind(out, 'note')] == ['Signatures.', '“In', 'Approved,']
    assert text(out, kind(out, 'provision')[-1]).startswith('That for')


def test_marginal_article_echo_and_isolated_references_not_series():
    out = compact('## Agreement\n\nArticle I. Terms.\n\nArticle I.\n\nArticle II. Rules.\n\nArticle II.\n\n'
                  'Articles referred to.\n\nArt. 13.\n\nAnother.\n\nArt. 14.\n\nText.\n\nArt. 1.\n\nReference.')
    assert raw(out) == [None]


def ordinance(t):
    return check('l:us-town', t, [], stated=None)


def test_chapter_article_before_numbered_code_section():
    from _lp_util import text
    out = ordinance('---\ncode\n---\nCHAPTER 1. - TITLE\n\n## Sec. 1-10. - Purpose.\n\nWords.\n\n'
                    'ARTICLE 1. - TERMS\n\nFOOTNOTE(S):\n\nReference.\n\n## Sec. 1-20. - Effect.\n\nMore.')
    assert raw(out) == ['Sec. 1-10.', 'Sec. 1-20.']
    assert [text(out, h) for h in kind(out, 'heading')] == [
        'CHAPTER 1. - TITLE', 'Purpose.', 'ARTICLE 1. - TERMS', 'Effect.']
    assert text(out, kind(out, 'note')[-1]).startswith('FOOTNOTE(S)')


def test_local_enacting_colon_and_exact_print():
    out = ordinance('SECTION I: BE IT RESOLVED.\n\nSECTION II: AND BE IT RESOLVED.\n\n'
                    'SECTION HI: AND BE IT FURTHER RESOLVED.')
    assert raw(out) == ['SECTION I:', 'SECTION II:', 'SECTION HI:']


def test_local_vertical_edge_before_section():
    out = ordinance('|   SECTION    1.  That text.\n\n||   SECTION     2.   This Ordinance shall apply.')
    assert raw(out) == ['SECTION    1.', 'SECTION     2.']


def test_table_and_unmarked_body_are_not_series():
    out = ordinance('Section 1. First.\n\n| SECTION 2. | amending |\n\nSECTION IV: of this code.\n\n'
                    'ARTICLE 3. - Title.\n\nWords.')
    assert raw(out) == ['Section 1.']


def test_local_print_spaced_stops_and_repeated_amending_formula():
    out = ordinance('SECTION 1. Ordered.\n\nSECTION 2 . That this ordinance shall apply.\n\n'
                    'SECTION 3 . This ordinance shall take effect now.')
    assert raw(out) == ['SECTION 1.', 'SECTION 2 .', 'SECTION 3 .']
    out = ordinance('SECTION 3. Section 101.4 of the Code is amended to read:\n\n"Building.\n\n'
                    'SECTION 4. Section 102.3 of the Code is amended to read:\n\n"Site."\n\n'
                    '|   SECTIONS  5. Section 103.1 of the Code is amended.\n\nSECTION 6. This ordinance shall apply.')
    assert raw(out) == ['SECTION 3.', 'SECTION 4.', 'SECTIONS  5.', 'SECTION 6.']


def test_quoted_amendment_not_part_of_an_outer_sequence():
    out = ordinance('SECTION 1. Section 12.4 is amended to read:\n\n"Definitions:\n\n'
                    'SECTION 2. Section 4.1 of this code applies."\n\nSECTION 3. Effective date.')
    assert raw(out) == ['SECTION 1.', 'SECTION 3.']


def test_agreement_series_echoes_not_body():
    out = compact('## Agreement\n\nArticle I. Terms.\n\nArticle I.\n\nArticle II. Rules.\n\nArticle II.\n\n'
                  'In witness whereof, we sign.\n\nAnd,\n\nTerms.\n\nArticle I.\n\nRule one.\n\nArticle II.\n\nRule two.')
    assert raw(out) == [None, None, 'Article I.', 'Article II.']
    assert len(kind(out, 'note')) == 1


def test_terminal_rail_not_internal_table_column():
    out = ordinance('SECTION 1. This is enacted.\n\n|    SECTION   2. This ordinance applies |\n\nnow.')
    assert raw(out) == ['SECTION 1.', 'SECTION   2.']


def test_bylaw_dash_series_is_not_a_preamble():
    from _lp_util import text
    out = ordinance('## ARTICLE I - TERMS\n\n## Section 100 - PURPOSE\n\nText.\n\n'
                    '## Section 101 -   DEFINITIONS\n\nText.\n\nSection 200. End.')
    assert raw(out) == ['Section 100', 'Section 101', 'Section 200.']
    assert [text(out, h) for h in kind(out, 'heading')] == [
        '## ARTICLE I - TERMS', 'PURPOSE', 'DEFINITIONS']


def test_unmarked_contents_do_not_start_the_dash_series():
    out = ordinance('Section 1   Title\n\nSection 2   Effect\n\nARTICLE I\n\n'
                    '## SECTION 1 - TITLE\n\nText.\n\n## SECTION 2 - EFFECT\n\nBody.')
    assert raw(out) == ['SECTION 1', 'SECTION 2']


def test_local_execution_ends_before_exhibit():
    from _lp_util import text
    out = ordinance('## Section 7. Law.\n\nSection S. In the first year.\n\n## Section 9. The clerk.\n\n'
                    'Section I I. This Ordinance shall apply.\n\nADOPTED BY THE MAYOR AND COUNCIL\n\n'
                    'Date.\n\nExhibit A\n\nDescription.')
    assert raw(out) == ['Section 7.', 'Section S.', 'Section 9.', 'Section I I.', None]
    assert text(out, kind(out, 'note')[-1]).endswith('Date.')
    assert text(out, kind(out, 'heading')[-1]) == 'Exhibit A'


def test_zoning_contents_and_damaged_decimal_series():
    from _lp_util import text
    out = ordinance('SECTION 3. This shall apply.\n\nARTICLE   TERMS\n\nCHAPTER   GENERAL\n\n'
                    'CHAPTER   4. NOTES\n\nARTICLE    I: TERMS\n\nRules.\n\nCHAPTER  1.1: TERMS\n\n'
                    'SECTION  1.100: RULES\n\nText.\n\nSECTION  1.101: SITE\n\nText.\n\n'
                    'CHAPTER    553: CODES\n\nSECTION 121500    TERMS\n\nMore.\n\nSECTION 5.500: SCOPE\n\nEnd.')
    assert raw(out) == ['SECTION 3.', None, 'SECTION  1.100:', 'SECTION  1.101:',
                        'SECTION 121500', 'SECTION 5.500:']
    assert 'CHAPTER   4.' in text(out, kind(out, 'note')[-1])
    assert 'CHAPTER    553: CODES' in [text(out, h) for h in kind(out, 'heading')]


def test_marked_index_before_repeated_code_title():
    from _lp_util import text
    out = ordinance('ARTICLE I\n\nINDEX OF CODE\n\n## SECTION 1 - RULES\n\n## SECTION 2 - TERMS\n\n'
                    'ARTICLE I\n\n## SECTION 1 – RULES\n\nBody.\n\n## SECTION 2 - TERMS\n\nBody.')
    assert raw(out) == ['SECTION 1', 'SECTION 2']
    assert 'INDEX OF CODE' in text(out, kind(out, 'note')[-1])


def test_dash_excludes_hyphenated_designations():
    out = ordinance('## Section 125-6 Terms.\n\nText.\n\n## Section 125-27 of this code.\n\nEnd.')
    assert 'Section 125' not in raw(out)


def test_upper_exhibit_and_print_variants():
    from _lp_util import text
    out = ordinance('## Section 1. Text.\n\n$ECTION 2. This applies.\n\n(    Section 3. Text.\n\n'
                    'Section g. In the first year.\n\nADOPTED BY THE MAYOR.\n\nEKHIBIT A\n\n'
                    'Description.\n\nEXHIBIT A\n\nDetails.')
    assert raw(out) == ['Section 1.', '$ECTION 2.', 'Section 3.', 'Section g.', None, None]
    assert text(out, kind(out, 'note')[-1]).endswith('MAYOR.')


def test_standalone_schedule_titles_in_code():
    from _lp_util import text
    out = ordinance('## Section 100 - BASE\n\nText.\n\n## Section 200 - ALTERNATIVE\n\n'
                    'Other.\n\nSCHEDULE I OF BONUSES\n\nDetail.\n\nSCHEDULE II OF BONUSES\n\nEnd.')
    assert [text(out, h) for h in kind(out, 'heading')][-2:] == [
        'SCHEDULE I OF BONUSES', 'SCHEDULE II OF BONUSES']
