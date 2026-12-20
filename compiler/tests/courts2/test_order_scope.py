"""Separate the order under review from the deciding panel's own order."""
import pytest
from compiler.frontends.courts2 import common, rules_br_tst as br


def parse(lines, units=None):
    data = '\n\n'.join(lines).encode()
    us, meta = common.segment(data, br, {'court_id': 'br-tst'})
    assert [data[u[0]:u[1]].decode() for u in us] == (units or lines)
    return meta['labels']


VOTE = ['V O T O', 'Decisão agravada:']
ORDER = ['III - DISPOSITIVO', 'Ante o exposto, nego seguimento.']
END = ['ISTO POSTO', 'ACORDAM os julgadores.']
FINAL = [('operative_part', 'heading'), ('operative_part', 'paragraph')]


@pytest.mark.parametrize('line', ['Não assiste razão ao agravante.', 'A parte agravante insiste.',
                                  'Na minuta de agravo, a parte busca reforma.', 'Sem razão.',
                                  'Reproduzo o trecho do acórdão.'])
@pytest.mark.parametrize('length', [1, 6])
def test_no_closing_quote_required(line, length):
    body = VOTE + ORDER + [line] * length + END
    labels = parse(body)
    assert labels[-2:] == FINAL
    # The order under discussion belongs to the reasons, not the final panel.
    assert labels[2:4] == [('reasoning', 'heading'), ('reasoning', 'paragraph')]
    assert labels[4:-2] == [('reasoning', 'paragraph')] * length


@pytest.mark.parametrize('order', [ORDER, ['DISPOSITIVO', 'Julgo.'],
                                    ['III – DISPOSITIVO', 'Diante do exposto,', 'NEGO PROVIMENTO', 'ao agravo.']])
def test_own_order_flows_into_panel(order):
    # FX10 (V13 BR class): "Diante do exposto," / "NEGO PROVIMENTO" / "ao agravo." is one sentence the held text
    # breaks: one unit
    units = VOTE + order[:1] + ['\n\n'.join(order[1:])] + END if order[-1] == 'ao agravo.' else None
    labels = parse(VOTE + order + END, units)
    n = 1 if units else len(order) - 1
    assert labels[2:] == [('operative_part', 'heading')] + [('operative_part', 'paragraph')] * n + FINAL


def test_order_without_panel():
    assert parse(VOTE + ORDER)[-2:] == FINAL


def test_earlier_post_and_panel_in_quote():
    labels = parse(VOTE + END + ['Examino o recurso.'] + END)
    assert labels[2:-2] == [('reasoning', 'paragraph')] * 3
    assert labels[-2:] == FINAL


@pytest.mark.parametrize('plural', [False, True])
def test_structured_abstract(plural):
    heads = ['I. CASO EM EXAME', 'II. QUESTÕES EM DISCUSSÃO' if plural else 'II. QUESTÃO EM DISCUSSÃO',
             'III. RAZÕES DE DECIDIR', 'IV. DISPOSITIVO E TESE' if plural else 'IV. DISPOSITIVO']
    lines = [t for j, h in enumerate(heads, 1) for t in (h, f'{j}. Descrição.')]
    labels = parse(lines + ['Vistos, relatados os autos.'] + VOTE + END)
    assert labels[:8] == [('header', 'heading'), ('header', 'note')] * 4
    assert labels[-2:] == FINAL
