"""Printed US ordinance displays, references and subscriptions."""
import pytest

from .test_adapter import all_pass, rec
from .test_ordinals import read

UNIT = 'l:us-example'
TITLE = ('Ordinance No. 22\nAN ORDINANCE AMENDING PARAGRAPH A OF\n\n'
         '## SECTION 2.702\nSECTION 2.702 OF ORDINANCE 100 AS LAST AMENDED\nBY ORDINANCE 200.')
VERB = 'Be it ordained by the City of Example, South Dakota:'
BODY = '## Section 1.\n     Section 1. That the provisions apply.'
TEXT = f'{TITLE}\n{VERB}\n\n{BODY}'


def labels(doc, unit=UNIT):
    return [lab for k, lab, _ in read(unit, doc) if k == 'provision']


@pytest.mark.parametrize('gap', [' ', '\n'])
@pytest.mark.parametrize('ref', ['OF ORDINANCE 100', 'THEREOF, RELATING TO REGISTRATION', 'OF CHAPTER 2'])
def test_title_reference_ends_before_enacting_formula(ref, gap):
    doc = TEXT.replace('OF ORDINANCE 100', ref).replace('Example, ', 'Example,' + gap)
    assert labels(doc) == ['Section 1.']
    rows = read(UNIT, doc)
    assert any(k == 'preamble' and t.endswith('BY ORDINANCE 200.') for k, _, t in rows)
    assert [t.replace('\n', ' ') for k, _, t in rows if k == 'enacting_words'] == [VERB]


@pytest.mark.parametrize('a,b', [('AN ORDINANCE', 'Notice'), ('SECTION 2.702 OF', 'SECTION 2.701 OF'),
                                 ('Be it ordained', 'Ordered'), ('Section 1.', 'Section 3.'),
                                 ('OF ORDINANCE', 'Penalty.'), ('\nBe it', '\nOther text.\nOrdered')])
def test_no_assumed_title(a, b):
    assert 'SECTION 2.702' in labels(TEXT.replace(a, b))


def test_inserted_section_reference_not_a_second_enactment():
    ref = ('## Section 1:\nSection 1: That Title 15 be amended by adding thereto\n\n'
           '## Section 15.269\nSection 15.269 to read as follows:\n\n     15.269 Rezoning land.')
    doc = 'An ordinance amending Title 15.\n' + VERB + '\n\n' + ref
    assert labels(doc) == ['Section 1:']
    assert [t for k, _, t in read(UNIT, doc) if k == 'provision'] == [ref]
    for a, b in [('to read as follows:', 'Scope.'), ('thereto', 'it.'), ('15.269 Rezoning', '15.270 Scope')]:
        assert 'Section 15.269' in labels(doc.replace(a, b))


@pytest.mark.parametrize('mark', ['.', ':'])
def test_publisher_display_and_its_echo_outside_expression(mark):
    from .test_corekeys import build, ids
    doc = ('Ordinance No. 22\n' + VERB + '\n\n' + BODY.replace('1.', '1' + mark)).encode()
    b, _ = build([(rec('r', unit=UNIT), doc)])
    all_pass(b)
    assert [(o['address'], o['pexpr']) for o in b.rows('occurrence')] == [
        ('sec:1', ids.pexpr_key('That the provisions apply.'))]


def test_quarter_section_reference_is_part_of_the_land_description():
    ref = '\n\n## Section 7\n   Section 7, Township 101, Range 49, State;'
    site = '\nThe south half of the Northeast Quarter (NE 1/4) of' + ref
    doc = 'Ordinance No. 42\n' + VERB + '\n\n' + BODY + site + site + '\n\n## Section 2.\nSection 2. Final.'
    assert labels(doc) == ['Section 1.', 'Section 2.']
    for a, b in [('Township', 'District'), ('Quarter', 'Lot'), ('Range', 'Parcel')]:
        assert 'Section 7' in labels(doc.replace(a, b))
    assert 'Section 7' in labels(doc, 'l:ph-example')


@pytest.mark.parametrize('body', ['## Section 1.\nSection 1. That the section is amended.',
                                  '## Section 1\nSection 1, That the section is amended.'])
def test_wrapped_enactment_with_paragraph_break(body):
    doc = TEXT.replace(BODY, body).replace('Example, ', 'Example,\n\n')
    assert len(labels(doc)) == 1
    assert [t for k, _, t in read(UNIT, doc) if k == 'enacting_words'] == [VERB.replace(', ', ',\n\n')]


@pytest.mark.parametrize('date,tail', [('29th day of January, 1948.', ''),
                                       ('25_     day of May , 1948.', '\n\nATTEST:'),
                                       ('2nd day of July , 19 87 •', '\nATTEST: City Clerk'),
                                       ('   18th', '\n\n\n\nATTEST:')])
def test_adoption_after_last_enacted_words(date, tail):
    text = 'Adopted this ' + date + tail
    doc = 'Ordinance No. 2\n' + VERB + '\n\n' + BODY + '\n     ' + text
    rows = read(UNIT, doc)
    assert [t for k, _, t in rows if k == 'provision'] == [BODY]
    assert text in [t for k, _, t in rows if k == 'furniture']


@pytest.mark.parametrize('tail', ['2nd day of the year.', '25th', '29th day of September, 2020.\n\n## Section 2.\nScope.',
                                  '17th day of April, 1920.\n## Annex 1\nRates.', '4th in council.\nATTEST:',
                                  '25th day of February 1948.\nContinued in force until January.',
                                  '25th day of February 1948.\n(a) Conditions.',
                                  '25th day of May 1948.\nSchedule 1\nRates.'])
def test_no_intermediate_adoption_cut(tail):
    doc = 'Ordinance No. 2\n' + VERB + '\n\n' + BODY + '\nAdopted this ' + tail
    assert any('Adopted this' in t for k, _, t in read(UNIT, doc) if k == 'provision')


def test_no_subscription_inside_a_form():
    form = '“The form reads.\nAdopted this 22nd day of November, 1948.\nATTEST:\nSigned.”'
    doc = 'Ordinance No. 2\n' + VERB + '\n\n' + BODY + '\n' + form
    assert any('Adopted this' in t for k, _, t in read(UNIT, doc) if k == 'provision')


@pytest.mark.parametrize('date,tail', [('3rd day of May, 1962.', 'City Auditor'),
                                       ('1st.   day of  May _, 19   62.', 'ATTEST;'),
                                       ('2nd day of    June , 19 6 2.', 'ATTEST:'),
                                       ('3rd day of March 1962.', '\n'*10 + 'ATTEST:')])
def test_spaced_subscription_with_office(date, tail):
    doc = TEXT + '\nAdopted this ' + date + '\n' + tail
    assert [t for k, _, t in read(UNIT, doc) if k == 'provision'] == [BODY]
    assert not any(k == 'furniture' for k, _, _ in read(UNIT, doc.replace('Be it ordained', 'Presented')))


def test_repeated_amendment_target_instructions():
    doc = TEXT.replace('the provisions apply.', 'Section 15.16A02, of Ordinance 100, be, and\n'
                       'the same is hereby amended as follows:')
    doc += ('\n\n## Section 15.16A02\nSection 15.16A02 first paragraph, change phrase, "text" to "title".\n\n'
            '## Section 15.16A02\nSection 15.16A02 Subsection 5, after, "end", add "here".\n\n'
            '## Section 2.\nSection 2. That the ordinance take effect now.')
    assert labels(doc) == ['Section 1.', 'Section 2.']
    for a, b in [('the same is hereby amended', 'all is'), ('That Section 15.16A02', 'That Section 15.16B02'),
                 ('Subsection 5, after,', 'Scope.')]:
        assert len(labels(doc.replace(a, b))) > 2


@pytest.mark.parametrize('township', ['Township 1 North, Range 2 West', 'Township 1 Range 2'])
def test_surveys_with_direction(township):
    site = '\nThe Northeast Quarter of -\n\n## Section 2\nSection 2, ' + township
    assert labels(TEXT + site) == ['Section 1.']
    assert 'Section 2' in labels(TEXT + site.replace('Range', 'Area'))


def test_unpunctuated_marker_and_echo():
    body = BODY.replace('1.', '1')
    assert labels(TEXT.replace(BODY, body)) == ['Section 1']
    assert labels(TEXT + '\n\n## Section 2\nSection 2    That the ordinance take effect.') == ['Section 1.', 'Section 2']


@pytest.mark.parametrize('lead', ['in accordance with', 'listed under'])
def test_final_punctuated_citation(lead):
    doc = TEXT + '\nThe body acts ' + lead + '\n\n## Section 2.201.\nSection 2.201.\n4. Next rule.'
    assert labels(doc) == ['Section 1.']
    for a, b in [(lead, 'here.'), ('Section 2.201.\n4.', 'Section 2.201. Scope.\n4.')]:
        assert len(labels(doc.replace(a, b))) > 1


def test_ordinate_with_slash_and_titled_replacement():
    body = ('## Section 1\nSection 1/ That Title 3 be amended, by amending\n\n'
            '## Section 3.205\nSection 3.205 Vacation Leave to read as follows:\n\n3.205 Vacation Leave: Text.')
    doc = TEXT.replace(BODY, body)
    assert labels(doc) == ['Section 1/']
    assert len(labels(doc.replace('3.205 Vacation Leave:', '3.205 Salary:'))) > 1
