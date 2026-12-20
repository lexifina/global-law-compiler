"""Compare the pairs relied on by one conclusion with one current legal view."""
from .canon import IdentityError, is_key, ordered


def _pair(registry, pair):
    parts = ordered(pair, 'context_pair', 'a provision and its text expression')
    if len(parts) != 2 or not is_key(parts[1], 'pexpr'):
        raise IdentityError('context_pair', 'expected (provision, pexpr)')
    registry.require(parts[0], 'provision')
    return parts


def review_pairs(registry, subject, dependencies, current):
    """Return the original pairs needing review, subject first. Never rebind.

    dependencies is the full relied-on context, not every reference in the text.
    Both it and current are iterables of (provision, pexpr) pairs. Supply only
    current observations for the selected legal view, never historical sightings.
    Missing or conflicting observations require review, not a finding of repeal.
    No inference about undeclared dependencies or their storage is made here.
    """
    relied = {_pair(registry, subject): None}
    for pair in ordered(dependencies, 'context_pair', 'dependencies'):
        relied[_pair(registry, pair)] = None
    observed = {key: set() for key, _ in relied}
    for pair in current:
        key, expression = _pair(registry, pair)
        if key in observed:
            observed[key].add(expression)
    return tuple((key, expr) for key, expr in relied
                 if registry.is_retired(key) or observed[key] != {expr})
