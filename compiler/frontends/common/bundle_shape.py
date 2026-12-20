"""Optional diagnostic for authors targeting the simple baseline reader profile."""
from collections.abc import Mapping


def shape_issues(bundle: Mapping, manifests: Mapping | None = None) -> tuple[str, ...]:
    """Return suspect field names, optionally comparing supplied store path -> manifest.

    No I/O, adaptation, redraw, population, digest or evidence checks. Empty is
    not a gate. Other layouts need direct review, not a changed draw or pin.
    """
    def text(value):
        return type(value) is str and bool(value.strip())

    issues = []
    for key in ('branch', 'source_map'):
        if not text(bundle.get(key)):
            issues.append(key)
    for key in ('commit', 'identity', 'harness'):
        pin = bundle.get(key)
        if not text(pin) or len(pin) != 40 or set(pin) - set('0123456789abcdef'):
            issues.append(key)
    seed = bundle.get('seed')
    if type(seed) is not int and not text(seed):
        issues.append('seed')
    for key in ('eligible', 'sample', 'store'):
        rows = bundle.get(key)
        if (type(rows) is not list or not rows or not all(map(text, rows))
                or len(set(rows)) != len(rows)):
            issues.append(key)
    if manifests is not None and 'store' not in issues:
        if set(manifests) != set(bundle['store']):
            issues.append('stores')
        else:
            for path in bundle['store']:
                m = manifests[path]
                if not isinstance(m, Mapping) or m.get('commit') != bundle.get('commit'):
                    issues.append('commit:' + path)
                if isinstance(m, Mapping) and isinstance(m.get('pins'), Mapping):
                    if 'commit' in m['pins'] and m['pins']['commit'] != bundle.get('commit'):
                        issues.append('pins:' + path)
    return tuple(issues)
