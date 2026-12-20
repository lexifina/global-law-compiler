"""Reconcile a pinned sample with stats and persisted trees in one-to-one lanes."""
from collections.abc import Iterable


def check_emissions(sample: Iterable[str], stats: Iterable[tuple[str, str | None]],
                    held: Iterable[str], trees: Iterable[str]) -> dict[str, str | None]:
    """Check unique IDs and exact partition; return input to tree bindings for replay.

    Supply input IDs from the original sample, (input ID, tree ID or None) per
    stats row, independently declared non-emits, and actual tree table IDs.
    No policy on whether a non-emit is justified. Does not prove node identity.
    """
    def unique(values, name):
        seen = set()
        for key in values:
            if type(key) is not str or not key or key in seen:
                raise ValueError(f'invalid or duplicate {name}')
            seen.add(key)
        return seen

    inputs = unique(sample, 'sample ID')
    if not inputs:
        raise ValueError('empty sample')
    bindings = dict.fromkeys(inputs, None)
    for source, tree in stats:
        if type(source) is not str or source not in inputs:
            raise ValueError('duplicate or foreign stats ID')
        inputs.remove(source)
        bindings[source] = tree
    if inputs:
        raise ValueError('missing stats rows')
    if unique(held, 'held ID') != {k for k, v in bindings.items() if v is None}:
        raise ValueError('non-emission ledger differs')
    emitted = unique((v for v in bindings.values() if v is not None), 'emitted tree ID')
    if emitted != unique(trees, 'persisted tree ID'):
        raise ValueError('tree inventory differs')
    return bindings
