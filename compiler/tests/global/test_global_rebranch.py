"""A delayed split or merger must not silently reuse or strand the old key."""
import unittest
from compiler.ids.canon import hashed_key, IdentityError
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.keys import pexpr_key
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones


LABELS = ('section 2', 'art. 2 bis', 'المادة ٢', 'rule II', 'artikel 2', 'Điều 2',
          'धारा २', '第二条', 'มาตรา ๒', 'ст. 2', 'άρθρο δεύτερο', 'סעיף ב', 'አንቀጽ ፪')


def replay(label, relation, partial, reuse):
    reg = Registry()
    work, a, b = [reg.mint(k, 'first_seen', 'g1') for k in ('work', 'expression', 'expression')]
    cross, stones = Crosswalk(reg), Tombstones()
    before = ['art:2']
    after = ['art:2' if reuse else 'art:4', 'art:5']
    if relation == 'merged':
        before, after = after, before
    change = event(work, a, b, relation, before, after, '2024-01-02', 'publisher_marks',
                   {'text': 'd'*64, 'start': 0, 'end': 1})

    def build(gen, version, addresses, events):
        occ = [occurrence(hashed_key('node', [gen, x]), x, pexpr_key(label + x))
               for x in ['art:1'] + addresses]
        rows = resolve(reg, cross, Lineage(events), stones, gen, work, version, None, occ,
                       from_version=a if version == b else None, observed_at='2024-01-03T00:00:00Z')
        return {r['address']: r['provision_key'] for r in rows
                if r['outcome'] not in ('missing', 'retired')}

    first = build('g1', a, before, [])
    second = build('g2', b, [] if partial else after, [] if partial else [change])
    try:
        third = build('g3', b, after, [change])
    except IdentityError as exc:
        if partial and 'resolver_lineage' in str(exc):
            return 'held'
        raise
    old, new = {first[k] for k in before}, {third[k] for k in after}
    if not all(reg.is_retired(k) and any(t['by'] == change['event_id'] for t in stones.of(k))
               for k in old):
        return 'unretired'
    if (None in new or old & new or len(new) != len(after) or
            not all(third[k] == v for k, v in second.items())):
        return 'unstable'
    return 'linked'


class Branching(unittest.TestCase):
    def check_mode(self, partial):
        for label in LABELS:
            for relation in ('split', 'merged'):
                for reuse in (False, True):
                    with self.subTest(label=label, relation=relation, reuse=reuse):
                        self.assertIn(replay(label, relation, partial, reuse),
                                      ('linked', 'held') if partial else ('linked',))

    def test_complete_step(self):
        self.check_mode(False)

    def test_late_step(self):
        self.check_mode(True)
