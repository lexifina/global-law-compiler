"""Article displays in municipal publication series, including interposed folios."""
import pytest

from .test_shared_boundaries import _nodes

RS = 'l:rs-novi-sad'
AR = 'l:ar-moreno'
RS_PAGE = '29. januar 2008. SLU@BENI LIST GRADA NOVOG SADA Broj 3 – Strana 79.'
AR_PAGE = 'Municipio de Moreno       Boletin Oﬁcial Municipal       Pag. 5'


@pytest.mark.parametrize('one', ['Члан 1.', 'Члан 1'])
@pytest.mark.parametrize('cap,label', [('II. ПРАВА И ОБАВЕЗЕ', 'II.'), ('2. Обавезе', '2.'), ('Извршење', None)])
def test_numbered_publication(one, cap, label):
    title = 'ОДЛУКУ\nО УРЕЂЕЊУ ГРАДА'
    first = '## ' + one + '\nЧлан 5. мења се и гласи:\n„Члан 5.\nОдлука важи.“'
    last = '## Члан 2.\nОва одлука ступа на снагу.'
    rows, stats = _nodes('\n\n'.join([title, first, cap, last]), unit=RS, lang='slavic-cyr')
    assert [(n['kind'], s.strip()) for n, s in rows] == [
        ('heading', title), ('provision', first), ('heading', cap), ('provision', last)]
    assert [n.get('label_raw') for n, _ in rows] == [None, one, label, 'Члан 2.']
    assert stats['provisions'] == 2


@pytest.mark.parametrize('one', ['ARTÍCULO 1°:', 'ARTICULO 1º:', 'Artículo 1:', 'ARTÍCULO 1 °:', 'ARTÍCULO 1 º:'])
def test_enacted_series_not_references(one):
    pre = 'Ordenanza Nº 1/15\nVISTO el Artículo 6°: de la ordenanza anterior\nORDENANZA'
    rule = one + ' Modifícase el Artículo 2° de la ordenanza.'
    end = 'ARTÍCULO 2°: Comuníquese al Departamento Ejecutivo.'
    sig = 'SALA DE SESIONES\nSecretario\nComunicado al D.E.\nPromulgada mediante decreto.'
    rows, _ = _nodes('\n '.join([pre, rule, end, sig]), unit=AR, lang='es/pt')
    assert [(n['kind'], s.strip()) for n, s in rows] == [
        ('preamble', pre), ('provision', rule), ('provision', end), ('furniture', sig)]
    assert [n.get('label_raw') for n, _ in rows] == [None, one, 'ARTÍCULO 2°:', None]


@pytest.mark.parametrize('unit,lang,head,first,page,last', [
    (AR, 'es/pt', 'Ordenanza Nº 7\nORDENANZA', 'ARTÍCULO 1°: Los municipios', AR_PAGE,
     'ARTÍCULO 2°: Comuníquese.\nSALA DE SESIONES\nSecretario'),
    (RS, 'slavic-cyr', 'ОДЛУКУ', '## Члан 1.\nИзмене и допуне', RS_PAGE,
     '## Члан 2.\nОва одлука ступа на снагу.'),
])
def test_printed_folio(unit, lang, head, first, page, last):
    sep = '\n ' if unit == AR else '\n'
    rows, stats = _nodes(sep.join([head, first, page, 'text.', last]), unit=unit, lang=lang)
    assert stats['provisions'] == 2
    assert len(next(n for n, _ in rows if n['kind'] == 'provision')['segments']) == 2
    assert page in [s.strip() for n, s in rows if n['kind'] == 'furniture']


@pytest.mark.parametrize('unit,lang,doc', [
    (RS, 'slavic-cyr', 'ОДЛУКУ\n## Члан 1.\nПример.\n## Члан 1.\nПример.'),
    (AR, 'es/pt', 'Ordenanza Nº 1\nORDENANZA\n ARTÍCULO 1°: El\n ARTÍCULO 1°: Otro.\nSALA DE SESIONES'),
    (AR, 'es/pt', 'Ordenanza Nº 1\n ARTÍCULO 1°: El\n ARTÍCULO 2°: Otro.\nSALA DE SESIONES'),
])
def test_restart_or_missing_formula(unit, lang, doc):
    from compiler.frontends.repoact.passes import _municipal_articles

    lines = doc.splitlines()
    whole = [dict(path=['text'], label_raw=None, context=[], a=0, b=len(lines))]
    assert _municipal_articles(lines, whole, unit) == whole


def test_nested_printed_captions():
    doc = ('ОДЛУКУ\nI. ОПШТЕ ОДРЕДБЕ\n## Члан 1.\nПример.\nII. ДЕЛОКРУГ,\n'
           'ОРГАНИЗАЦИЈА И СЛУЖБЕ\n1. Градске управе\n## Члан 2.\nПример.')
    rows, _ = _nodes(doc, unit=RS, lang='slavic-cyr')
    assert [n.get('label_raw') for n, _ in rows] == [None, 'I.', 'Члан 1.', 'II.', '1.', 'Члан 2.']
