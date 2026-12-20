"""Attached schedules with statutory references and decimal divisions."""
import pytest
from compiler.tests.landact.test_division_tails import split, close_provision
from compiler.tests.landact.test_sparse import parse, paths


@pytest.mark.parametrize('tail', [
    'Schedule 1\n[s. 2(1)]\n\nPrescribed Rate of Charge\nPart 1\nItem | Rate',
    '    ————\n\n    Schedule 1—Rules of operation\n    [Clause 5.1]\nPART 1—PRELIMINARY\n1.1 Interpretation',
])
def test_attached(tail):
    assert split('Section 4.\n(Repealed)', tail.lstrip()) == ['annex']


def test_embedded_reference():
    data = 'Section 4.\nThe amounts listed in\nSchedule 1\nare subject to review.'.encode()
    assert close_provision(data, (0, len(data))) == ((0,len(data)), [])


@pytest.mark.parametrize('part,want', [('4', ['sec:3.2', 'sec:4.1', 'sec:4.2']), ('5', ['sec:3.2', 'sec:4.2'])])
def test_decimal_part_first_section(part, want):
    rows = parse(['## Section 3.2 — Advisory', 'The recommendation.', 'PART '+part+'—TYPES OF MEMBERSHIP\n'
                  '4.1. Types of membership\nThere are three types of members.', '## Section 4.2 — Status', 'Conditions.'])
    assert paths(rows) == want


def test_execution_month():
    tail = 'Dado en Santiago de Cali, a los días del mes de de dos mil uno (2.001).'
    assert split('Artículo 4\nEntra en vigor.', tail) == ['trailing']
