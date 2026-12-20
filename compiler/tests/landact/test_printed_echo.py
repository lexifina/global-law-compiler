"""A Markdown number with a direct, literal printed counterpart is one display."""
import pytest
from .test_adapter import all_pass, bundle, rec


def parse(body, unit):
    b, _ = bundle([(rec('m', unit=unit), ('---\ntitle: Law\n---\n\n' + body + '\n').encode())])
    all_pass(b)
    return [n for n in b.rows('node')]


def labels(nodes):
    return [n.get('label_raw') for n in nodes if n['kind'] == 'provision']


@pytest.mark.parametrize('unit,body,want', [
    ('l:us-example', 'ORDINANCE\n\n## Section 1.\n\n    Section 1. That the code be amended.', ['Section 1.']),
    ('l:us-example', 'ORDINANCE\n\n## Section 30-105.\n\nSection 30-105. Overtime.\nText.', ['Section 30-105.']),
    ('l:ro-example', 'HOTARARE\n\n## Art. 1 :\n\nArt. 1 : Se actualizeaza taxele.\n\n'
                     '## Art.2:\n\nArt.2: Prezenta hotarare va fi dusa.', ['Art. 1', 'Art.2']),
    ('s:aw-example', 'RIJKSWET\n\n## Artikel 1\n\n         Artikel 1\n\nDe overeenkomst.\n\n'
                     '## Artikel 2\n\n    Artikel 2\n\nDeze wet treedt in werking.', ['Artikel 1', 'Artikel 2']),
])
def test_empty_marked_section(unit, body, want):
    assert labels(parse(body, unit)) == want


def test_section_in_title_has_no_address():
    body = ('AN ORDINANCE TO AMEND THE CODE BY REVISING\n\n## SECTION 30-82\n'
            ' SECTION 30-82 OF SAID CODE; OFFICERS DESIGNATED.\n\n BE IT ORDAINED BY THE COUNCIL:\n\n'
            '## Section 1.\n    Section 1. That Section 30-82 of the Code be amended.')
    nodes = parse(body, 'l:us-example')
    assert labels(nodes) == ['Section 1.']
    assert sum(n['kind'] == 'enacting_words' for n in nodes) == 1


@pytest.mark.parametrize('heading,reprint', [
    ('Section 1.', 'Section 11. Effective date.'),
    ('Section 1.\n\nThere shall be a committee.', 'Section 1. That the code be amended.'),
    ('Section 1.', '## Section 1.\n\nThat the code be amended.'),
])
def test_not_an_empty_marked_section(heading, reprint):
    body = f'ORDINANCE\n\n## {heading}\n\n{reprint}'
    assert len(labels(parse(body, 'l:us-example'))) == 2


@pytest.mark.parametrize('tail', ['OF SAID CODE; OFFICERS.', 'IS AMENDED.\n BE IT ORDAINED BY THE COUNCIL:',
                                  'OF SAID CODE; OFFICERS.\nText.\n BE IT ORDAINED BY THE COUNCIL:'])
def test_title_reference_requires_code_and_immediate_formula(tail):
    body = ('AN ORDINANCE\n\n## SECTION 30-82\n SECTION 30-82 ' + tail +
            '\n\n## Section 1.\n    Section 1. Effective date.')
    assert labels(parse(body, 'l:us-example')) == ['SECTION 30-82', 'SECTION 30-82', 'Section 1.']
