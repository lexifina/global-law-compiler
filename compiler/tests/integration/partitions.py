"""Audit a projected union in provision order, retaining one provision at a time.

Rows: (p, e, canonical work, witness). Witnesses are comparable stable locators,
not part of the ownership key. Run only after checking expression hashes; this
is a lower bound that cannot see reuse at different slots of one work. Group
before resolving; a last-writer-wins index would hide the conflicts.
"""
from itertools import groupby
from operator import itemgetter


def conflicts(rows):
    """Yield (p, None or e, first owner, second owner) once per conflicting key."""
    previous = None
    for p, group in groupby(rows, itemgetter(0)):
        if previous is not None and previous >= p:
            raise ValueError("sort by provision before comparing partitions")
        previous = p
        groups = {None: {}}
        for _, e, work, witness in group:
            if not (p and e and work):
                raise ValueError("unbound citation or owner")
            for name in (None, e):
                owners = groups.setdefault(name, {})
                if work not in owners or witness < owners[work]:
                    owners[work] = witness
        for name in sorted(groups, key=lambda k: k or ""):
            if len(groups[name]) > 1:
                left, right = sorted(groups[name].items())[:2]
                yield p, name, left, right


def audit_candidates(rows):
    """Two functional dependencies within a work and a fixed mapping policy.

    Input: work, builder's explicit address candidate, assigned provision,
    witness. A candidate is not a label, text hash, or lineage-adjusted
    anchor. Report for review: a split or a join might be intentional.
    Compare across shards, not across distinct candidate schemes.
    """
    from collections import Counter
    counts, examples = Counter(), {}
    forward, reverse = {}, {}
    flagged = set()
    for w, candidate, p, witness in rows:
        counts['rows'] += 1
        if not (w and candidate and p):
            raise ValueError('incomplete binding')
        for table, source, target, mode in (
                (forward, candidate, p, 'split'), (reverse, p, candidate, 'joined')):
            key = w, source
            first = table.setdefault(key, (target, witness))
            if first[0] != target and (mode, key) not in flagged:
                flagged.add((mode, key))
                counts[mode] += 1
                examples.setdefault(mode, (key, first, (target, witness)))
    counts.update(candidates=len(forward), bindings=len(reverse))
    return counts, examples


def pair_scopes(across, within):
    """Exact pair overlap, not the sum of witnesses or of per-work counts.

    Across-work owners and within-work address candidates give different
    strengths of evidence. Preserve both counts as well as their union.
    Pass only pairs, not the provision-only results from conflicts().
    """
    def pairs(rows):
        result = set()
        for p, e in rows:
            if not p or not e:
                raise ValueError('expected a citation pair')
            result.add((p, e))
        return result

    a, b = pairs(across), pairs(within)
    return dict(across=len(a), within=len(b), both=len(a & b), union=len(a | b))
