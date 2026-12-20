"""Resolve legacy link claims without collapsing versions or guessing targets."""
from collections import defaultdict


class LegacyEdges:
    def __init__(self):
        self.targets = defaultdict(set)

    def bind(self, alias, tree, node):
        if alias and tree and node:
            self.targets[alias].add((tree, node))

    def resolve(self, tree, alias):
        if isinstance(alias, str) and alias.startswith('n:'):
            return 'occurrence'
        targets = self.targets.get(alias)
        if not targets:
            return 'missing'
        count = sum(t == tree for t, _ in targets)
        if count:
            return 'local' if count == 1 else 'local ambiguous'
        return 'other' if len(targets) == 1 else 'ambiguous'


def conflicts(candidates):
    """Compare all (work, content key, text digest) candidates for an alias.

    Run after checking the candidate count. No conflicts does not imply
    uniqueness: equal readings may be distinct occurrences. Pass None for
    missing fields rather than hashing the absence of text.
    """
    names = ('work', 'content', 'text')
    seen = {k: set() for k in names}
    for row in candidates:
        for k, value in zip(names, row, strict=True):
            seen[k].add(value)
    if not seen['work']:
        return {'absent'}
    result = set()
    for name, values in seen.items():
        if None in values:
            result.add('unknown ' + name)
        if len(values - {None}) > 1:
            result.add(name)
    return result
