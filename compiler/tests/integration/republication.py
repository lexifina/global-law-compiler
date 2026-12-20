"""Compare observations of one job/generation/shard, not successive editions."""
from collections import Counter

if __package__:
    from .build_pins import observed_build
else:
    from build_pins import observed_build


def compare_cut(before, after, old, new):
    """Inputs: two manifests and two tree-id maps to ordered signatures.

    The caller must check for duplicate tree identifiers before indexing.
    Build differences and reused trees with different payloads are separate
    findings. Removed + added may be a rekey; alignment needs source evidence.
    """
    fields = ('structure', 'labels', 'content', 'version', 'work')
    diff = Counter()
    a, b = observed_build(before), observed_build(after)
    if a[0] != 'full' or b[0] != 'full':
        diff['unverified'] = 1
    if a != b:
        diff['build'] = 1
    if before.get('implementation') != after.get('implementation'):
        diff['implementation'] = 1
    diff['removed'] = len(old.keys() - new.keys())
    diff['added'] = len(new.keys() - old.keys())
    for key in old.keys() & new.keys():
        diff['shared'] += 1
        changes = [f for f, left, right in zip(fields, old[key], new[key], strict=True)
                   if left != right]
        if changes:
            diff['changed'] += 1
            diff.update(changes)
    return +diff


def prefix(old, new):
    """Classify byte history of newline-terminated append-only records.

    Neither the prefix relation nor hash equality authenticates a chain.
    Validate each journal separately before trusting bound identifiers.
    """
    if any(v and not v.endswith(b'\n') for v in (old, new)):
        return 'partial'
    if new == old:
        return 'same'
    if new.startswith(old):
        return 'append'
    if old.startswith(new):
        return 'rewind'
    return 'fork'
