"""Fail closed on mixed pins, duplicated samples or empty operational checks."""
from collections import Counter


def evidence(receipt, native):
    for key in ('branch', 'commit', 'harness', 'identity'):
        if not receipt.get(key) or receipt[key] != native.get(key):
            raise ValueError(f'conflicting {key}')
    return True


def validate_pair(commit, manifests, draw, sources, stores):
    if len(manifests) != 2 or any(m['commit'] != commit for m in manifests):
        raise ValueError('manifest pin')
    if len(stores) != 2 or stores[0] is stores[1]:
        raise ValueError('require two builds')
    if not draw or len(set(draw)) != len(draw) or Counter(draw) != Counter(s['id'] for s in sources):
        raise ValueError('draw and source ids')
    expected = Counter(s['tree_id'] for s in sources)
    if len(expected) != len(draw) or None in expected:
        raise ValueError('distinct mapped trees')
    if any(Counter(t['tree_id'] for t in store) != expected for store in stores):
        raise ValueError('tree inventory differs')


def measure(row):
    if not 0 <= row['num'] <= row['den']:
        raise ValueError('invalid denominator')
    if not row['ok'] or row['num'] != row['den']:
        return 'fail'
    return 'pass' if row['den'] else 'unexercised'


def index_thresholds(previous, limitations):
    """Preserve names and thresholds, not prior results. Historical runs stay nested."""
    return {name: {'threshold': spec.get('threshold'), 'note': limitations[name], 'pass': False}
            for name, spec in previous.get('archival', previous)['checks'].items()
            if not name.startswith('sample_')}
