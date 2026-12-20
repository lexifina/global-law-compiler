"""Split-file publishing: the file stem locates, but never supplies, an article number."""
import pytest

from _lp_util import build, kind, text


@pytest.mark.parametrize('unit,name,intro,heads,body', [
    ('l:cr', 'articulo-1.md', 'MUNICIPALIDAD DE PRUEBA\nConsiderando:\nQue procede.\nRESUELVE:',
     ['CAPÍTULO I\nObjeto'], 'Artículo 1º—Objeto.'),
    ('l:cr', 'articulo-1.md', 'MUNICIPALIDAD DE PRUEBA\nAcuerdo de hoy.', [], 'Artículo 1: Definición.'),
    ('l:cr', 'articulo-6.md', '', ['Capítulo III: La investigación'], 'Artículo 6: Informe.'),
    ('l:cr', 'articulo-22.md', '', ['Control de los bienes'], 'Artículo 22. Control.'),
    ('s:br-sp', 'art-0004.md', '', ['## CAPÍTULO II\n## Obras', '## Seção I\n## Disposições gerais'],
     'Artigo 4° - Esta lei entra em vigor.'),
    ('s:br-sp', 'adt-0001.md', '', ['## Disposições Transitórias'], 'Artigo 1° - A partir de hoje.'),
])
def test_article_after_intro(unit, name, intro, heads, body):
    data = '\n'.join([intro, *heads, body])
    out = build({name: data.encode()}, 1, unit=unit)
    assert [text(out, n) for n in kind(out, 'provision')] == [body]
    assert [text(out, n) for n in kind(out, 'heading', 'structural_heading')] == heads
    assert [text(out, n) for n in kind(out, 'preamble')] == ([intro] if intro else [])
    if 'RESUELVE:' in data:
        assert [text(out, n) for n in kind(out, 'enacting_words')] == ['RESUELVE:']


def test_cited_article_not_opener():
    body = 'La vigencia se determina por el\nArtículo 6 de la Ley 123.'
    out = build({'articulo-6.md': body.encode()}, 1, unit='l:cr')
    assert [text(out, n) for n in kind(out, 'provision')] == [body]


def test_spanish_suffix_after_degree():
    out = build({'articulo-4.md': 'Artículo 4º—Aplicación.'.encode(),
                 'articulo-4-bis.md': 'Artículo 4º bis- Reglas.'.encode()}, 2, unit='l:cr')
    assert {n['label_raw'] for n in kind(out, 'provision')} == {'Artículo 4º', 'Artículo 4º bis'}
    assert len({n['ext']['provision_candidate'] for n in kind(out, 'provision')}) == 2


def test_municipal_amendment_targets_are_not_new_act_articles():
    body = 'MUNICIPALIDAD DE PRUEBA\nSe modifican los artículos:\nArtículo 3. Uno.\nArtículo 7. Dos.'
    out = build({'articulo-1.md': body.encode()}, 1, unit='l:cr')
    assert len(kind(out, 'provision')) == 1
    assert [text(out, n) for n in kind(out, 'paragraph', 'replacement_text')] == [
        'Artículo 3. Uno.', 'Artículo 7. Dos.']
