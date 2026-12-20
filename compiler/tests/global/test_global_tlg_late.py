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
                try:
                    a, b = probe(label, True, True)
                except IdentityError as e:
                    if 'resolver_lineage' not in str(e):
                        raise
                    continue
                self.assertEqual(a['provision_key'], b['provision_key'], b['basis'])
