"""Execution and attached material, including whole-text and correction-only issues."""
import pytest

from _lp_util import build, kind, text

LV_CLOSE = 'Ministru prezidents A.B\nFinansu ministrs C.D'
BR_CLOSE = 'Palácio dos Bandeirantes, 28 de abril de 2012.\nSecretário de Estado'
BR_PUB = 'Publicada na Assessoria, aos 28 de abril de 2012.'
BR_BODY = 'Artigo 2.º - Esta lei entra em vigor nesta data.'


def _check(file, body, sign, tail='', unit='s:br-sp'):
    src = '\n'.join([body, sign, tail])
    out = build({file: src.encode()}, 1, unit=unit)
    assert [text(out, n) for n in kind(out, 'provision')] == [body]
    assert [text(out, n) for n in kind(out, 'signature')] == [sign]
    return out


def test_exec_whole_text():
    _check('text.md', 'Par grozījumu noteikumos.', LV_CLOSE, unit='2:lv-vestnesis-split')


@pytest.mark.parametrize('file,body,title', [
    ('text.md', 'Par grozījumu noteikumos.', 'Pielikums'),
    ('pt-003.md', '3. Noteikumi stājas spēkā.', 'Pielikums'),
    ('pt-004.md', '4. Noteikumi stājas spēkā.', 'LĪGUMS'),
])
def test_lv_attached(file, body, title):
    rest = title + '\nMinistru kabineta\n1996. gada noteikumiem Nr.16\n' + 'Saraksts\n' * 21
    out = _check(file, body, LV_CLOSE, rest, unit='2:lv-vestnesis-split')
    assert [text(out, n) for n in kind(out, 'annex')] == [rest.strip()]
    assert [text(out, n) for n in kind(out, 'heading')] == [title]


def test_long_ministry_block():
    _check('art-0002.md', BR_BODY, BR_CLOSE + '\n' + 'Secretário\n' * 17 + BR_PUB)


@pytest.mark.parametrize('title', ['ANEXO', 'Anexo'])
def test_printed_appendices(title):
    a = title + ' III\nQuadro de funções'
    b = title + ' IV\nQuadro de horários'
    out = _check('art-0002.md', BR_BODY, BR_CLOSE + '\n' + BR_PUB, a + '\n' + b)
    assert [text(out, n) for n in kind(out, 'annex')] == [a, b]


def test_published_then_memo():
    memo = 'São Paulo, 16 de julho de 1969.\nCC-ATL n. 112\nExposição de motivos.'
    out = _check('art-0002.md', BR_BODY, BR_CLOSE + '\n' + BR_PUB, memo)
    assert [text(out, n) for n in kind(out, 'carried')] == [memo]


def test_repeated_titles_of_corrections():
    title = 'LEI Nº 513, DE 26 DE NOVEMBRO DE 1974'
    a = title + '\nDá denominação.\nRetificação\nLeia-se: abril.'
    b = title + '\nDá denominação.\nRetificação\nLeia-se: maio.'
    out = _check('art-0002.md', BR_BODY, BR_CLOSE + '\n' + BR_PUB, a + '\n' + b)
    assert [text(out, n) for n in kind(out, 'carried')] == [a, b]
    assert [text(out, n) for n in kind(out, 'heading')] == [title, title]


def test_publication_reference_is_not_execution():
    body = BR_BODY + '\nPublicada a declaração a que se refere a\nLEI Nº 513, DE 1974.'
    out = build({'art-0002.md': body.encode()}, 1, unit='s:br-sp')
    assert not kind(out, 'carried') and not kind(out, 'signature')


def test_quoted_block_is_not_execution():
    body = BR_BODY + '\nModelo:\n“Texto\n' + BR_CLOSE + '\n' + BR_PUB + '\nANEXO I\nFim.”'
    out = build({'art-0002.md': body.encode()}, 1, unit='s:br-sp')
    assert [text(out, n) for n in kind(out, 'provision')] == [body]


def test_forward_ordinal_heading():
    title = '## SECCIÓN SETIMA\nDisposiciones'
    a = 'Artículo 1. Regla.'
    out = build({'art-001.md': (a + '\n' + title).encode()}, 1, unit='l:cr')
    assert [text(out, n) for n in kind(out, 'provision')] == [a]
    assert [text(out, n) for n in kind(out, 'heading')] == [title]
