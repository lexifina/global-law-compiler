"""A foreign J3 supplies a namespace, local ID, printed path and applicable day.
Synthetic interval policy only: no inference from decision dates or calendar words.
"""
import unittest
from compiler.ids import crosswalk, keys, lineage, registry, resolver, tombstone
from test_global_quote_owner import CASES


START = '2024-01-01'
CHANGE = '2024-06-01'


def lookup(cw, versions, scheme, local, label, day):
    works = cw.lookup(scheme, local, day)
    if works['outcome'] != 'resolved':
        return works['outcome']
    work, = works['targets']
    active = [v for start, end, v in versions[work] if start <= day <= end]
    if len(active) != 1:
        return 'ambiguous' if active else 'missing'
    rows = cw.sightings(work, active[0])
    pairs = [(p, row['pexpr']) for p, row in rows.items() if row['label'] == label]
    return pairs[0] if len(pairs) == 1 else ('ambiguous' if pairs else 'missing')


class Foreign(unittest.TestCase):
    def test_scoped_pairs(self):
        for frame, prefix in CASES.items():
            with self.subTest(frame=frame):
                self.replay(prefix)

    def test_shared_across_levels(self):
        # Identical text, printed label and local number in six different works.
        # Scope must come from the citation, not the issuing court or level rank.
        authorities = ('treaty_L0', 'constitution_L1', 'act_L2',
                       'regulation_L3', 'state_L4', 'city_L5')
        for frame, prefix in CASES.items():
            with self.subTest(frame=frame):
                self.replay('17', authorities, prefix)

    def replay(self, prefix, authorities=('foreign_L2', 'union_L0'), label='12'):
        reg = registry.Registry()
        cw = crosswalk.Crosswalk(reg)
        lin, retired = lineage.Lineage(), tombstone.Tombstones()
        local = prefix + ' / 17'
        versions, expected = {}, {}
        for authority in authorities:
            work = reg.mint('work', 'test', 1)
            for scheme in ('common', authority):
                cw.add_alias(crosswalk.alias(authority, scheme, local, work,
                             {'scheme': 'fixture', 'value': authority},
                             valid_from=START, shared=(scheme == 'common')))
            versions[work] = []
            previous = None
            dates = [(START, '2024-05-31'), (CHANGE, '2024-12-31')]
            for gen, (start, end) in enumerate(dates, 1):
                version = reg.mint("expression", "test", gen)
                versions[work].append((start, end, version))
                h = keys.source_key((authority + version).encode())
                rid = keys.rendition_key(version, 'publisher_structured', [(h, 'synthetic@1')])
                tree = keys.tree_key(work, version, rid, dict.fromkeys(keys.BUILD_SPEC_FIELDS, h))
                labels = [label, '1.2'] if gen == 1 else ['1.2', label]
                text = {k: f'{authority} {k} {start}' for k in labels}
                text[label] = f"same enacted words {start}"  # incorporation without a shared identity
                nodes = [resolver.occurrence(keys.node_key(tree, [i]), 'article:' + k,
                         keys.pexpr_key(text[k]), k) for i, k in enumerate(labels, 1)]
                rows = resolver.resolve(reg, cw, lin, retired, gen, work, version, rid,
                                        nodes, from_version=previous)
                previous = version
                for k in labels:
                    p, = [r['provision_key'] for r in rows if r['address'] == 'article:' + k]
                    self.assertIsNotNone(p)
                    if gen == 2:
                        self.assertEqual(expected[authority, START, k][0], p)
                    expected[authority, start, k] = p, keys.pexpr_key(text[k])
        self.assertEqual(2 * len(authorities), len({p for p, _ in expected.values()}))
        self.assertEqual(4 * len(authorities), len(set(expected.values())))
        self.assertEqual(2 + 2 * len(authorities), len({e for _, e in expected.values()}))
        for day, v in [('2024-05-31', START), (CHANGE, CHANGE)]:
            for k in ('1.2', label):
                self.assertEqual('ambiguous', lookup(cw, versions, 'common', local, k, day))
                for scheme in authorities:
                    self.assertEqual(expected[scheme, v, k], lookup(cw, versions, scheme, local, k, day))
        for scheme in authorities:
            for day, k in [('2023-12-31', label), ('2025-01-01', label), (START, '1-2')]:
                self.assertEqual('missing', lookup(cw, versions, scheme, local, k, day))
