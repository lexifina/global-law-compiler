"""Evidence strength of a runner line relative to a numeric generation note.

Not a verifier of the underlying manifests, bytes, or completion assertion.
"""
import re

if __package__:
    from .build_pins import observed_build
else:
    from build_pins import observed_build


def _count(x):
    return type(x) is int and x >= 0


def bind(root, job, gen, note, row):
    """Never silently union staged, zeroed, and promoted observations."""
    path = row.get('store')
    prefix = f'{root}/{job}/gen{gen}'
    if (row.get('job') != job or row.get('gen') != gen or not _count(row.get('gen'))
            or path not in (prefix, prefix+'/')):
        return 'outside'
    name = str(note.get('promoted', ''))
    if (note.get('job', job) != job or note.get('gen', gen) != gen
            or (name.startswith('gen') and name != f'gen{gen}')):
        return 'note-conflict'
    if row.get('count_shards') == 0 or row.get('superseded'):
        return 'historical'
    _, a = observed_build(note)
    _, b = observed_build(row)
    if not (a and b):
        return 'unpinned'
    if not (a.startswith(b) or b.startswith(a)):
        return 'conflict'
    absent = False
    for k in ('shards', 'trees', 'provisions'):
        values = [note.get(k), row.get('shards_landed' if k == 'shards' else k)]
        if k == 'shards' and 'count_shards' in row:
            values.append(row['count_shards'])
        if not all(map(_count, values)):
            absent = True
        if len({v for v in values if _count(v)}) > 1:
            return 'counter-conflict'
    if absent:
        return 'incomplete'
    return 'matched' if len(a) == len(b) == 40 else 'prefix'


def overhang(names):
    """Reported visibility only; not a list for disposal."""
    return sorted({int(s[3:]) for s in names if re.fullmatch(r'gen[1-9][0-9]*', s)})[:-2]


def successor(older, newer, *, complete, decisions=False):
    """Check declared counts only; additionally guard court decision coverage."""
    keys = ['gen', 'provisions'] + (['trees'] if decisions else [])
    return (complete is True and bool(older.get('job')) and older['job'] == newer.get('job')
            and all(_count(d.get(k)) for d in (older, newer) for k in keys)
            and newer['gen'] > older['gen']
            and all(newer[k] >= older[k] for k in keys[1:]))
