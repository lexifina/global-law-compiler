"""Work-level resolution is weaker than a unique, versioned citation.

Pass canonical work IDs (or matched digests) and counts of their visible
source trees. A missing work in a partial cut does not prove it was never
held; multiple trees need edition review, not automatic rejection.
"""


def disposition(source, target, counts):
    if not target:
        return 'no target'
    trees = counts.get(target, 0)
    if not trees:
        return 'not visible'
    if source == target:
        return 'self' if trees == 1 else 'self multiple'
    return 'one tree' if trees == 1 else 'multiple trees'
