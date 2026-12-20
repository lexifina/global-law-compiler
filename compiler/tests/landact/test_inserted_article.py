"""Only the same-number replacement inside an explicit amendment."""
import pytest
from .test_ordinals import read


A = '## Art. 1\nArt. 1º. Passa o art. 1º do Decreto 3.840, de 12 de julho de 2017, a ter a seguinte redação:'
B = '## Art. 1\nArt. 1º. Fica aprovado o Regimento.'
C = '## Art. 2\nArt. 2º. Este Decreto entra em vigor na data de sua publicação.'


def provisions(a=A, c=C):
    rows = read('l:br-example', 'DECRETA:\n\n' + '\n\n'.join([a, B, c]))
    return [(l, t) for k, l, t in rows if k == 'provision']


@pytest.mark.parametrize('a', [A, A.replace('art. 1º do Decreto', 'artigo 1º, do decreto'),
                               A.replace('Passa o', 'O').replace('a ter a', 'passa a vigorar com a')])
def test_replacement_stays_with_enacting_words(a):
    assert provisions(a) == [('Art. 1', a + '\n\n' + B), ('Art. 2', C)]


@pytest.mark.parametrize('a,c', [(A.replace('art. 1º', 'art. 4º'), C), (A.replace('redação:', 'redação.'), C),
                                 (A.replace('Decreto', 'Contrato'), C), (A, C.replace('2', '3')),
                                 (A, C + '\n\n' + C), (A.replace('Passa o', 'Cita o'), C),
                                 (A.replace('Passa o art. 1º', 'Passam os artigos 1º e 2º'), C)])
def test_wrong_target_ambiguous_successor_or_true_duplicate(a, c):
    assert [l for l, _ in provisions(a, c)].count('Art. 1') == 2


D = ('## Art. 1\nArt. 1º Fica alterado o inciso II do artigo 1º do Decreto n. 88/2020, '
     'passando a vigorar com a seguinte redação:')
E = ('## Art. 1\nArt. 1º Fica alterada a redação do artigo 1º da Lei 1.701/2017, '
     'que passa a ter a\nseguinte redação.')


@pytest.mark.parametrize('a', [D, E, D.replace('o inciso II do ', 'o ').replace(
    'do Decreto n.', 'da Lei Municipal n.º').replace('passando', 'que passa'),
    D.replace('alterado o inciso II do artigo', 'alterada a alínea ‘a’ do inciso I do art.').replace(
        'passando', 'a qual passa'),
    A.replace('Passa o', 'O').replace('Decreto ', 'Decreto n. ').replace('a ter a', 'passa a vigorar com a')])
def test_explicit_target(a):
    assert provisions(a) == [('Art. 1', a + '\n\n' + B), ('Art. 2', C)]


def article(text, n):
    return text.replace('Art. 1', f'Art. {n}').replace('artigo 1', f'artigo {n}')


@pytest.mark.parametrize('a', [D, E])
def test_consecutive_replacement_pairs(a):
    series = [article(a + '\n\n' + B, n) for n in (1, 2, 3)]
    end = C.replace('2', '4')
    assert provisions(a, '\n\n'.join(series[1:] + [end])) == [
        (f'Art. {n}', v) for n, v in enumerate(series + [end], 1)]


@pytest.mark.parametrize('a,b,c', [
    (D.replace('artigo 1º', 'artigo 2º'), B, C), (D.replace('88/2020', '88 e 89'), B, C),
    (D.replace('Decreto', 'contrato'), B, C), (D + '\nExcetua-se o inciso I.', B, C),
    (E.replace('ter a', 'ter a\n'), B, C), (E, B.replace('1º', '1ºA'), C),
    (D, B.replace('1º', '1º-A'), C), (D, B, article(D + '\n\n' + B, 2)),
    (D, B, article(D + '\n\n' + B, 2) + '\n\n' + C.replace('2', '4')),
    (D, B, B + '\n\n' + C), (D, B, C + '\n\n' + C)])
def test_uncertain_target_or_end(a, b, c):
    rows = read('l:br-example', 'DECRETA:\n\n' + '\n\n'.join([a, b, c]))
    assert sum(k == 'provision' and l.startswith('Art. 1') for k, l, _ in rows) >= 2


F = '## Art. 3\nArt. 3º Fica criado o artigo 2ºA no Decreto n. 88/2020, com a seguinte redação:'
G = '## Art. 2\nArt. 2ºA. Fica aprovado o Regimento.'
H = C.replace('2', '4')


def test_insertion_after_pairs():
    seq = [D + '\n\n' + B, article(D + '\n\n' + B, 2), F + '\n\n' + G, H]
    assert provisions(D, '\n\n'.join(seq[1:])) == [(f'Art. {n}', v) for n, v in enumerate(seq, 1)]


@pytest.mark.parametrize('f,g,h', [(F, G.replace('ºA', 'ºB'), H), (F.replace('ºA', 'º'), G, H),
                                   (F, G, H.replace('4', '5')), (F, G.replace('ºA', 'º'), H)])
def test_not_a_confirmed_insert(f, g, h):
    rows = read('l:br-example', 'DECRETA:\n\n' + '\n\n'.join([B, C, f, g, h]))
    assert sum(k == 'provision' for k, _, _ in rows) == 5
