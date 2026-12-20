"""A prior running head or a later appendix must not mask an interior boundary."""
import pytest
from compiler.tests.landact.test_division_tails import close_provision, split


CERT = ('Assinado por 1 pessoa: A\n'
        'Para verificar a validade das assinaturas, consulte o documento.')


@pytest.mark.parametrize('head', ['CAPÍTULO II\nDO CONTRATO', 'TÍTULO IV\nDA ESTRUTURA\n\nCAPÍTULO I\nDO ACORDO'])
def test_repeated_furniture_then_division(head):
    body = 'Art. 2. O contrato\n' + CERT + '\n12\ncontinua em vigor.'
    assert split(body, head) == ['head']


def test_new_division_then_certificate_and_masthead():
    assert split('Art. 1. Aplica-se.', 'CAPÍTULO II\nDO CONTRATO\nSeção I\nDo conteúdo\n\n'
                 + CERT + '\n\nESTADO DE SANTA CATARINA\nPREFEITURA MUNICIPAL\nEndereço\nFone/Fax') == ['head','trailing']


@pytest.mark.parametrize('label,announcement', [
    ('Art. 62. Fica em vigor.', 'São Miguel do Oeste –SC, 05 de dezembro de 2019.'),
    ('Art. 1. Texto.\nDisposición derradeira segunda. Entrada en vigor\nTexto.',
     'Santiago de Compostela, 8 de abril de 2019'),
])
def test_place_before_appendix(label, announcement):
    prefix, _, extra = label.partition('\n')
    more = extra+'\n' if extra else ''
    assert split(prefix, more+announcement+'\nSecretaría\n\nANEXO I\n'+('Datos\n'*19)+'Fin') == (
        (['disp'] if more else []) + ['trailing','annex'])


ID_CLOSING = ('Ditetapkan di       : Kota\npada tanggal  : 10 Januari 2023\nWALIKOTA\n\n'
              'Diundangkan di Kota\npada tanggal 10 Januari 2023\nSEKRETARIS DAERAH')


@pytest.mark.parametrize('prefix', ['LAMPIRAN :','LAMPIRAN I','LAMPIRAN'])
def test_promulgation_before_attachment(prefix):
    assert split('## Pasal 13\nPeraturan ini mulai berlaku.\nAgar setiap orang mengetahuinya.',
                 ID_CLOSING+'\n\n'+prefix+'\nJudul\n'+('Data\n'*20)+'Akhir') == ['trailing','annex']


@pytest.mark.parametrize('tail', [
    'Ditetapkan di kota.\nDibayar di tempat.', 'LAMPIRAN yang dimaksud dalam Pasal 2.',
    '“'+ID_CLOSING+'\nLAMPIRAN I\nDATA”', 'Assinado por 2 pessoas: A\nCAPÍTULO II da lei.',
    '“Texto.\n'+CERT+'\nCAPÍTULO III\nDO ACORDO”',
])
def test_uncorroborated_and_quoted_lines(tail):
    b = ('Art. 1. Texto.\n'+tail).encode()
    assert close_provision(b,(0,len(b))) == ((0,len(b)),[])
