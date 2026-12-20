"""Latin American Spanish land acts (FX1, 18 Dec 2026): a whole act whose first article is a markdown heading and
the next ones plain lines; the closing 'DADA EN SALA DE SESIONES' printed after a rule of dashes."""
from .test_ordinals import read


def kinds(unit, body):
    return [(k, l) for k, l, _ in read(unit, body) if k in ('preamble', 'provision', 'furniture')]


def test_mixed_heading_and_plain_articles():
    body = ('O R D E N A N Z A Nº 3050\n\n## Art.1º\n\n).- PROHIBESE la aplicación de cera a las aceras.\n\n'
            'Art 2º).- En el caso de infracción se aplicará una multa.\n\n'
            'Art 3º).- REGISTRESE, comuníquese al Departamento Ejecutivo.')
    assert [l for k, l in kinds('l:ar-example', body) if k == 'provision'] == ['Art.1º', 'Art 2º', 'Art 3º']


def test_mixed_count_must_continue():
    from compiler.frontends.landact import latam
    lines = ['O R D E N A N Z A', '## Art.1º', ').- PROHIBESE la cera.', 'Art 5º).- En el caso de infracción.']
    assert latam.mixed_whole(lines, 0, None) is None                  # 1 then 5: no count
    lines[3] = 'Art 2º).- En el caso de infracción.'
    assert [c['path'] for c in latam.mixed_whole(lines, 0, None)] == [['pre'], ['art:1'], ['art:2']]


def test_dashed_given_line_closes():
    body = ('ORDENANZA Nº 10798\n\n## Artículo 1:\nARTICULO 1°.- DESIGNAR con el nombre de Plaza Sevilla al espacio verde.\n\n'
            '## Artículo 2:\nARTICULO 2°.- COMUNÍQUESE, publíquese y dése al Registro Municipal.-\n\n'
            '------------------------ DADA EN SALA DE SESIONES DEL CONCEJO DELIBERANTE DE LA CIUDAD DE SALTA, A LOS '
            'VEINTIDÓS DÍAS DEL MES DE JUNIO DEL AÑO DOS MIL.\n\nLic. RODOLFO SIERRA\n\nSecretario Legislativo')
    rows = read('l:ar-example', body)
    last = [t for k, _, t in rows if k == 'provision'][-1]
    assert 'DADA EN' not in last
    assert any(k == 'furniture' and t.lstrip('-– ').startswith('DADA EN') for k, _, t in rows)
