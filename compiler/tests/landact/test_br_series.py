"""Portuguese article displays with a local enacting or serial witness."""
import pytest
from compiler.frontends.landact import series
from .test_ordinals import read


@pytest.mark.parametrize('middle,label', [
    ('Art. 9 – Nas dependências da sede aplica-se a regra.' + ' Texto.' * 33, 'Art. 9'),
    ('Art. 9º o Poder Executivo regulamentará os serviços.', 'Art. 9º')])
def test_body_between_printed_neighbours(middle, label):
    body = '\n\n'.join(['Lei de teste.', 'Art. 8º Aplica-se aos Estados.', middle,
                        'Art. 10. Esta Lei entra em vigor.'])
    rows = read('2:br-test', body)
    assert [(l, t) for k, l, t in rows if k == 'provision'][1] == (label, middle)


@pytest.mark.parametrize('verb,display,echo', [
    ('DECRETA:', 'Art.1', 'Art.1º Fica aprovada a alteração.'),
    ('A Câmara aprovou e eu sanciono e promulgo a seguinte Lei:', 'Art. 1',
     'Art. 1° Nos termos da planta aprovada.' + ' Texto.' * 165)])
def test_single_echo_after_authority(verb, display, echo):
    body = f'Lei de teste.\n{verb}\n\n## {display}\n{echo}'
    rows = read('l:br-test', body)
    assert [(l, t) for k, l, t in rows if k == 'provision'] == [(display, f'## {display}\n{echo}')]


DECREE = ('DECRETO Nº 32\nD E C R E T A\n\nArt. 1( Fica revogado o Decreto.\n'
          'Parágrafo único. Com efeitos imediatos.\n\nArt. 2( Este Decreto entra em vigor hoje.')


def test_damaged_ordinals_preserve_both_displays():
    rows = read('l:br-test', DECREE)
    assert [l for k, l, t in rows if k == 'provision'] == ['Art. 1(', 'Art. 2(']


def test_mixed_display_and_damaged_ordinal():
    rows = read('l:br-test', 'DECRETO Nº 12\nDECRETA:\n\n## Art. 1\nArt. 1º - Fica revogado o Decreto.\n\n'
                'Art. 2(- Este Decreto entra em vigor hoje.\n\nANEXO I\n\nTexto anexo.')
    assert [l for k, l, t in rows if k == 'provision'][:2] == ['Art. 1', 'Art. 2(']


@pytest.mark.parametrize('bad', [DECREE.replace('Art. 2(', 'Art. 3('), DECREE.replace('entra', 'não entra'),
                                 DECREE.replace('D E C R E T A', 'CITA'), DECREE + '\nArt. 3( Texto final.',
                                 'DECRETA:\n## Art.1\nArt.1º, inciso I, da Lei anterior.',
                                 'DECRETA:\n## Art.1\nArt.2º Fica autorizado.',
                                 'CITA:\n## Art. 1\nArt. 1° Fica instituído.'])
def test_require_complete_evidence(bad):
    assert not series.enacted(bad.splitlines(), 0, 'br')


@pytest.mark.parametrize('line', ['Art. 2º da Lei anterior.', 'Art. 2 – referência.',
                                  'Art. 2º o referido artigo.', 'Art. 3 – Outro artigo.'])
def test_no_unwitnessed_extension(line):
    lines = ['Art. 1º Primeiro.', '', line, '', 'Art. 3º Outro artigo.']
    chunks = [dict(a=0, b=3, path=['art:1'], context=[]), dict(a=4, b=5, path=['art:3'], context=[])]
    assert len(series.br_articles(lines, chunks)) == 2
