"""Operative words in the first unnumbered text, not a running reference within a provision."""
import pytest

from .test_verify3_fdb1c89 import _lay, _owner
from .test_signature_forms import _check

FR = ('## Annual observance, 2019\n\nOn that day we celebrate.\n\n'
      'NOW, THEREFORE, I, A. B., President of the United States of America, do hereby proclaim today a holiday.\n\n'
      'IN WITNESS WHEREOF, I have hereunto set my hand.\n')
SC = ('# Charleston County Ordinance No. 0123: Zoning\n\nAN ORDINANCE\n\n WHEREAS, the plan is ready; and\n\n'
      ' NOW, THEREFORE BE IT ORDAINED BY CHARLESTON COUNTY COUNCIL THAT THE PROPERTY\n'
      'is hereby rezoned.\n')
AR = ('LEY Número 001\n\nSANCIONAN CON FUERZA DE:\n\nLEY\n\nOBRAS\n\n'
      'ARTÍCULO PRIMERO. DECLÁRASE de interés.\n\nARTÍCULO SEGUNDO. COMUNÍQUESE al Poder Ejecutivo.\n')


@pytest.mark.parametrize('t', [FR, FR.replace('## Annual observance, 2019', '# Tariffs\n[Federal Register Volume 59]')
                          .replace('the United', 'the \n  United').replace('do hereby proclaim today a holiday.',
                          'acting under the authority\n  vested in me, do proclaim that:\n\n (1) This applies.')])
def test_federal_proclamation(t):
    _check(t, **{'On that day': 'pre', 'NOW, THEREFORE': 'body', 'IN WITNESS': 'furn:signature'})


@pytest.mark.parametrize('name', ['CHARLESTON', 'CHARL ESTON'])
def test_county_ordinance(name):
    _check(SC.replace('CHARLESTON', name), **{'WHEREAS': 'pre', 'NOW, THEREFORE': 'body', 'is hereby': 'body'})


@pytest.mark.parametrize('t', [AR, AR.replace('DE:', 'DE').replace('SEGUNDO.', 'SEGUNDO . FÍJASE.\nARTÍCULO TERCERO .')])
def test_corrientes_ordinals(t):
    _check(t, **{'SANCIONAN': 'pre', 'ARTÍCULO PRIMERO': 'art:1', 'ARTÍCULO SEGUNDO': 'art:2'})
    _, cs = _lay(t)
    for n, word in enumerate(['PRIMERO', 'SEGUNDO', 'TERCERO'], 1):
        if word in t:
            c, = (c for c in cs if c['path'] == ['art:' + str(n)])
            assert c['label_raw'] == 'ARTÍCULO ' + word + (' .' if word + ' .' in t else '.')


@pytest.mark.parametrize('t', [FR.replace('do hereby proclaim', 'address'), SC.replace('WHEREAS', 'Regarding'),
                               SC.replace('NOW,', '“NOW,'), AR.replace('SEGUNDO', 'TERCERO'),
                               FR.replace('NOW,', 'NOW, THEREFORE, I, A. B., another text.\nNOW,')])
def test_not_confirmed(t):
    _, cs = _lay(t)
    assert cs[0]['path'] == ['text']


def test_incorporated_after_sections():
    t = 'Section 1. Introduction\nOne.\nSection 2. Text\n' + FR
    lines, cs = _lay(t)
    assert _owner(lines, cs, 'NOW, THEREFORE')[0][1] == ['sec:2']
