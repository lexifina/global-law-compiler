"""An inserted article can itself amend the same instrument."""
import unittest
from tlg_expected import known
from test_global_quote_owner import CASES
from test_global_printed_id import frontend


class Amendment(unittest.TestCase):
    def test_balanced(self):
        labels = frontend('multilang.labels')
        zone = ['art:1', 'quote:_1']
        for lang, start, sentence in (
            ('fr', 'Insérer', "Dans l'article 19 du même arrêté, supprimer le mot X."),
            ('nl', 'Invoegen', 'In artikel 19 van hetzelfde besluit wordt X geschrapt.'),
        ):
            for frame, token in CASES.items():
                with self.subTest(lang=lang, frame=frame):
                    text = (f'Art. 1. {start} : «\nArt. 2. {token}.\n'
                            f'Art. 3. {sentence} »\nArt. 3. X.')
                    rows = labels.segment(text, lang)
                    self.assertEqual([(r['key'], r['scope'], r['suffix']) for r in rows],
                                     [('1', [], 0), ('2', zone, 0), ('3', zone, 0), ('3', [], 0)])

    @known("FLAG-40179")
    def test_later_close(self):
        labels = frontend('multilang.labels')
        for lang, start, change in (
            ('fr', 'Insérer', "Dans l'article 19 du même arrêté, supprimer « X »."),
            ('nl', 'Invoegen', 'In artikel 19 van hetzelfde besluit wordt « X » geschrapt.'),
        ):
            for close in (False, True):
                with self.subTest(lang=lang, close=close):
                    text = (f'Art. 1. {start} : «\nArt. 2. X.\nArt. 3. {change}\n'
                            'Art. 4. Y.' + (' »' if close else '') + '\nArt. 5. Z.')
                    rows = labels.segment(text, lang)
                    self.assertEqual([(r['key'], bool(r['scope'])) for r in rows],
                                     [('1', False), ('2', True), ('3', close),
                                      ('4', close), ('5', False)])
