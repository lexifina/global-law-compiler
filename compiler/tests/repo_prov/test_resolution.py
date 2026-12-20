"""The RESUELVE line of a one-member resolution is not the first point."""
import pytest

from compiler.frontends.repo_prov import embedded as em


FRONT = ('DIRECCIÓN GENERAL DE ADUANAS\nResolución 7-2013. San José.\n'
         'Considerando:\nI.—Que corresponde resolver el recurso.\n'
         'Por tanto,\nEL DIRECTOR GENERAL DE ADUANAS,\nRESUELVE:\n')
FILE = 'resoluciones/2013/7-2013-05-02/articulo-1.md'
BODY = 'I. Acoger la solicitud.\nII. Notificar la presente resolución.'


def split(text, unit='n:cr', **kw):
    A = text.encode()
    c = dict(dict(file=FILE, path=['art:1'], _members={'art:1': A}), **kw)
    ps = em.split_file(A, 0, len(A), 'provision', c, unit=unit) or []
    if ps:
        assert em._covers(A, 0, len(A), ps)
    return ps


@pytest.mark.parametrize('body,labels', [
    (BODY, ['I.', 'II.']),
    ('1º—Crear la clasificación.\n2º—Rige a partir de hoy.', ['1º', '2º']),
    ('1º-Crear la clasificación.', ['1º']),
    ('1. Acoger el recurso.', ['1.']),
    ('I.—Declarar sin lugar el recurso.', ['I.']),
    ('I. Fijar las tarifas:\nServicio | Tarifa\nGeneral | 75\nII. Notificar.', ['I.', 'II.']),
])
def test_points(body, labels):
    text = FRONT + body
    pre, act, *ps = split(text)
    assert pre['kind'] == 'preamble' and act['kind'] == 'enacting_words'
    assert text.encode()[act['s']:act['e']].strip() == b'RESUELVE:'
    assert [p['label'] for p in ps] == labels and ps[0]['orig']
    for i, p in enumerate(ps, 1):
        assert p['kind'] == 'provision'
        assert text.encode()[p['s']:p['e']].decode().startswith(p['label'])
        if i > 1:
            assert p['path'] == ['art:' + str(i)] and not p['count'] and p['point']


@pytest.mark.parametrize('kw', [dict(unit='n:pe'), dict(path=['art:2']), dict(file='act/articulo-1.md'),
                                dict(_members={'art:1': None}), dict(_members={'art:1': b'x', 'art:2': None}),
                                dict(label_raw='Artículo 1'), dict(context=[]), dict(join=True),
                                dict(form=True), dict(reserved=True), dict(contents=True)])
def test_context(kw):
    assert not any(p['kind'] == 'enacting_words' for p in split(FRONT+BODY, **kw))


@pytest.mark.parametrize('text', [
    FRONT.replace('Considerando:', 'Cita:') + BODY,
    FRONT.replace('EL DIRECTOR GENERAL DE ADUANAS,', 'El informe dice:') + BODY,
    FRONT + BODY.replace('II.', 'III.'), FRONT + BODY.replace('II.', '2.'),
    FRONT + BODY.replace('II.', 'I.'), FRONT + BODY.replace('I. ', 'II. ', 1),
    FRONT + BODY + '\nRESUELVE:\n' + BODY, FRONT + BODY + '\nANEXO I\nTexto',
    FRONT + '1.\n2. Rige hoy.', FRONT + 'Comuníquese.', FRONT + 'I.\n',
    '«\n' + FRONT + BODY + '»', FRONT.replace('Por tanto,', '«') + BODY + '»',
    FRONT + 'I. Sustituir el artículo por el siguiente:\n«\nII. Regla citada.\n»',
])
def test_incomplete_or_contested_frame(text):
    assert not any(p['kind'] == 'enacting_words' for p in split(text))


def test_terminal_formula_not_a_decision_point():
    ps = split(FRONT + BODY + '\nPUBLÍQUESE Y NOTIFÍQUESE.')
    assert [p['kind'] for p in ps] == ['preamble', 'enacting_words', 'provision', 'provision', 'signature']
    assert ps[-2]['point'] and not ps[-2]['count']
    assert not any(p['kind'] == 'signature' for p in split(FRONT + 'I. Publíquese.'))
