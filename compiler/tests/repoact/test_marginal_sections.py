"""A running number is not the target named in the marginal caption."""
from .test_shared_boundaries import _nodes


_BODY = '''No.PAB/Legis:V(1)/2026/101.
It is hereby enacted as follows: —
     1.
Short title, and      (1) This Act may be called the Amendment Act.
commencement.        (2) It shall come into force at once.
                                             1
     2.
Amendment of          In the Local Act in Section 3, —
Section 3 of Act I of
2010.                 
                     insert the word “new”.
     3.
Substitution of      In the said Act, for Section 5, the following shall be substituted: -
Section 5.
                 “5. Members of the board
                 (vi) one member
                                             2
                 (vi) another member”.
     4.
Insertion of new     In the said Act, after Section 5 insert:
Section 6.           “6. Meeting.”.
'''
_END = '''                                          SIGNED
                                          Secretary.
                                             3
No.PAB/Legis:V(1)/2026/101.
A copy is forwarded to the printer.
Copy for information to: -
1.   The Secretary
2.   The Department
'''


def test_balochistan_amendments():
    text = _BODY + _END
    rows, stats = _nodes(text, 's:pk-ba', lang='en')
    sections = [n for n, _ in rows if n['kind'] == 'provision']
    assert [n['label_raw'] for n in sections] == ['1.', '2.', '3.', '4.']
    assert stats['provisions'] == 4
    third = ''.join(text.encode()[a:b].decode() for _, a, b, _ in sections[2]['segments'])
    assert '“5.' in third and third.count('(vi)') == 2 and len(sections[2]['segments']) == 2
    assert rows[-2][0]['kind'] == 'furniture' and 'Secretary.' in rows[-2][1]
    assert rows[-1][0]['kind'] == 'note' and rows[-1][1].startswith('No.PAB/')


def test_marginal_evidence_required():
    for text in (_BODY, _BODY.replace('3.', '9.') + _END,
                 _BODY.replace('Substitution of', 'Other terms of') + _END):
        rows, _ = _nodes(text, 's:pk-ba', lang='en')
        assert not any(n['kind'] == 'note' and s.startswith('No.PAB/') for n, s in rows)
