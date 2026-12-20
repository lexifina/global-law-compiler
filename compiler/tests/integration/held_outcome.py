"""Cross-check a court outcome against the independently enumerated trees."""


def reconcile(outcome, trees):
    """Publication, completeness and release eligibility are separate decisions."""
    fields = ['listed', 'emitted', 'held', 'error']
    counts = [outcome.get(k) for k in fields]
    if any(type(x) is not int or x < 0 for x in [*counts, trees]):
        return ('counters',)
    listed, emitted, held, errors = counts
    issues = []
    if listed != emitted + held + errors:
        issues.append('accounting')
    if trees != emitted:
        issues.append('trees')
    return tuple(issues)
