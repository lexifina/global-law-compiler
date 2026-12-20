"""A typeset display and the literal it introduces share one address."""
import pytest
from compiler.frontends.landact.designators import complete
from .test_ordinals import read


@pytest.mark.parametrize('cc,marker,echo', [
    ('br', 'Art.1', 'Art.1- Aprovar o texto.'),
    ('br', 'Art. 1', 'Art. 1°- Este Decreto entra em vigor.'),
    ('br', 'Art. 1', 'Art. 1. Esta Resolução entra em vigor.'),
    ('br', 'Art. 1', 'Art. 1 – Esta resolução entra em vigor.'),
    ('br', 'Artigo 1', 'Artigo 1\n\nº\n\n- Suspender a vigência.'),
    ('cz', 'Čl. 1', '\nČl. 1 \nZrušují se:\n1. Text.'),
    ('br', 'Art. 1', 'Art. 1º\n## Art. 1\nArt. 1º Fica reconhecido o direito.'),
])
def test_display_echo(cc, marker, echo):
    text = '## ' + marker + '\n' + echo
    rows = read('l:' + cc + '-example', 'Texto oficial.\n\n' + text)
    assert [(l, s) for k, l, s in rows if k == 'provision'] == [(marker, text)]


def test_branches_of_one_display():
    base = '## Art. 5\nArt. 5º O artigo passa a vigorar.'
    branch = '## Art. 5\nArt. 5º-A. Ficam revogados.'
    rows = read('l:br-example', 'Decreto.\n' + base + '\n' + branch)
    assert [(l, s) for k, l, s in rows if k == 'provision'] == [
        ('Art. 5', base), ('Art. 5º-A', branch)]


def art(a, b, ctx=None, num='5'):
    return dict(a=a, b=b, context=ctx or [], path=['art:' + num], label_raw='Art. ' + num)


@pytest.mark.parametrize('cc,left,right,nextc', [
    ('br', '## Art. 5\nArt. 5º Fica alterado:', '## Art. 5\nArt. 5º Redação.', art(2, 4)),
    ('br', '## Art. 5\nTexto.', 'Art. 5. Frase.', art(2, 3)),
    ('br', '## Art. 5', 'Art. 5. Frase.', art(1, 2, ['cap:2'])),
    ('br', '## Art. 5', 'Art. 6. Frase.', art(1, 2, num='6')),
    ('br', '## Art. 5', 'Art. 5-A. Frase.', art(1, 2)),
    ('br', '## Art. 5', 'Art. 5.1. Frase.', art(1, 2)),
    ('br', '## Art. 5', 'Art. 50. Frase.', art(1, 2)),
    ('fr', '## Art. 5', 'Art. 5. Texte.', art(1, 2)),
])
def test_no_join(cc, left, right, nextc):
    chunks = [art(0, nextc['a']), nextc]
    assert len(complete((left + '\n' + right).splitlines(), chunks, 'l:' + cc + '-x', None)) == 2


@pytest.mark.parametrize('second,num', [
    ('Art. 5º-A. Texto.', '5-A'), ('Art. 5º - A norma.', '5'),
    ('Art. 5º-A1. Texto.', '5'), ('Art. 6º-A. Texto.', '5'),
    ('Texto.\nArt. 5º-A. Texto.', '5')])
def test_branch_must_be_first_and_explicit(second, num):
    lines = ['## Art. 5'] + second.splitlines()
    assert complete(lines, [art(0, len(lines))], 'l:br-x', None)[0]['path'] == ['art:' + num]
