"""Terminal caption punctuation, unnumbered main clauses and editorial matter."""
import pytest
from compiler.tests.landact.test_division_tails import split, close_provision
from compiler.tests.landact.test_sparse import parse, paths


@pytest.mark.parametrize('tail', [
    'CAPITULO UNICO\nSIMBOLOGIA DE TRÁNSITO.',
    'CAPÍTULO II\n\nDISPOSIÇÕES GERAIS, TRANSITÓRIAS E FINAIS.',
    'Capítulo II\n\nProcedimiento de concesión.',
    'Capítulo III\nEjecución, justificación y pago.',
    'Capítulo IV\nSeguimiento, control y reintegro.',
])
def test_short_caption(tail):
    assert split('Artículo 1\nTexto.', tail) == ['head']


@pytest.mark.parametrize('tail', ['Capítulo III\nSe hace constar.', 'CHAPTER III\nThis is revoked.',
                                  'Capítulo I\nSe aplicará la ley.', 'CAPÍTULO III\nEm vigor.'])
def test_not_caption(tail):
    data = ('Art. 4\nTexto.\n' + tail).encode()
    assert close_provision(data, (0,len(data))) == ((0,len(data)), [])


def test_unnumbered_addenda():
    nodes = parse(['○定数条例', '定数は，36人とする。', '附　則', 'この条例は、公布の日から施行する。',
                   '附則(平成23年2月24日規則第4号)', 'この規則は、公布の日から施行する。'], 'ja')
    assert paths(nodes) == ['text']
    assert [x['ext']['path'] for x in nodes if x['kind'] == 'annex'] == [['sch:1'], ['sch:2']]


def test_no_addendum_in_contents():
    nodes = parse(['目次', '第一章　総則', '附則'], 'ja')
    assert not any(x['kind']=='annex' for x in nodes)


def test_own_editorial_matter():
    rows = parse(['## Section 1.', 'Rules.', '## Section 2.', 'Sewage charges.', 'Editorial Note:',
                  'The amount of the charge is shown in the schedule.'])
    assert any(x['kind']=='note' and x['ext'].get('role')=='editorial' for x in rows)
