"""Chaptered witnesses with numbered lines, deletion leaders and nested schedules."""
import pytest
from .test_approved_annex import tree


DOTS = '. ' * 31 + '.'
ACT = f'''Supply Act 1982 (repealed 1.1.2000)
1982 c. 2
Part I
Grants
Conditions of payment.
1
1
The authority shall pay as follows—
a
in cash, or
b
by cheque.
2
{DOTS}
3
Payment may be deferred.
Time limits.
2
1
An application must be made in time.
{DOTS}
3
Part II
Interpretation
{DOTS}
5
Definitions.
6
1
In this Part the expressions below have the stated meanings.
SCHEDULES
SCHEDULE 1
Applications
Sections 1 and 2.
1
Applications shall be on the prescribed form.
2
1
The form shall be dated.
2
It must be signed.
3
An officer shall record the date of receipt.
SCHEDULE 2
Amendments
Sections 2 and 6.
PART I
Section substituted for section 4
Payments
4
1
Grants shall be paid.
PART II
Consequential amendments
In section 5 omit the word “initial”.
PART III{DOTS}
'''


def rows(text=ACT):
    return tree(text, '2:gb-uk-act-edition-witnesses-02')


def test_markers_before_numbers_not_subsection_deletions():
    nodes = rows()
    prov = [n for n in nodes if n['kind'] == 'provision' and n['ext']['path'][0].startswith('sec:')]
    assert [n['label_raw'] for n in prov] == ['1', '2', '3', '5', '6']
    assert [n['label_raw'] for n in prov if n.get('state_printed') == 'repealed_marker'] == ['3', '5']
    assert sum(n.get('ext', {}).get('role') == 'caption' for n in nodes) == 3


def test_numbered_schedule_and_nested_restarts():
    nodes = rows()
    first, second = [n for n in nodes if n['kind'] == 'annex']
    assert [n['label_raw'] for n in nodes if n['parent_key'] == first['node_key'] and n['kind'] == 'provision'] == [
        '1', '2', '3']
    parts = [n for n in nodes if n['kind'] == 'division' and n['parent_key'] == second['node_key']]
    assert [p['ext']['step'] for p in parts] == ['part:i', 'part:ii', 'part:iii']
    for part in parts:
        assert [n['kind'] for n in nodes if n['parent_key'] == part['node_key']] == ['heading', 'provision']
    assert nodes[-1]['state_printed'] == 'repealed_marker'


@pytest.mark.parametrize('before,after', [('Part II','Part III'), ('1982 c. 2','1983 c. 2'),
                                         ('SCHEDULE 2','SCHEDULE 3'), ('PART II\n','PART IV\n'),
                                         ('Definitions.\n6','Definitions.\n3'), ('3\nAn officer','4\nAn officer'),
                                         ('PART III'+DOTS,'PART III'), ('Grants\nConditions','Grants\n“Conditions')])
def test_not_a_complete_run(before, after):
    assert before in ACT
    assert not any(n['kind'] == 'division' for n in rows(ACT.replace(before, after)))


@pytest.mark.parametrize('before,after', [('Payment may be deferred.', 'They substitute “these words—'),
                                         ('2\n1\nThe form','1\n1\nThe form'),
                                         ('Definitions.\n6\n1\nIn this Part','Definitions.\n6\n1\n“Part III')])
def test_ambiguity_or_quoted_run(before, after):
    assert before in ACT
    assert not any(n['kind'] == 'division' for n in rows(ACT.replace(before, after)))
