"""Heuristic selection screen, not a prescription to include headings.

Supply the exact source interval before stripping the address, a *printed*
label or None, and the actual preimage. A candidate may be editorial or a
label-only heading. Those need explicit disposition, not automatic repair.
"""
if __package__:
    from .whole import normal
else:
    from whole import normal


def review(source, printed_label, preimage):
    selected = normal(preimage)
    issues = set() if selected else {'empty'}
    line = source.partition('\n')[0]
    if printed_label:
        if printed_label not in line:
            issues.add('missing label')
        else:
            line = line.partition(printed_label)[2].lstrip(' .:\t')
    title = normal(line)
    if any(c.isalpha() for c in title) and not selected.startswith(title):
        issues.add('dropped')
    return issues
