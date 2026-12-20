"""Interpret explicit court manifest profiles. Never infer success from publication."""
if __package__:
    from .held_outcome import reconcile
else:
    from held_outcome import reconcile


def check(manifest, trees):
    profiles = [k for k in ('per_tree', 'held', 'outcome') if k in manifest]
    if len(profiles) != 1:
        return ('profile',)
    profile, = profiles
    d = manifest[profile]
    if not isinstance(d, dict):
        return ('counters',)
    if profile == 'outcome':
        return reconcile(d, trees)
    if profile == 'per_tree':
        counts = [d.get('trees'), d.get('errors')]
    else:
        summary = manifest.get('trees')
        if not isinstance(summary, dict):
            return ('counters',)
        counts = [d.get(k) for k in ('attempted', 'emitted', 'no_revision',
                                     'parse_error', 'read_error')]
        counts.append(summary.get('emitted'))
    if any(type(x) is not int or x < 0 for x in [*counts, trees]):
        return ('counters',)
    if profile == 'per_tree':
        return () if counts[0] == trees + counts[1] else ('trees',)
    failed = []
    if counts[0] != sum(counts[1:-1]):
        failed.append('accounting')
    if counts[1] != counts[-1]:
        failed.append('summary')
    if counts[1] != trees:
        failed.append('trees')
    return tuple(failed)
