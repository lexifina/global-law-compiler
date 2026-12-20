"""Scope bilateral findings to the entire published candidate projection.

This can show drift even where the number, issue types and first example
agree. It cannot detect a change to an unpublished member of a group.
"""
from hashlib import sha256


def fingerprint(rows):
    """Hash one basis of one ordered branch pair, ignoring row order."""
    digest = sha256()
    last = None
    for group, evidence in sorted(rows):
        if not group or group == last or not evidence:
            raise ValueError('expected one nonempty observation per group')
        last = group
        for value in (group.encode('utf-8'), evidence):
            digest.update(len(value).to_bytes(8, 'big'))
            digest.update(value)
    if last is None:
        raise ValueError('no observed groups')
    return digest.digest()


def coverage(pair, observed, findings):
    """Return owners lacking a matching open finding; pair order is material.

    observed is a basis -> fingerprint mapping. For each active finding
    pass the owner, exact pair and that same map from its evidence cut.
    """
    owners = set(pair.split('+'))
    if pair.count('+') != 1 or len(owners) != 2 or '' in owners or not observed:
        raise ValueError('expected two different branches and a projection')
    return owners - {branch for branch, key, witness in findings
                     if key == pair and observed == witness}
