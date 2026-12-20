"""Minimal pairs for evidence of effect, and a counterexample to greedy quote repair."""
import unittest
from tlg_expected import known
from compiler.ids import keys, spans
from test_global_head_witness import available


class Transfer(unittest.TestCase):
    def test_direction(self):
        # The object alone is not evidence of the legal operation.
        for speaker, target, verbs in [
            ('State law', 'municipal § 3', ('mentions', 'supersedes')),
            ('Federal law', 'state § 3', ('mentions', 'preempts')),
            ('Act', 'ECLI:XX:CC:2024:1', ('cites', 'codifies the rule in')),
            ('Act', 'Treaty article 2', ('refers to', 'incorporates')),
            ('J3', 'art. 3', ('de la directive', 'de la loi')),
            ('Code', 'section 4', ('as consolidated', 'is substituted for')),
            ('Court', 'A. v. B.', ('per curiam', 'dissent')),
            ('Court', '[…] v. […]', ('concurring', 'dissent')),
        ]:
            with self.subTest(speaker=speaker, target=target):
                digests = set()
                for verb in verbs:
                    text = f'{speaker} → {verb} → {target}'
                    digests.add(keys.pexpr_key(text))
                    raw = text.encode()
                    h = keys.text_key(raw)
                    for part in (verb, target):
                        i = text.index(part)
                        pos = spans.chars_to_bytes(raw, i, i + len(part))
                        self.assertEqual(spans.check_span((h, *pos), {h: raw}), part.encode())
                self.assertEqual(len(digests), 2)

    @unittest.skipUnless(available, 'requires multilingual frontend')
    @known("FLAG-40152")
    def test_unclosed_insertion(self):
        from compiler.frontends.multilang import labels
        # No outer closer anywhere. Do not swallow standalone commencement.
        text = 'Article 1er. Insérer : « 1° secteur « X ».\n\nArt. 2. Le présent arrêté entre en vigueur demain.'
        rows = labels.segment(text, 'fr')
        self.assertEqual([(r['key'], r['scope']) for r in rows], [('1', []), ('2', [])])
