"""Separate a datelined opening and the execution, even across line wraps."""
import pytest

from _lp_util import build, text, kind

LV = '2:lv-vestnesis-split'
BR = 's:br-sp'
SIGN = 'Ministru prezidents\nA.B'
DECREE = 'Artigo 4° - Este decreto entra em vigor na data de sua publicação.'
OFFICES = 'TITULAR DO CARGO\nSecretário de Estado\nTitular Adjunto'


def check(unit, key, body, sign, tail='', lead=''):
    src = '\n'.join(filter(None, [lead, body, sign, tail]))
    out = build({key: src.encode()}, 1, unit=unit)
    for k, want in [('provision', body), ('signature', sign), ('preamble', lead)]:
        assert [text(out, n) for n in kind(out, k)] == ([want] if want else [])
    if tail:
        assert [text(out, n) for n in kind(out, 'annex') + kind(out, 'carried')] == [tail]


@pytest.mark.parametrize('lead', [
    'Ministru kabineta rīkojums Nr. 5\nRīgā 1997.gada 6.maijā (prot. nr.24 4.§)\nPar līgumu',
    'Ministru prezidenta rīkojums Nr. 2\nRīgā\n1997.gada 6.maijā\nPar līguma\nizpildi',
    'Ministru\nkabineta rīkojums Nr. 7\nRīgā 1995. gada 7. jūnijā (prot. nr. 5,\n9.§)\nPar\nlīgumu',
    'Ministru kabineta noteikumi Nr. 3\n(prot. nr. 7, 3.§) Rīgā 1995. gada 7. jūnijā\nNolikums',
])
def test_open_order(lead):
    check(LV, 'text.md', 'Saskaņā ar likumu izdarīt grozījumus.', SIGN, lead=lead)


@pytest.mark.parametrize('sign', [SIGN, 'Ministru\nprezidents A.B',
    'Likums Saeimā pieņemts 1993. gada 21. oktobrī.\nValsts prezidents A.B',
    'Ministru prezidenta vietā —\nfinansu ministrs A.B',
    'Ekonomikas ministrs, Ministru prezidenta biedrs\nA.B',
    'Latvijas Republikas\nMinistru Padomes priekšsēdētājs A.B',
])
def test_wrapped_office(sign):
    check(LV, 'pt-003.md', '3. Noteikumi stājas spēkā.', sign, 'APSTIPRINĀTS\nar Ministru kabineta lēmumu')


@pytest.mark.parametrize('body', ['3. Ministru prezidents nosaka kārtību.',
    '3. Noteikumi.\nMinistru prezidents\nnosaka kārtību.'])
def test_office_is_subject(body):
    check(LV, 'pt-003.md', body, '')


@pytest.mark.parametrize('sign,tail', [(OFFICES, ''), (OFFICES, 'ANEXO I\nTabela'),
    (OFFICES, 'Retificação - DOE-SP Executivo\nTexto.'),
    ('PALÁCIO DO GOV�RNO, aos 5 de maio de 1960.\nSecretário', ''),
    ('Pal�cio do Gov�rno, aos 5 de maio de 1960.\nSecretário', '')])
def test_decree_tail(sign, tail):
    check(BR, 'art-0004.md', DECREE, sign, tail)


def test_list_not_executing():
    check(BR, 'art-0004.md', 'Artigo 4° - Autoridades:\n' + OFFICES, '')
