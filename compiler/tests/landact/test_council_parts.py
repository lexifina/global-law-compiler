"""Marked Parts of local by-laws with cited sections in explanatory notes."""
import pytest
from .test_approved_annex import tree


LAW = '''DISTRICT COUNCIL
BY-LAW MADE UNDER THE LOCAL GOVERNMENT ACT 1999
By-law No. 5 of 2015—Streets
A by-law to regulate use of streets.

## PART 1—PRELIMINARY

## 1. Title
This by-law may be cited as the Streets By-law.

## 2. Interpretation
In this by-law, street has the same meaning as in the Streets Act

## 1960.
Note:

## Section 14 of the Interpretation Act provides that words have
that meaning.

## PART 2—STREETS

## 3. Restrictions
3.1 A street must be clear.
Note:
Pursuant to Section 35, other conditions may be imposed.

3.2 Unless otherwise indicated, this applies to

8001

all streets and to

12 June 2015

roads.

## 4. Penalty
A fine not exceeding one unit

8002

may be imposed upon proof of the

12 June 2015

offence.
This by-law was duly made and passed at a meeting of the
District Council by an absolute majority.
Office, Chief Executive Officer'''


def test_notes_and_running_matter_interrupt_but_do_not_end_clause():
    rows = tree(LAW, 'l:au-example')
    assert len([n for n in rows if n['kind'] == 'division']) == 2
    clauses = [n for n in rows if n['kind'] == 'provision']
    assert [c['label_raw'] for c in clauses] == ['1.', '2.', '3.', '4.']
    assert clauses[1]['parent_key'] != clauses[2]['parent_key']
    assert [n['parent_key'] for n in rows if n['kind'] == 'note' and n['ext']['role'] == 'editorial'] == [
        clauses[1]['node_key'], clauses[2]['node_key']]
    assert len(clauses[2]['segments']) == 4
    assert len(clauses[3]['segments']) == 3
    assert sum(n['kind'] == 'furniture' and n['ext'].get('role') == 'folio' for n in rows) == 4
    assert rows[-1]['kind'] == 'furniture'


@pytest.mark.parametrize('old,new', [('## 4.', '## 5.'), ('## PART 2', '## PART 3'),
                                     ('BY-LAW MADE', 'SCHEDULE MADE'), ('This by-law was', 'The order was'),
                                     ('## 1960.', '## 5.'), ('## 3.', '## Section 3.'),
                                     ('3.2 Unless', '4.1 Unless'), ('Note:', 'Section:'),
                                     ('3.1 A street', 'SCHEDULE 1'), ('3.1 A street', '“3.1 A street')])
def test_unverified_display_or_interruption(old, new):
    from compiler.frontends.landact.ordinals import bylaw
    assert not bylaw(LAW.replace(old, new).splitlines(), 0)


def test_ordinary_numbers_and_text_are_not_running_matter():
    rows = tree(LAW.replace('8002', '9000').replace('12 June 2015', 'road is clear'), 'l:au-example')
    assert not any(n['kind'] == 'furniture' and n['ext'].get('role') == 'folio' for n in rows)
    assert len([n for n in rows if n['kind'] == 'note' and n['ext']['role'] == 'editorial']) == 2
