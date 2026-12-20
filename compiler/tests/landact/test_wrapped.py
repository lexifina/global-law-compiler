"""A line break in the middle of a citation is not a provision start."""
import pytest

from .test_adapter import all_pass, bundle, rec
from .test_branch_labels import readings


def labels(text, unit):
    raw = ('# Example\n\n' + text).encode()
    b, _ = bundle([(rec('example', unit=unit), raw)])
    all_pass(b)
    return [n.get('label_raw') for n in b.rows('node') if n['kind'] == 'provision']


@pytest.mark.parametrize('text, unit', [
    ('The limits of paragraph 2 of\nArticle 35.\nIt held that paragraph 2 of\nArticle 35 “applied”.', 'i:icj'),
    ('For the purposes of Article 1 of Implementing\nRegulation 2024/120.\nThe provisions of\n'
     'Regulation No 1234/2009.\nThe requirements of Article 5 of\nRegulation No 1234/2009 are clear.',
     'i:cjeu-judgments-cellar'),
    ('The tribunal referred to in\nArticle XX/, the committee mentioned in\nArticle XIII.', 'i:caricom'),
    ('Conforme al\nartículo 18:\nEn virtud del\narticulo 21. párrafo 8. del Convenio.\n'
     'El plazo fijado en el\nartículo 44. párrafo 2.', 'i:upu'),
])
def test_references_alone_not_an_article_sequence(text, unit):
    assert labels(text, unit) == [None]


def test_intervening_citation_retains_the_original_span_owner():
    assert labels('ARTICLE I\nThe list mentioned in\nArticle XIII.\n\nARTICLE II\nEnd.', 'i:caricom') == [
        'ARTICLE I', 'ARTICLE II']


@pytest.mark.parametrize('between', ['of.\n', 'of\n\n', 'of\n   \n'])
def test_not_joined_after_terminal_punctuation_or_paragraph_break(between):
    assert labels('An application of paragraph 2 ' + between + 'Article 35.\nText.\nArticle 36.\nEnd.',
                  'i:icj') == ['Article 35.', 'Article 36.']


def test_roman_display_keep_printed_separators_without_reconstruction():
    assert readings('ARTICLE XX\nText.\nARTICLE XX/I\nOther.\nARTICLE XX/II\nEnd.\n'
                    'ARTICLE XX.XV\nMore.\nARTICLE XXX/11\nClose.', 'i:caricom') == [
        ('art:xx', 'ARTICLE XX'), ('art:xx%2Fi', 'ARTICLE XX/I'), ('art:xx%2Fii', 'ARTICLE XX/II'),
        ('art:xx.xv', 'ARTICLE XX.XV'), ('art:xxx%2F11', 'ARTICLE XXX/11')]


def test_roman_prose_not_extended():
    assert readings('ARTICLE I\nText.\nARTICLE II\nOther.', 'i:caricom') == [
        ('art:i', 'ARTICLE I'), ('art:ii', 'ARTICLE II')]


def test_verb_in_judicial_prose_after_page_title():
    text = ('An application.\n\nCASE 1\n\nRegulation No 234/2019 and carry out an assessment.\n'
            'Text.\nRegulation No 234/2019 must be understood as a whole.')
    assert labels(text, 'i:cjeu-judgments-cellar') == [None]


def test_explicit_headings_retained_even_after_preposition():
    assert labels('The tribunal referred to in\n## Article IV.\nText.\n## Article V.\nText.',
                  'i:caricom') == ['Article IV.', 'Article V.']
