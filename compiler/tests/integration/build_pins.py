"""Read explicit parser commit fields for a shard-by-shard inventory.

Group the observations by job and generation *before* counting builds.
A full token is syntax evidence, not proof of an available commit; never
collapse an abbreviation into a matching full token without resolution.
"""
import re


def observed_build(record):
    """Return the first explicit build hash, ignoring untyped/source pins."""
    for parent, field in ((None, 'commit'), ('pins', 'build_commit'),
                          ('pins', 'commit'), ('run_record', 'commit')):
        container = record.get(parent) if parent else record
        if not isinstance(container, dict):
            continue
        token = container.get(field)
        if isinstance(token, str) and re.fullmatch('[0-9a-fA-F]{7,40}', token):
            return ('full' if len(token) == 40 else 'short', token.lower())
    return 'unknown', ''
