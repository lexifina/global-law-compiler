"""Marked article echo, plain terminal articles, and a published correction."""
import pytest
from .test_adapter import all_pass, bundle, rec


def read(body):
    if 'ERRATA' not in body:
        body += '\n\nANEXO ÚNICO\n\n## Art. 1\n\nArt. 1º São atribuições do Comitê.'
    data = ('---\ntitle: Decreto\n---\n\n# Decreto\n\nDECRETA:\n\n' + body + '\n').encode()
    rows, _ = bundle([(rec('a', unit='s:br-test', line_shim='pt_md'), data)])
    all_pass(rows)
    for n in rows.rows('node'):
        _, a, z, *_ = n['segments'][0]
        if n['kind'] == 'provision' and 'Comitê.' in data[a:z].decode():
            assert data[a:z].decode().startswith('## Art. 1')
            return
        yield n['kind'], n.get('label_raw'), data[a:z].decode()


OPEN = '## Art. 1\n\nArt. 1º Fica aprovado o Regimento Interno.'
EFFECT = 'Art. 2° Este Decreto entra em vigor na data de sua publicação.'
REPEAL = 'Art. 3º Revogam-se as disposições em contrário.'
SIGN = 'Palácio do Campo das Princesas, em 09 de junho de 2005.\n\nGovernador do Estado'
BASE = '\n\n'.join([OPEN, EFFECT, REPEAL, SIGN])
PAIR = '## Art. 2\n\n' + EFFECT
CORRECTION = ('ERRATA\n\n(Publicada no Diário Oficial)\n\nNo artigo 2º do Decreto\n\n'
              'Onde se lê:\n\n' + PAIR + '\n\nLeia-se:\n\n' + PAIR.replace('na data', 'no dia'))


@pytest.mark.parametrize('two', [EFFECT, PAIR])
def test_plain_final_after_echo(two):
    rows = list(read(BASE.replace(EFFECT, two)))
    assert [(l, t) for k, l, t in rows if k == 'provision'] == [
        ('Art. 1', OPEN), ('Art. 2°' if two == EFFECT else 'Art. 2', two), ('Art. 3º', REPEAL)]
    assert ('furniture', None, SIGN) in rows


def test_continuous_approval_and_closing():
    second = 'Art. 2º O Regimento Interno consolida:\n\nI - Instruções.'
    rows = read(BASE.replace(EFFECT, second + '\n\n' + EFFECT.replace('2°', '3º')).replace('3º Rev', '4º Rev'))
    assert [l for k, l, t in rows if k == 'provision'] == ['Art. 1', 'Art. 2º', 'Art. 3º', 'Art. 4º']


def test_two_readings_in_published_correction_do_not_reenact():
    rows = list(read(BASE.replace(EFFECT, PAIR) + '\n\n' + CORRECTION))
    assert ('note', None, CORRECTION) in rows
    assert [l for k, l, t in rows if k == 'provision'].count('Art. 2') == 1
    assert ('furniture', None, SIGN) in rows


@pytest.mark.parametrize('bad', [BASE.replace('3º', '4º'), BASE.replace('1º', '2º'), BASE.replace(SIGN, ''),
                                 BASE.replace('Este Decreto', 'Este regulamento'), BASE.replace('º Fica', 'º “Fica'),
                                 BASE.replace('contrário.', 'contrário.”'), BASE.replace('Art. 2', '“Art. 2'),
                                 BASE.replace('Revogam-se', 'Leiam-se')])
def test_gaps_quotes_or_missing_witness(bad):
    assert [l for k, l, t in read(bad) if k == 'provision'] == ['Art. 1']


@pytest.mark.parametrize('title', ['Governador de Estado', 'Governador do Estado em exercício'])
def test_executing_office(title):
    assert ('provision', 'Art. 3º', REPEAL) in list(read(BASE.replace('Governador do Estado', title)))


def test_second_text_without_paired_notice_is_not_a_correction_note():
    rows = list(read(BASE.replace(EFFECT, PAIR) + '\n\n' + CORRECTION.replace('Leia-se:', 'Referência:')))
    assert not any(k == 'note' and t.startswith('ERRATA') for k, l, t in rows)
