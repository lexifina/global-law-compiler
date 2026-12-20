"""Resolve tree → issuer-local work → typed route separately per build shard.

Use exact routes as corroborating evidence only, not canonical identities.
"""


def _unique(items):
    by_key = {}
    for k, v in items:
        if k in by_key or not k or not isinstance(v, str) or not v.strip() or v.startswith('n:'):
            raise ValueError('missing or ambiguous route evidence')
        by_key[k] = v
    return by_key


def project(instruments, trees, rows):
    """Join (work, route), (tree, work) and (p,e,tree,projected work)."""
    routes = _unique(instruments)
    binding = _unique(trees)
    for p, e, t, work in rows:
        if work not in routes or binding.get(t) != work:
            raise ValueError('unbound or inconsistent work')
        yield p, e, routes[work]
