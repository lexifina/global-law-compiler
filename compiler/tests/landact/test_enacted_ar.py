"""Argentina: consecutive enacted displays in otherwise undivided text."""
import pytest
from compiler.frontends.landact import series
from .test_ordinals import read


VERB = ('El Senado y Cámara de Diputados de la Nación Argentina reunidos en Congreso, '
        'etc. sancionan con fuerza de Ley:')
LAW = ('Ley 12.345\n\nMateria.\n\n' + VERB + '\n\n'
       'ARTICULO 1° — El área de aplicación.\n\n'
       'ARTICULO 2° — La vigencia.\n\n'
       'ARTICULO 3º — Comuníquese al Poder Ejecutivo.')
ORD = ('ORDENANZA Nº 1000 /012\n\n## Articulo 1º.-\n\nDeclárase de interés local.\n'
       '## Artículo          2º.-\nComuníquese.')
SHORT = ('Ordenanza N° 1234 (05/06/2011)\n## Art1º:\nDeclárase de interés.\n'
         '## Art.2º:\nHágase saber.')


@pytest.mark.parametrize('body,labels', [
    (LAW, ['ARTICULO 1°', 'ARTICULO 2°', 'ARTICULO 3º']),
    (ORD, ['Articulo 1º', 'Artículo          2º']),
    (SHORT, ['Art1º', 'Art.2º'])])
def test_enacted(body, labels):
    rows = read('l:ar-example', body)
    assert [s for k, l, s in rows if k == 'enacting_words'] == ([VERB] if body == LAW else [])
    assert [l for k, l, s in rows if k == 'provision'] == labels
    assert all(s.startswith((l, '## ' + l)) for k, l, s in rows if k == 'provision')
    assert not series.enacted(body.splitlines(), 0, 'uy')


@pytest.mark.parametrize('body', [
    LAW.replace('Ley 12.345', 'Proyecto de Ley 12.345'), LAW.replace(VERB, 'Vista la Ley:'),
    LAW.replace('2°', '3°'), LAW.replace('2° —', '2° de la Ley'),
    LAW.replace('El área de aplicación.', 'La nueva redacción: «').replace('vigencia.', 'vigencia.»'),
    LAW.replace('ARTICULO 2°', 'ARTICULO 2° BIS'), LAW.replace(VERB, VERB + '\nTexto:'),
    ORD.replace('ORDENANZA', 'VISTA LA ORDENANZA'), ORD.replace('2º', '1º'),
    ORD + '\n## Articulo 3º.-\n', ORD.replace('Declárase de interés local.', ''),
    ORD.replace('Artículo          2º.-', 'Art.2º:'), SHORT + '\n## Otra sección',
    SHORT + '\n## Art.1º:\nUn decreto.', SHORT.replace('Art.2º:', 'Art.2º de la ley'),
])
def test_no_inference(body):
    assert not series.enacted(body.splitlines(), 0, 'ar')
