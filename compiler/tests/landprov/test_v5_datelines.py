"""Terminal dateline variants and attached material from the 1d9cc738 review."""
import pytest

from _lp_util import build, kind, text


@pytest.mark.parametrize('sig', [
    '22 de agosto de 2023.', 'San José, 5 de mayo de 1999.',
    'San José, 14 de diciembre del 2023.\n<span style="font-family: </body>',
    'San José, 31 de enero del 2025.', '26 de febrero de 2026.',
])
def test_dateline(sig):
    a = 'Artículo 34.-Vigencia. Rige a partir de su publicación.'
    out = build({'articulo-34.md': (a + '\n' + sig).encode()}, 1, unit='l:cr')
    assert [text(out, n) for n in kind(out, 'provision')] == [a]
    assert text(out, kind(out, 'signature')[0]).startswith(sig.splitlines()[0])


@pytest.mark.parametrize('a', [
    'Rige desde el\n22 de agosto de 2023.', 'Fechas:\n22 de agosto de 2023.',
    'Fecha.\n25 de texto de 2026.', 'Rige.\nSan José, 1 de enero del 2025.\nSigue vigente.',
    'Modelo:\n“Rige.\nSan José, 1 de enero del 2025.”',
])
def test_date_reference(a):
    out = build({'articulo-34.md': ('Artículo 34.-' + a).encode()}, 1, unit='l:cr')
    assert not kind(out, 'signature')


@pytest.mark.parametrize('close', [
    'Palácio do Gov\ufffdrno do Estado de São Paulo, aos 23 de dezembro de 1952.',
    'Palácio dos\nBandeirantes, 18 de novembro de 1974.',
    'Palácio dos Bandeirantes 30 de dezembro de 1980.',
    'Palácio dos Bandeirantes, na data da assinatura digital.',
])
def test_palace_variants(close):
    a = 'Artigo 2.º - Esta lei entra em vigor nesta data.'
    sig = close + '\nSecretário\nPublicada na Assessoria.'
    title = 'LEI\nN. 947, DE 31 DE DEZEMBRO DE 1975'
    out = build({'art-0002.md': (a + '\n' + sig + '\n' + title + '\nRetificação\nLeia-se: abril.').encode()},
                1, unit='s:br-sp')
    assert [text(out, n) for n in kind(out, 'provision')] == [a]
    assert [text(out, n) for n in kind(out, 'signature')] == [sig]
    assert [text(out, n) for n in kind(out, 'heading')] == [title]


@pytest.mark.parametrize('anx', ['Anexos\nLEI N° 18.178, DE 16 DE JULHO DE 2025 - anexos.pdf',
                                 'ANEXOI\nTabela\nANEXO II\nQuadro'])
def test_digital_appendix(anx):
    a = 'Artigo 4.º - Esta lei entra em vigor nesta data.'
    sig = 'Palácio dos Bandeirantes, na data da assinatura digital.\nSecretário de Estado'
    corr = 'Retificação - DOE-SP Executivo\nCorreções.'
    out = build({'art-0004.md': ('\n'.join([a, sig, anx, corr])).encode()}, 1, unit='s:br-sp')
    assert [text(out, n) for n in kind(out, 'provision')] == [a]
    assert [text(out, n) for n in kind(out, 'signature')] == [sig]
    assert '\n'.join(text(out, n) for n in kind(out, 'annex')) == anx
    assert [text(out, n) for n in kind(out, 'carried')] == [corr]
