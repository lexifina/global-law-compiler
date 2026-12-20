"""Changes in absent required slots, one field per table row per job."""


def changes(before, after):
    """Require aligned producer inventories of (row count, missing count)."""
    if before.keys() != after.keys():
        raise ValueError('unobserved producer')
    out = {}
    for job, (rows, missing) in after.items():
        old_rows, old_missing = before[job]
        if not (0 <= missing <= rows and 0 <= old_missing <= old_rows):
            raise ValueError('invalid slot count')
        if missing == old_missing:
            continue
        if not rows:
            state = 'no rows'
        elif not missing:
            state = 'cleared'
        elif not old_rows:
            state = 'first exposure'
        elif not old_missing:
            state = 'new gap'
        else:
            state = 'continuing'
        out[job] = state, missing - old_missing
    return out
