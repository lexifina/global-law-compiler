"""Supply two co-authentic witnesses; publication need not be commencement.
Synthetic policy inputs only. Neither equal text nor the order of the languages
establishes priority, and announcement dates do not select an alias.
"""
import unittest
from compiler.ids import keys, crosswalk, registry, spans
from test_global_quote_owner import CASES


LANGS = [('Article', 'अनुच्छेद'), ('Article', 'Andininy'), ('條', 'Artigo'),
         ('المادة', 'Article'), ('section', 'άρθρο')]
EVENTS = [('2024-02-29', '2024-03-01'), ('2024-03-01', '2024-02-29')]


def exercise(t, scope, marker, languages, published, starts):
    reg = registry.Registry()
    cw = crosswalk.Crosswalk(reg)
    work = reg.mint('work', 'fixture', 1)
    versions = [reg.mint('expression', 'fixture', i) for i in (1, 2)]
    components = []
    for prefix in languages:
        words = f'{prefix} {marker}\n{published} / {starts}'
        data = words.encode()
        h = keys.text_key(data)
        a = len(prefix) + 1
        for token, pos in ((marker, a), (published, a + len(marker) + 1),
                           (starts, len(words) - len(starts))):
            lo, hi = spans.chars_to_bytes(data, pos, pos + len(token))
            t.assertEqual(spans.check_span((h, lo, hi), {h: data}), token.encode())
        components.append((h, 'fixture@1'))
    t.assertNotEqual(*components)
    ways = [keys.rendition_key(v, 'publisher_structured', c) for v in versions
            for c in (components, components[::-1], components[:1], components[1:])]
    t.assertEqual(len(set(ways)), 8)
    for prefix in languages:
        label = prefix + ' ' + marker
        cw.add_alias(crosswalk.alias(scope, scope, label, work,
                     {'scheme': 'fixture', 'value': prefix}, valid_from=starts))
        t.assertEqual(cw.lookup(scope, label, published)['targets'],
                      [] if published < starts else [work])
        t.assertEqual(cw.lookup(scope, label, starts)['targets'], [work])
        t.assertEqual(cw.lookup(scope + '_other', label, starts)['targets'], [])


class WitnessScope(unittest.TestCase):
    def test_scope(self):
        for family, marker in CASES.items():
            for pair in LANGS:
                for dates in EVENTS:
                    with self.subTest(family=family, pair=pair, events=dates):
                        exercise(self, 'fixture', marker, pair, *dates)
