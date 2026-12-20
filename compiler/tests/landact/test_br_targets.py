"""A display being replaced may have a different number from its host."""
import pytest
from .test_ordinals import read


def provision(n, text):
    return f'## Art. {n}\nArt. {n}º ' + text


def articles(*pieces):
    rows = read('l:br-example', 'DECRETA:\n\n' + '\n\n'.join(pieces))
    return [t for k, _, t in rows if k == 'provision']


A = provision(1, '- Fica alterado o artigo 2º da Lei n° 77/19, de 22/10/2019, que passa a vigorar\n'
                 'com a seguinte redação a partir de 1º de janeiro de 2026:')
Q = provision(1, 'O art. 2º do Decreto nº 005 de 01.02.2019, passa a vigorar com a seguinte redação:')
V = provision(1, '- O artigo 2º da Lei Municipal nº 37, de 17 de março de 2018, '
                 'passa a vigorar com a seguinte redação:')
E = provision(2, 'O Município manterá o jardim.')
END = provision(2, 'Este Decreto entra em vigor na data de sua publicação.')


@pytest.mark.parametrize('cue', [A, Q, V, A.replace('Fica alterado o artigo', 'Fica alterado o caput do artigo'),
                                 V.replace('37, de', '37 de')])
def test_named_target(cue):
    assert articles(cue, E, END) == [cue + '\n\n' + E, END]


@pytest.mark.parametrize('marker,last', [('“' + '.'*80, '.'*80+'”'), ('(...)', '(...)'), ('...', '....')])
def test_surrounding_omission_marks(marker, last):
    before = Q + '\n\n' + marker
    after = E + '\n\n' + last
    assert articles(before, after, END) == [before+'\n\n'+after, END]


@pytest.mark.parametrize('a,e,z', [
    (A.replace('artigo 2', 'artigo 1'), E, END), (Q.replace('Decreto', 'Acordo'), E, END),
    (V.replace('artigo 2º', 'artigos 2º e 3º'), E, END), (A, E.replace('Art. 2º', 'Art. 1º'), END),
    (Q + '\n\n“......', E, END), (Q + '\n\n...', E, END), (A, E, END.replace('2', '3')),
    (A, E, END+'\n\n'+END), (V.replace('redação:', 'redação.'), E, END),
    (V.replace('redação:', 'redação: nos termos abaixo.'), E, END),
    (A, E, END.replace('Art. 2º', 'Art. 3º'))])
def test_target_or_return_not_certified(a, e, z):
    assert len(articles(a, e, z)) >= 3


@pytest.mark.parametrize('cue', [
    'Fica retificado o art. 1º do Decreto nº 89/2022 que passa a ter a seguinte redação:',
    'Fica alterado o Inciso II, do Art. 1º, da Lei 1.800, de 24 de março de 2014, passando a ter a seguinte redação:',
    'Fica alterado o § 2° do art. 1° do Decreto n° 112, de 3 de junho de 2010, que passa a vigorar com a seguinte redação:',
    'Fica alterada a alínea “c” do inciso II, do art. 1° do Decreto n° 18 de 1 de maio de 2017, que passa a vigorar com a seguinte redação:',
    'Fica alterado o cargo de Titular e Suplente do item V do artigo 1º do Decreto nº 91/2023, que passa a ter a seguinte redação:'])
def test_internal_changes(cue):
    a = provision(1, cue)
    e = provision(1, '...')
    assert articles(a, e, END) == [a+'\n\n'+e, END]


M = provision(1, '- O Decreto nº 32, de 19 de maio de 2022, passa a vigorar com a\n\nseguinte modificação:')
D = provision(1, '- ................................................\n\n## §1\n§1º - Fica aprovado o limite.')


def test_decree_and_ellipsis():
    assert articles(M, D, END) == [M+'\n\n'+D, END]


@pytest.mark.parametrize('m,d', [(M, D.replace('....', 'mais')), (M, D.split('## §')[0]),
                                 (M.replace('Decreto', 'Pedido'), D), (M, D.replace('1º - Fica', '3º - Fica'))])
def test_not_a_marked_decree_excerpt(m, d):
    assert len(articles(m, d, END)) >= 3


BARE = provision(1, 'Fica alterado o art. 1° Decreto n° 12, de 7 de maio de 2021, '
                    'que passa a vigorar com a seguinte redação:\n\n...')
ITEM = provision(1, 'Fica alterada a alínea “e” do inciso II do art. 1º do Decreto nº 12, '
                    'de 22 de janeiro de 2026, com a seguinte redação:')
PART = '## Art. 1\nArt. 1°......\n\nII – .........\n\n...............'


@pytest.mark.parametrize('cue,quote', [(BARE, provision(1, 'Novo texto.\n\n...')), (ITEM, PART)])
def test_elliptical(cue, quote):
    assert articles(cue, quote, END) == [cue+'\n\n'+quote, END]


@pytest.mark.parametrize('cue,quote', [(BARE.split('\n\n')[0], provision(1, 'Novo texto.')),
                                      (ITEM, PART.split('\n\n')[0]), (ITEM, PART.replace('II –', 'III –')),
                                      (ITEM.replace('inciso II', 'inciso I'), PART)])
def test_uncertain_ellipsis(cue, quote):
    assert len(articles(cue, quote, END)) == 3
