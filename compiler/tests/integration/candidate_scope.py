"""Count resolution hazards for a single *candidate* address, not a provision.

Each row is (unambiguous tuple fingerprint, expression, tree, local marker).
Use a local collision marker only in profiles where its declared scope is one
address within one tree. A cross-tree repeat can be a legitimate new version.
"""
from collections import Counter, defaultdict


def classify(rows):
    if not rows:
        raise ValueError('empty group')
    trees = Counter()
    folds = set()
    owners = defaultdict(set)
    expressions = Counter()
    unmarked = Counter()
    for fold, expr, tree, marked in rows:
        trees[tree] += 1
        if not marked:
            unmarked[tree] += 1
        folds.add(fold)
        owners[expr].add(tree)
        expressions[expr] += 1
    counts = Counter({
        'groups': 1, 'rows': len(rows), 'repeated': int(len(rows) > 1),
        'cross tree': int(len(trees) > 1), 'many e': int(len(owners) > 1),
        'pair repeated': sum(n > 1 for n in expressions.values()),
        'pair cross tree': sum(len(ts) > 1 for ts in owners.values()),
        'fold collision': int(len(folds) > 1),
    })
    for tree, n in trees.items():
        if n > 1:
            counts['local rows'] += n
            counts['missing local marker'] += unmarked[tree]
        else:
            counts['extra local marker'] += 1 - unmarked[tree]
            if len(trees) > 1:
                counts['cross only unmarked'] += unmarked[tree]
    return counts
