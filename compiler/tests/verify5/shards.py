"""Report duplicate persisted tree/node keys across one entire generation.

Call once per build. Do not combine the two stores of a deterministic rerun.
A shard with sources but no trees still needs its own completeness check.
"""


def shadows(groups):
    seen = {}
    for shard, trees, nodes in groups:
        for table, keys in (('tree', trees), ('node', nodes)):
            for key in keys:
                if (table, key) in seen:
                    yield table, key, seen[table, key], shard
                else:
                    seen[table, key] = shard
