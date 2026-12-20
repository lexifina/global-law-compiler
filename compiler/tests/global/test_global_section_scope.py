"""Identical words do not select a work. A new section limits a title tail."""
import unittest
from tlg_expected import known

from compiler.ids import crosswalk, keys, lineage, registry, resolver, spans, tombstone
from test_global_j3_lookup import lookup, START
from test_global_printed_id import frontend
from test_global_quote_owner import CASES


class SectionScope(unittest.TestCase):
    def test_one_digest_many_pairs(self):
        for case, label in CASES.items():
            with self.subTest(case=case):
                self.replay(label)

    def replay(self, label):
        reg = registry.Registry()
        cw = crosswalk.Crosswalk(reg)
        lin, retired = lineage.Lineage(), tombstone.Tombstones()
        words = ('نص مشترك ' + label + ' 第十二条. ') * 6
        dates, expected = {}, {}
        for i, scope in enumerate(('first', 'second', 'union'), 1):
            work = reg.mint('work', 'fixture', 1)
            version = reg.mint('expression', 'fixture', 1)
            dates[work] = [(START, '2024-12-31', version)]
            for scheme in (scope, 'shared'):
                cw.add_alias(crosswalk.alias(scope, scheme, '17', work,
                             {'scheme': 'fixture', 'value': scope}, shared=scheme == 'shared'))
            prefix = '§' * i + label + '\n'
            raw = (prefix + words + '）').encode()
            h = keys.text_key(raw)
            a, b = spans.chars_to_bytes(raw, len(prefix), len(prefix + words))
            recovered = spans.check_span((h, a, b), {h: raw}).decode()
            self.assertEqual(recovered, words)
            src = keys.source_key(raw)
            rid = keys.rendition_key(version, 'publisher_structured', [(src, 'fixture@1')])
            tree = keys.tree_key(work, version, rid, dict.fromkeys(keys.BUILD_SPEC_FIELDS, src))
            nodes = [resolver.occurrence(keys.node_key(tree, [j]), 'article:' + k,
                     keys.pexpr_key(recovered), k) for j, k in enumerate((label, label + ' bis'), 1)]
            rows = resolver.resolve(reg, cw, lin, retired, 1, work, version, rid, nodes)
            for k in (label, label + ' bis'):
                p, = [r['provision_key'] for r in rows if r['address'] == 'article:' + k]
                self.assertIsNotNone(p)
                expected[scope, k] = (p, keys.pexpr_key(words))
        self.assertEqual(6, len(set(expected.values())))
        for (scope, k), pair in expected.items():
            self.assertEqual(pair, lookup(cw, dates, scope, '17', k, START))
            self.assertEqual('ambiguous', lookup(cw, dates, 'shared', '17', k, START))

    @known("FLAG-40199")
    def test_pl_section(self):
        extract = frontend('courts.families.jx').extract
        family = frontend('courts.families').family
        for court in ('pl-tk', 'pl-nsa'):
            for token, following in [('art. 39 ust. 3 ustawy o TK z 1997 r.',
                                      'Z tych względów Trybunał orzekł.'),
                                     ('art. 193 Konstytucji', 'p o s t a n a w i a: dalej')]:
                for sep in ('\n', ''):
                    with self.subTest(court=court, token=token, sep=sep):
                        text = 'X. ' * 48 + token + sep + following
                        result = extract(text, family(court))
                        self.assertEqual(len(result['nodes']), 2)
                        self.assertEqual([c['raw'] for c in result['citations']], [token])

    @known("FLAG-40200")
    def test_wrapped_owner(self):
        ad = frontend('courts.adapter')
        for court, marker, left, right in (
            ('br-tst', 'Ante o exposto, ', 'art. 71, § 1º, da', 'Lei n. 8.666/93'),
            ('fr-cass', 'Sur le moyen unique de cassation, ', 'articles 1581, 1498,', '1493 et 1494'),
            ('pt-tc', 'Fundamentação\n', 'artigos 342.º, 350.º,', '1251.º e 1260.º'),
            ('pt-tdc', 'Fundamentação\n', 'art.º65.º da', 'Lei n.º 1/2020'),
            ('hr-vsrh', 'X\n', 'čl. 131. st. 1. toč. 1.', 'KZH'),
        ):
            hard = court in ('pt-tc', 'pt-tdc', 'hr-vsrh')
            for sep in (' ', '\n\n' if hard else '\n'):
                with self.subTest(court=court, sep=sep):
                    lead = 'X. ' * 80 + '\n' + marker
                    token = left + sep + right
                    data = (lead + token + '.\nY').encode()
                    out = {}
                    meta = dict(decision_id='test', retrieved_at='2024-01-01T00:00:00Z')
                    ad.emit(out, court, meta, 'test.txt', data, ad.ident.Minter(), 'test')
                    extent = (len(lead.encode()), len((lead + token).encode()))
                    refs = [tuple(r['span'][1:]) for r in out.get('reference', [])]
                    self.assertIn(extent, refs)
