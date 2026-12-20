"""Checks on the resolver's acquisition and identifier joins, not an issuer."""


def one_layer(direct, components, by_text):
    if len(components) != 1:
        return 'compound'
    routes = by_text.get(components[0])
    if not routes:
        return 'absent'
    if len(routes) > 1:
        return 'multiple'
    if not direct:
        return 'inherited'
    return 'same' if direct in routes else 'different'


def bindings(index, alias, target):
    """Return the first conflicting target; keys and targets must be scoped."""
    first = index.setdefault(alias, target)
    if first != target:
        return first


def bare_work(key):
    """Drop *only* the draft class tag to screen for parallel representations."""
    return key.split(':', 1)[1] if key.startswith(('w:', 'leg:')) else key
