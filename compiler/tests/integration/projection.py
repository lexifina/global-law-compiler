"""Cross-builder screening of a private, fixed-width-fingerprint projection.

Columns: tree ID; work, ordered texts, ordered sources, structure, labels,
content sequence and expression reference fingerprints; bytes, nodes,
provisions; rendition ID; normalised text and document URL fingerprints.
Missing fields use '-'. A hit is a candidate, not proof of a shared act.
Never collapse distinct provisions or editions on a text match alone.
"""
if __package__:
    from .whole import differences
else:
    from whole import differences


COLUMNS = {0: 'tree', 1: 'work', 2: 'text', 3: 'source', 11: 'rendition',
           12: 'normalized', 13: 'url'}


def screen(rows):
    owners = {i: {} for i in COLUMNS}
    hits = {i: set() for i in COLUMNS}
    for job, row in rows:
        for i in COLUMNS:
            k = row[i]
            if k != '-' and owners[i].setdefault(k, job) != job:
                hits[i].add(k)
    return hits


def compare(a, b):
    return differences([a[4], a[5], a[2], a[7]], [b[4], b[5], b[2], b[7]])


def owner_conflicts(rows):
    versions = {}
    for job, row in rows:
        work, ref = row[1], row[7]
        if '-' in (work, ref):
            continue
        first = versions.setdefault((job, ref), work)
        if first != work:
            yield job, ref, first, work


def scope_conflicts(rows):
    """Compare byte ends only with case-specific corroboration of common scope.

    Input: job, confirmed act, nonblank text digest, scoped article label,
    start, end. Identical boilerplate or empty normalized layers by themselves
    do not establish the act. Boundaries here describe the same span role.
    """
    seen = {}
    for row in rows:
        job, act, layer, article, start, end = row
        if any(x in (None, '', '-') for x in (act, layer, article)) or end <= start:
            continue
        matches = seen.setdefault((act, layer, article, start), [])
        for prev in matches:
            if prev[0] != job and prev[5] != end:
                yield prev, row
        matches.append(row)
