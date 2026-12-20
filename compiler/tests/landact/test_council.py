"""Detached municipal displays: only a corroborated complete run or printed extract."""
import pytest
from compiler.frontends.landact import series
from .test_ordinals import read


COUNCIL = 'EL CONCEJO DELIBERANTE DE GENERAL ACHA'
VERB = 'SANCIONA CON FUERZA DE\n\nORDENANZA'
END = 'DADA EN SALA DE SESIONES EL DÍA DIEZ DE MAYO\nDE DOS MIL VEINTE.\nORDENANZA Nº 05/2020'
TEXT = ('Municipalidad de Gral. Acha\nORDENANZA\nVISTO:\nLo dispuesto.\n' + COUNCIL + '\n' + VERB +
        '\n## Articulo 1º:\n\nApruébase el convenio.\n## Artículo 2º:\nQueda autorizada la obra.\n'
        '## Articulo 3º:\nRegístrese, comuníquese al Departamento\nEjecutivo y archívese. –\n' + END)


@pytest.mark.parametrize('council', [COUNCIL, 'EL CONCEJO DELIBERANTE\nDE LA CIUDAD DE GENERAL ACHA'])
@pytest.mark.parametrize('verb', [VERB, 'SANCIONA POR FUERZA DE ORDENANZA', 'SANCIONA CON FUERZA\nDE ORDENANZA'])
@pytest.mark.parametrize('upper', [False, True])
def test_council(council, verb, upper):
    body = TEXT.replace(COUNCIL, council).replace(VERB, verb)
    labels = ['Articulo 1º', 'Artículo 2º', 'Articulo 3º']
    if upper:
        for l in labels:
            body = body.replace(l+':', l.upper()+'.-')
        labels = [l.upper() for l in labels]
    rows = read('l:ar-example', body)
    assert [l for k, l, _ in rows if k == 'provision'] == labels
    assert [s for k, _, s in rows if k == 'enacting_words'] == [verb]
    assert [s for k, _, s in rows if k == 'provision'][-1].endswith('Ejecutivo y archívese. –')
    assert [s for k, _, s in rows if k == 'furniture'] == [END]
    assert not series.enacted(body.splitlines(), 0, 'pe')


@pytest.mark.parametrize('body', [
    TEXT.replace(COUNCIL, 'COMISIÓN'), TEXT.replace('SANCIONA', 'PROYECTO'),
    TEXT.replace('VISTO:', '«VISTO:')+'»', TEXT.replace('Apruébase el convenio.', 'Texto: «').replace('obra.', 'obra.»'),
    TEXT.replace('Queda autorizada la obra.', ''), TEXT.replace('2º', '1º'), TEXT.replace('3º', '4º'),
    TEXT.replace('## Artículo 2º:', 'Artículo 2º de la ley'), TEXT.replace('2º:', '2º bis:'),
    TEXT.replace('Regístrese', 'Véase'), TEXT.replace('DE DOS MIL', 'DEL AÑO'),
    TEXT.replace('VISTO:', '## ANEXO'), TEXT.replace('Queda', 'TÍTULO II\nQueda'),
    TEXT.replace('Apruébase', 'Art. 7.- Otra cosa.\nApruébase'), TEXT.replace(END, ''),
    TEXT + '\nANEXO I\nOrdenación.', TEXT + '\n' + TEXT,
])
def test_incomplete_council(body):
    assert not series.enacted(body.splitlines(), 0, 'ar')


@pytest.mark.parametrize('slogan', ['', '“CUIDEMOS EL AMBIENTE”\n'])
def test_repeated_council_imprint(slogan):
    from .test_de_register import read as segments
    mark = slogan + 'Municipalidad de Gral. Acha\nCONCEJO DELIBERANTE'
    s = TEXT.replace('Municipalidad de Gral. Acha', mark).replace(' el convenio.', f'\n\n{mark}\n\nel convenio.')
    rows = segments('l:ar-example', s)
    assert [s for k, _, s in rows if k == 'furniture'] == [mark, END]
    assert [s for k, _, s in rows if k == 'provision'][0] == '## Articulo 1º:\n\nApruébase\nel convenio.'
    for changed in [s.replace('Gral.', 'General', 1), s.replace('Apruébase\n\n', 'Apruébase\n')]:
        assert not any(k == 'furniture' and 'DELIBERANTE' in z for k, _, z in segments('l:ar-example', changed))


DATE = 'ORDENANZA Nº 1.234   (20/02/1.990)'
ORDER = DATE + '\n\n## Art. 1º:\n\nDeclárase de interés la\nconstrucción de la plaza.'


@pytest.mark.parametrize('title', [DATE, 'Ordenanza N° 123 (02/03/2010)'])
@pytest.mark.parametrize('label', ['Art. 1º', 'Art.1°'])
def test_single_printed_display(title, label):
    s = ORDER.replace(DATE, title).replace('Art. 1º', label)
    p = read('l:ar-example', s)
    assert [(l, t) for k, l, t in p if k == 'provision'] == [(label, s[s.index('##'):])]


@pytest.mark.parametrize('s', [
    ORDER.replace(DATE, 'ORDENANZA Nº 1.234'), ORDER.replace('1.990', '1.99'),
    ORDER.replace('20/02', '32/02'), ORDER.replace('## ', ''), ORDER.replace('1º', '2º'),
    ORDER.replace('##', 'Vista la\n##'), ORDER.replace('Declárase', 'Conforme'),
    ORDER.replace('interés', 'interés «'), ORDER + '\nArt. 5º: Comuníquese.', ORDER[:-1],
    ORDER + '\nANEXO\nDeclárase de interés.', ORDER + '\n## Art. 1º:\nLo demás.',
    ORDER + '\nRESOLUCION H.C.\nPRIMERO: El objeto.', ORDER + '\n' + ORDER,
])
def test_not_a_standalone_order(s):
    assert not series.enacted(s.splitlines(), 0, 'ar')
