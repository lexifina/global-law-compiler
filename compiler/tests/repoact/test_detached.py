"""A shared article boundary is allowed only inside an undivided host."""
import pytest

from .test_shared_boundaries import _nodes


@pytest.mark.parametrize('lang', ['it', 'es/pt'])  # broad western group in the held index
@pytest.mark.parametrize('mark', ['Art. 1.', 'Art. 1'])
def test_article_after_approval(mark, lang):
    first = 'REGIONE UMBRIA\nIL CONSIGLIO REGIONALE\nHA APPROVATO\nla seguente legge:'
    rule = mark + '\nLa presente legge acquista efficacia dopo trenta giorni.'
    rows, stats = _nodes(first + '\n\n' + rule, unit='s:it-55', lang=lang)
    assert [(n['kind'], t.strip()) for n, t in rows] == [('preamble', first), ('provision', rule)]
    assert rows[1][0]['label_raw'] == mark and rows[1][0]['label_source'] == 'text'
    assert stats['preamble'] == stats['provisions'] == stats['shared_cuts'] == 1
    assert not stats['whole_text']


@pytest.mark.parametrize('first', ['MODEL', 'SCHEDULE', 'Table of contents', 'Annex A', 'Formulaire'])
def test_exclude_specimens(first):
    rows, stats = _nodes(first + '\nArt. 1.\nLa presente legge ha effetto immediato.',
                         unit='s:it-55', lang='it')
    assert 'Art. 1.' not in [n.get('label_raw') for n, t in rows]


def test_not_a_title_article_pair():
    rows, stats = _nodes('REGIONE UMBRIA\nArt. 1.\ndel regolamento regionale n. 4.',
                         unit='s:it-55', lang='it')
    assert stats['whole_text']


@pytest.mark.parametrize('law,pub', [
    ('la seguente legge:', "La presente legge regionale sara' pubblicata nel Bollettino ufficiale."),
    ('il seguente regolamento regionale:', 'Il presente regolamento sarà pubblicato nel Bollettino ufficiale.'),
])
@pytest.mark.parametrize('mark', ['Art. 1.', 'Art. 1'])
def test_formula_numbered_paragraph_and_publication(law, pub, mark):
    pre = 'REGIONE VALLE D\'AOSTA\nLEGGE REGIONALE 30 luglio 1991, n. 27\nPROMULGA\n' + law
    rule = mark + '\n1. Il comune pubblica il prospetto.'
    end = pub + "\nE' fatto obbligo a chiunque spetti di osservarla."
    rows, stats = _nodes('\n'.join([pre, rule, end]), unit='s:it-23', lang='es/pt')
    assert [(n['kind'], x.strip()) for n, x in rows] == [
        ('preamble', pre), ('provision', rule), ('note', end)]
    assert rows[1][0]['label_raw'] == mark
    assert rows[1][0]['ext']['path'] == ['art:1']
    assert not stats['whole_text']


def test_not_an_operative_first_article():
    t = 'REGIONE UMBRIA\nIl comma 2 è sostituito dal seguente:\nArt. 1.\n1. La regola si applica.'
    rows, _ = _nodes(t, unit='s:it-55', lang='es/pt')
    assert all(n.get('label_raw') != 'Art. 1.' for n, _ in rows)
