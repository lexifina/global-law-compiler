"""FLAG-60150: numbered repeal list and schedule tables in a consolidated ordinance."""
from compiler.frontends.pdffam.adapter import build


BODY = ''.join(f'{i}.\nSection wording here.\n' for i in range(1, 6))


def layout(text):
    data = text.encode()
    root, _ = build(data, [(1, 0, len(data))])
    return [n.label for n in root.children if n.kind == 'provision'], [
        n.span()[0] for n in root.children if n.kind == 'annex']


def test_repeal_list():
    text = BODY + '''6.
Repeals and savings.---(1) The following enactments are hereby repealed:
1.
The First Act.
2.
The Second Act.
(2) Proceedings shall continue.
7.
Removal of difficulties.
'''
    assert layout(text)[0] == [f'{i}.' for i in range(1, 8)]


def test_schedule_table():
    first = 'SCHEDULE – I OF SECTIONS 2(46), 26(1)(f)\nNames of trees.\n'
    second = '[SCHEDULE-II,\n[see section 55(3)]\nLIST OF FEES\n1.\nS.No\n2.\nName of species.\n'
    assert layout(BODY + first + second) == ([f'{i}.' for i in range(1, 6)],
                                             [len(BODY), len((BODY + first).encode())])


def test_running_reference():
    assert not layout(BODY + '[SCHEDULE-II,\nas amended by this Act].\n')[1]


def test_second_fee_table_in_compilation():
    first = 'SCHEDULE – I OF SECTIONS 2(46), 26(1)(f)\nNames of trees.\n'
    second = 'SCHEDULE-II, OF SECTION 55(3).\nLIST OF FEES\n'
    assert layout(BODY + first + second)[1] == [len(BODY), len((BODY + first).encode())]
