"""A text version's date and commencement are not interchangeable (Grandi et al.)."""
from compiler.frontends.ee_git import versions as v


def test_distinct_starts():
    tr = [('In-force', '1990-01-01'), ('Version-valid-from', '2020-02-29')]
    assert v.effective(tr)[0] == '2020-02-29'
    assert v.commencement(tr)[0] == '1990-01-01'


def test_invalid_specific_start_does_not_backdate_text():
    tr = [('In-force', '1990-01-01'), ('Version-valid-from', '2021-02-29')]
    assert v.bad_dates(tr)
    assert v.effective(tr)[0] is None


def test_conflicting_specific_starts_need_review():
    tr = [('Version-valid-from', '2021-02-28'), ('Version-valid-from', '2021-03-01')]
    for order in (tr, tr[::-1]):
        assert v.effective(order)[0] is None


def test_publication_evidence_union():
    # Two records for one publication: the later one supplies adoption evidence.
    def record(i, extra):
        return dict(sha=str(i)*40, subject='Act (RT I, 12.05.2020, 1)',
                    trailers=[('Published','2020-05-12 (RT I, 12.05.2020, 1)')] + extra,
                    files=[])
    records = [record(1, []), record(2, [('Adopted','2020-05-02')])]
    for order in (records, records[::-1]):
        events = v.build(order, {})['event']
        assert sorted((e['kind'],e['date']) for e in events) == [
            ('enacted','2020-05-02'), ('published','2020-05-12')]


def test_disputed_adoption_is_not_single_unqualified_fact():
    dates = {'2008-01-28', '2009-01-28'}
    records = [dict(sha=str(i)*40, subject='Act (RT I 2009, 11, 67)',
                    trailers=[('Adopted', d)], files=[])
               for i, d in enumerate(sorted(dates), 1)]
    for order in (records, records[::-1]):
        t = v.build(order, {})
        visible = {e['date'] for e in t['event'] if e['kind'] == 'enacted'}
        # Keep alternatives as claims, or quarantine the contested evidence.
        assert visible == dates or t['quarantine']
