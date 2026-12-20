"""Open division stack shared by streams of printed instruments."""
from collections.abc import Iterable, Mapping
from typing import Hashable


def surviving_depth(open_keys: Iterable[Hashable], anchor: Hashable | None,
                    parents: Mapping[Hashable, Hashable | None]) -> int:
    """Length of the still-open outer prefix containing the new anchor.

    Supply the current outer-to-inner division keys and child→parent keys.
    The anchor may be a newly inserted transitional sibling, a surviving
    parent of detached material, or None after a terminal signature. No
    mutation, no inference from repeated printed chapter designations.
    """
    ancestors = set()
    while anchor is not None and anchor not in ancestors:
        ancestors.add(anchor)
        anchor = parents.get(anchor)
    depth = 0
    for key in open_keys:
        if key not in ancestors:
            break
        depth += 1
    return depth
