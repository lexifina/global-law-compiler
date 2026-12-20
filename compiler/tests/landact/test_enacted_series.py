"""Formulas adjoining operative text in otherwise undivided acts."""
import pytest

from .test_adapter import all_pass, bundle, rec


def parts(country, text):
    data = ('# Example\n\n' + text).encode()
    b, _ = bundle([(rec('order', unit='l:' + country + '-sample'), data)])
    all_pass(b)
    out = []
    for n in b.rows('node'):
        if n['kind'] in ('preamble', 'enacting_words', 'provision'):
            (_, a, z, _), = n['segments']
            out.append((n['kind'], n.get('label_raw'), data[a:z].decode()))
    return out


PH = ('NOW, THEREFORE, I, ÉXAMPLE, President of the Philippines, by virtue of the '
      'powers vested in me by law, do hereby')


@pytest.mark.parametrize('order', ['create a committee.', 'declare the date a holiday.'])
def test_formula_and_order_share_a_line(order):
    assert parts('ph', 'WHEREAS, text;\n\n' + PH + ' ' + order) == [
        ('preamble', None, 'WHEREAS, text;'), ('enacting_words', None, PH),
        ('provision', None, order)]


@pytest.mark.parametrize('country, text', [('ph', PH), ('ph', 'Citing: ' + PH + ' declare it.'),
                                           ('ph', PH + ' report the order.'), ('us', PH + ' create a body.')])
def test_not_an_order(country, text):
    assert not any(k == 'enacting_words' for k, *_ in parts(country, text))


BR = 'Considerando:\n## artigo 24\nartigo 24 e 28 da Lei Complementar.\n\nDECRETA:'
FIRST = '## Art.\n1\nArt.\n1º O texto.\n\n## §\n1\n§\n1º O parágrafo.'
SECOND = '## Art.\n2\nArt.\n2º A norma.'


def test_wrapped_repeated_displays_after_recital_reference():
    assert parts('br', '\n\n'.join([BR, FIRST, SECOND])) == [
        ('preamble', None, BR.split('\n\n')[0]), ('enacting_words', None, 'DECRETA:'),
        ('provision', 'Art.\n1', FIRST), ('provision', 'Art.\n2', SECOND)]


@pytest.mark.parametrize('second', [SECOND.replace('2º', '3º'), SECOND.replace('2', '4'),
                                    SECOND.replace('2º A', '2º da'), SECOND.replace('Art.', 'Artigo')])
def test_do_not_fill_incomplete_series(second):
    assert [k for k, *_ in parts('br', '\n\n'.join([BR, FIRST, second]))] == ['provision']


CA_PRE = 'Section 6 of the Act authorizes the acquisition of property.'
CA = 'NOW THEREFORE The Council of The Corporation of the City of\nExample ENACTS AS FOLLOWS:'
CA_SEC = '## Section 1\n1. THAT the acquisition is authorized.'


def test_council_enactment_before_single_section():
    assert parts('ca', '\n\n'.join([CA_PRE, CA, CA_SEC])) == [
        ('preamble', None, CA_PRE), ('enacting_words', None, CA), ('provision', 'Section 1', CA_SEC)]


@pytest.mark.parametrize('text', [CA_SEC.replace('1.', '2.'), CA_SEC.replace('1. THAT', '1. of'),
                                  CA_SEC + '\n2. THAT the date be set.'])
def test_not_one_explicit_paired_section(text):
    assert [k for k, *_ in parts('ca', '\n\n'.join([CA_PRE, CA, text]))] == ['provision']


def test_council_lands_one_section():
    section = '## Section 1\n1.     The lands acquired by the city are set apart.'
    assert parts('ca', '\n\n'.join([CA_PRE, CA, section])) == [
        ('preamble', None, CA_PRE), ('enacting_words', None, CA), ('provision', 'Section 1', section)]


CA_ORD = ('Now Therefore, The Council of The Corporation of the City of Example Enacts as\nFollows:',
          'NOW THEREFORE THE COUNCIL OF THE CORPORATION OF THE CITY\nOF EXAMPLE HEREBY ENACTS AS FOLLOWS:',
          'NOW THEREFORE the Council of the City of Example, in open meeting assembled, ENACTS PS\nFOLLOWS:')


@pytest.mark.parametrize('formula', CA_ORD)
def test_flush_council_sections(formula):
    one = '1. INTERPRETATION\n\n1.1    In this bylaw the following words apply:'
    two = '2.    The provisions of this bylaw apply from\n2017.'
    three = '3.   a) Real property is included.'
    assert parts('ca', '\n\n'.join([CA_PRE, formula, one, two, three])) == [
        ('preamble', None, CA_PRE), ('enacting_words', None, formula),
        ('provision', '1.', one), ('provision', '2.', two), ('provision', '3.', three)]


@pytest.mark.parametrize('body', ['1. Scope.\n3. Repeal.', '1. Scope.\n1. Repeal.',
                                  '1. Scope.\n  2. Repeal.', '1. Scope.\n2. Repeal.\n1. Other.',
                                  '1. Scope.\n2. Repeal.\n3. of the Act.',
                                  '1. Insert as follows: “\n2. New text.\n”'])
def test_not_confirmed_as_top_level(body):
    assert not any(l for _, l, _ in parts('ca', '\n\n'.join([CA_PRE, CA_ORD[0], body])))


def test_requires_council_context():
    assert not any(l for _, l, _ in parts('ca', CA_PRE + '\n1. Scope.\n2. Repeal.'))


def test_spaced_decree_and_display_pair():
    pre = 'Considerando o disposto na Lei.'
    art = '## Art. 1\nArt. 1º. Fica sem efeitos o Decreto.'
    assert parts('br', '\n\n'.join([pre, 'D E C R E T A :', art])) == [
        ('preamble', None, pre), ('enacting_words', None, 'D E C R E T A :'), ('provision', 'Art. 1', art)]


@pytest.mark.parametrize('body', ['Art. 2º A norma.', 'Art. 1º da Lei;', 'Art. 1º A norma.\nArt. 2º A data.'])
def test_unconfirmed_decree(body):
    text = 'Considerando:\nD E C R E T A :\n## Art. 1\n' + body
    # The primary reader may itself parse a second article. This fallback must abstain.
    from compiler.frontends.landact import series
    assert not series.enacted(text.splitlines(), 0, 'br')


def test_single_modification_after_acuerdo():
    pre = 'Teniendo en cuenta las circunstancias.\n\nEn su virtud, en el uso de la autorización,'
    art = '## Artículo 1. Modificación de la Orden\n\nSe modifica el artículo.\n\n«Disposición transitoria segunda.»'
    assert parts('es', '\n\n'.join([pre, 'ACUERDO:', art])) == [
        ('preamble', None, pre), ('enacting_words', None, 'ACUERDO:'), ('provision', 'Artículo 1.', art)]
    assert not any(l for _, l, _ in parts('es', pre + '\n' + art))
