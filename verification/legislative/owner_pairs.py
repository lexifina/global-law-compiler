"""Direct reader for two marks reviewed as requiring separate own pieces.

The caller supplies normalized text byte ranges in one actual reading position.
Use only after establishing from source that these two marks must not have a
common content owner (e.g. consecutive articles, provision and annex heading).
Never infer such a requirement for quotations or embedded material. This is
not a positive assessment of the owners' spans, parents or non-provision roles.
History and page furniture findings must be reported separately.
"""
from typing import NamedTuple

from series import Hit, trace


class Observation(NamedTuple):
    first: Hit
    second: Hit
    issue: str | None


def inspect_pair(ix, tree, tx, marks, operative, member=None):
    flags = tuple(operative)
    if len(flags) != 2 or not all(type(x) is bool for x in flags) or not any(flags):
        raise ValueError('need a pair including a reviewed provision')
    a, b = trace(ix, tree, tx, marks, member=member)
    if not a.key or not b.key:
        raise ValueError('no single owner for at least one complete mark')
    issue = None
    if a.key == b.key:
        issue = 'one owner'
    elif any(flag and row.kind != 'provision' for flag, row in zip(flags, (a,b))):
        issue = 'not provision'
    return Observation(a, b, issue)
