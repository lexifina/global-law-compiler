"""Code publication history is outside the operative section."""
import pytest
from .test_shared_boundaries import _nodes


IC = '# IC 2-10-4.1-3. Title'
UT = '# Utah Code § 23A-2-104. Title'
MO = '# 101.203. Title'
CITY = '# 12.14.026 Title'
ACT = 'As added by P.L.45-2019, SEC.34.'
NOW = 'Amended by Chapter 5, 2023 General Session'
OLD = '[Pre-2007 Higher Education Recodification Citation: 23-13-12-1(b) part.]'


@pytest.mark.parametrize('state,title,tail', [
    ('s:us-in', IC, ACT),
    ('s:us-in', IC, OLD + '\n\n' + ACT),
    ('s:us-in', IC, 'Formerly: Acts 1967, c.123, s.4. As amended by P.L.3-1985, SEC.20.'),
    ('s:us-in', IC, 'As added by Acts 1981, P.L.13, SEC.3. Amended by Acts 1981, P.L.56, SEC.4; P.L.25-2021, SEC.1.'),
    ('s:us-ut', UT, NOW),
    ('s:us-ut', UT, 'Renumbered and Amended by Chapter 4, 2021 Special Session 1'),
    ('s:us-mo', MO, '\xad\xad--------\n\n(L. 1983 1st Ex. Sess. S.B. 6 § 5, A.L. 2012 H.B. 464)'),
    ('l:us-ca-local', CITY, '(Ords. 27265, 27266.)\n\n---'),
    ('l:us-wa-local', CITY, '(Ord. 123178 § 3, 2003.)'),
    ('l:us-ne-local', CITY, r'(Code 1980, $\S$ 13-159)'),
    ('l:us-tx-local', CITY, '(Ord. No. 2013-343, § 3(Exh. A), 4-24-2013)'),
    ('l:us-il-local', '# 2-10-140 Title', '(Added Coun. J. 9-14-21, p. 35949, Art. V, § 17)'),
])
def test_history_after_body(state, title, tail):
    body = ('Sec. 3. ' if title == IC else '') + 'The division shall publish the form.'
    rows, _ = _nodes(f'{title}\n\n{body}\n\n{tail}\n', state, lang='en')
    assert [(n['kind'], t) for n, t in rows[1:]] == [('provision', body), ('note', tail)]
    if title == IC:
        assert rows[1][0]['label_raw'] == 'Sec. 3.'


@pytest.mark.parametrize('state,title,tail', [
    ('s:us-in', IC, ACT + ' This section applies to all offices.'),
    ('s:us-in', IC, ACT + '\n(b) The board shall respond.'),
    ('s:us-in', IC, 'As added by the agency, figures are estimates.'),
    ('s:us-ut', UT, NOW + ', the following applies.'),
    ('s:us-mo', MO, '(L. 2005 H.B. 32)'),
    ('l:us-ca-local', CITY, '(Code of practice 2007 shall apply.)'),
    ('s:us-ut', UT, ACT), ('s:us-in', IC, NOW),
])
def test_not_a_final_register_entry(state, title, tail):
    rows, _ = _nodes(f'{title}\n\nThe office shall publish.\n\n{tail}\n', state, lang='en')
    assert not any(n['kind'] == 'note' for n, t in rows)


@pytest.mark.parametrize('title,tail', [
    ('# IC 2-10-4-3. Not in the Indiana Code 2026', 'This section is not printed in the Indiana Code 2026.'),
    ('# IC 2-10-4-3. Repealed', OLD + '\n\n' + ACT + ' Repealed by P.L.42-2022, SEC.16.'),
    ('# IC 2-10-4-3. Repealed', 'Formerly: Acts 1963(ss), c.42, s.3. Repealed by Acts 1980, P.L.23, SEC.15.'),
    (UT, 'Renumbered: not in the Utah Code in force on 2026-10-01.'),
])
def test_no_operative_text(title, tail):
    rows, _ = _nodes(f'{title}\n\n{tail}\n', 's:us-ut' if title == UT else 's:us-in', lang='en')
    assert [(n['kind'], t) for n, t in rows[1:]] == [('note', tail)]


@pytest.mark.parametrize('title,tail', [
    ('# IC 12-10-4-13. Expired', ACT + ' Expired 1-1-2022 by P.L.45-2019, SEC.34.'),
    ('# IC 12-10-4-13. Repealed', ACT + ' Expired 1-1-2022 by P.L.45-2019, SEC.34. Repealed by P.L.5-2023, SEC.1.'),
    ('# IC 36-4-8-5. Repealed', '[Pre-Local Government Recodification Citation: 5-8-6 part.]\n\n' + ACT + ' Repealed by Acts 1981, P.L.56, SEC.4.'),
])
def test_inactive_entries(title, tail):
    rows, _ = _nodes(f'{title}\n\n{tail}\n', 's:us-in', lang='en')
    assert [(n['kind'], t) for n, t in rows[1:]] == [('note', tail)]


@pytest.mark.parametrize('extra,split', [
    ('', True), ('\n\n(1971) The duty applies. A v. B, 111 S.W.2d 333.', True),
    ('\n\n(Source: RSMo 1959 § 122.010)\n\n*Word appears in original rolls.\n\nCROSS REFERENCE:\n\nNotice, 153.023', True),
    ('\n\n*Subsection 5 of section 122.010 does not exist.', True),
    ('\n\n(1) The department may issue a certificate.', False),
    ('\n\n# 100.2-124. Office', False),
    ('\n\nCROSS REFERENCE:\n\nSection 4. The office shall act.', False),
])
def test_missouri_annotated_history(extra, split):
    tail = '\xad\xad--------\n\n(RSMo 1939 § 14599, A.L. 2012 H.B. 464)' + extra
    rows, _ = _nodes('# 100.2-123. Title\n\nDuty to notify.\n\n' + tail + '\n', 's:us-mo', lang='en')
    assert [t for n, t in rows if n['kind'] == 'note'] == ([tail] if split else [])
