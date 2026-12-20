"""Compare two complete collections of grounded boundaries within one scope.

Diagnostic only. Callers pin the acquisition set, revisions and classification
policy in scope. Each source names one acquired file version within that scope,
not a content digest shared by multiple paths. Check bounds against the source
before calling. Use half-open original byte ranges in both collections, not
normalised offsets. For whole-line indexes derive the same comparison range on
both sides; do not infer a range, kind or pairing from counts. If evidence is
incomplete (including counts-only inputs), report unavailable instead of passing
an empty subset. Preserve raw stats, missing inputs and validator results.

Labels identify evidence locally within each collection; they are not citations.
"""
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True, order=True)
class Anchor:
    label: str
    source: str
    start: int
    stop: int
    kind: str  # provision, preamble, signature, toc or annex


Pair = tuple[Anchor, Anchor]
Group = tuple[tuple[Anchor, ...], tuple[Anchor, ...]]


@dataclass(frozen=True)
class Comparison:
    scope: str
    raw_rows: int
    provisions: int  # provision nodes, including unmatched and ambiguous
    matched: tuple[Pair, ...]  # provision pairs only
    nonbody: tuple[Pair, ...]  # other exact pairs, with kinds intact
    missing: tuple[Anchor, ...]
    extra: tuple[Anchor, ...]
    ambiguous: tuple[Group, ...]  # one entry per non-unique comparison key


def reconcile(index_rows: Iterable[Anchor], nodes: Iterable[Anchor], scope: str) -> Comparison:
    """Pair by (source, start, stop, kind), only when unique on both sides."""
    if not isinstance(scope, str) or not scope.strip():
        raise ValueError('missing comparison scope')
    groups: dict[tuple[str, int, int, str], tuple[list[Anchor], list[Anchor]]] = {}
    raw_rows = provisions = 0
    for side, items in enumerate((index_rows, nodes)):
        labels: set[str] = set()
        for a in items:
            if not isinstance(a, Anchor):
                raise ValueError('expected an anchor')
            if any(not isinstance(s, str) or not s.strip() for s in (a.label, a.source)):
                raise ValueError('missing label or source')
            if a.label in labels:
                raise ValueError('duplicate label within one collection')
            labels.add(a.label)
            if a.kind not in ('provision', 'preamble', 'signature', 'toc', 'annex'):
                raise ValueError('unsupported boundary kind')
            if type(a.start) is not int or type(a.stop) is not int or not 0 <= a.start < a.stop:
                raise ValueError('expected a nonempty byte range')
            key = (a.source, a.start, a.stop, a.kind)
            groups.setdefault(key, ([], []))[side].append(a)
            if side == 0:
                raw_rows += 1
            elif a.kind == 'provision':
                provisions += 1

    matched, nonbody, missing, extra, ambiguous = [], [], [], [], []
    for key in sorted(groups):
        rows, hits = groups[key]
        if len(rows) > 1 or len(hits) > 1:
            ambiguous.append((tuple(sorted(rows)), tuple(sorted(hits))))
        elif not hits:
            missing.extend(rows)
        elif not rows:
            extra.extend(hits)
        else:
            pairs = matched if rows[0].kind == 'provision' else nonbody
            pairs.append((rows[0], hits[0]))
    return Comparison(scope, raw_rows, provisions, tuple(matched), tuple(nonbody),
                      tuple(missing), tuple(extra), tuple(ambiguous))
