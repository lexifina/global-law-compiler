"""A delayed publisher mapping must not silently produce a second provision."""
import unittest
from compiler.ids.canon import hashed_key, IdentityError
from compiler.ids.crosswalk import Crosswalk
from compiler.ids.keys import pexpr_key
from compiler.ids.lineage import Lineage, event
from compiler.ids.registry import Registry
from compiler.ids.resolver import occurrence, resolve
from compiler.ids.tombstone import Tombstones


LABELS = ['art. 2 bis', '§ 2', 'المادة ٢', 'धारा २', '第二条', 'มาตรา ๒',
          'ст. 2', 'άρθρο δεύτερο', 'סעיף ב', 'አንቀጽ ፪']


def probe(label, partial, evidence):
    reg = Registry()
    work, v1, v2 = [reg.mint(k, 'first_seen', 'g1') for k in ('work', 'expression', 'expression')]
    cross, stones = Crosswalk(reg), Tombstones()
    anchor = ('art:1', 'A')
    old, new = ('art:2', label), ('art:3', label + ' B')

    def build(gen, version, items, edges=()):
        occ = [occurrence(hashed_key('node', [gen, i]), addr, pexpr_key(text))
               for i, (addr, text) in enumerate(items, 1)]
        rows = resolve(reg, cross, Lineage(edges), stones, gen, work, version, None, occ,
                       from_version=v1 if version == v2 else None)
        return {r['address']: r for r in rows}

    first = build('g1', v1, [anchor, old])
    if partial:
        build('g2', v2, [anchor])
    edges = [event(work, v1, v2, 'renumbered', [old[0]], [new[0]], '2024-01-02',
                   'publisher_marks', {'text': 'd'*64, 'start': 0, 'end': 1})] if evidence else []
    return first[old[0]], build('g3', v2, [anchor, new], edges)[new[0]]


class LateMapping(unittest.TestCase):
    def test_direct(self):
        for label in LABELS:
            with self.subTest(label=label):
                a, b = probe(label, False, True)
                self.assertEqual(a['provision_key'], b['provision_key'])
                self.assertNotEqual(a['pexpr'], b['pexpr'])

    def test_no_mapping(self):
        for label in LABELS:
            with self.subTest(label=label):
                a, b = probe(label, True, False)
                self.assertNotEqual(a['provision_key'], b['provision_key'])

    def test_partial(self):
        for label in LABELS:
            with self.subTest(label=label):
                a, b = probe(label, True, True)
                self.assertEqual(a['provision_key'], b['provision_key'], b['basis'])


class LateControls(unittest.TestCase):
    def setUp(self):
        self.reg = Registry()
        self.work, self.one, self.two = [self.reg.mint(k, 'first_seen', 'g1')
                                         for k in ('work', 'expression', 'expression')]
        self.cross, self.stones = Crosswalk(self.reg), Tombstones()
        self.first = self.build('g1', ['a', 'b', 'c'])

    def build(self, gen, addresses, relation=None, before=('b',), after=('d',)):
        edges = [] if not relation else [event(self.work, self.one, self.two, relation,
            before, after, '2024-01-02', 'publisher_marks', {'text': 'd'*64, 'start': 0, 'end': 1})]
        occs = [occurrence(hashed_key('node', [gen, i]), a, pexpr_key(a + str(i)))
                for i, a in enumerate(addresses)]
        rows = resolve(self.reg, self.cross, Lineage(edges), self.stones, gen, self.work,
                       self.one if gen == 'g1' else self.two, None, occs,
                       from_version=None if gen == 'g1' else self.one,
                       observed_at='2024-01-03T00:00:00Z')
        return {r['address']: r for r in rows if r['new_occurrence']}

    def test_precedence_and_repeat(self):
        self.build('g2', ['a'])
        rows = self.build('g3', ['a', 'b', 'd'], 'moved')
        self.assertEqual(rows['d']['basis'], 'lineage_moved')
        self.assertEqual(rows['d']['from_version'], self.one)
        self.assertNotEqual(rows['b']['provision_key'], self.first['b']['provision_key'])
        again = self.build('g4', ['a', 'b', 'd'], 'moved')
        self.assertEqual(again['d']['provision_key'], self.first['b']['provision_key'])

    def test_conflicting_prior(self):
        self.build('g2', ['a', 'd'])
        with self.assertRaisesRegex(IdentityError, 'resolver_lineage'):
            self.build('g3', ['a', 'd'], 'renumbered')

    def test_unresolved(self):
        self.build('g2', ['a'])
        original = self.reg.rows
        for args in [(['a', 'd', 'd'], 'moved'), (['a', 'd', 'e'], 'split', ['b'], ['d', 'e']),
                     (['a', 'd'], 'merged', ['b', 'c'], ['d'])]:
            with self.subTest(args=args), self.assertRaisesRegex(IdentityError, 'resolver_lineage'):
                self.build('g3', *args)
        self.assertEqual(original, self.reg.rows)

    def test_recorded_split(self):
        args = (['a', 'd', 'e'], 'split', ['b'], ['d', 'e'])
        rows = self.build('g2', *args)
        again = self.build('g3', *args)
        for addr in ['d', 'e']:
            self.assertEqual(rows[addr]['provision_key'], again[addr]['provision_key'])
