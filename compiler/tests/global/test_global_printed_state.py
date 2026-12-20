"""Do not infer ordinal, time predicate or editorial state from typography."""
import hashlib
import unittest

from compiler.frontends.jp_git.labels import point_key
from compiler.ids import keys
from test_global_adjacent_quotes import expected
from test_global_folio_digits import MARKERS
from tlg_expected import known


class PrintedState(unittest.TestCase):
    def test_status_contrasts(self):
        for group in (
            ('Vetado', 'Revogado'),
            ('Reserved', 'Deleted', 'Repealed', 'Omitted as spent'),
            ('بعد النشر بتسعين يوما', 'يوم النشر'),
            ('Annex deleted', 'Entry in Annex deleted'),
            ('١٩٨٩', '1989'),
        ):
            seen = set()
            for phrase in group:
                text = '3. ' + phrase
                data = text.encode()
                h = hashlib.sha256(data).hexdigest()
                words = keys.enacted_text({h: data}, [(h, 0, 3), (h, 3, len(data))])
                digest = keys.pexpr_key(words)
                self.assertEqual((words, digest), expected(text))
                seen.add(digest)
            self.assertEqual(len(seen), len(group))

    def test_native_points(self):
        for token in ('一', '１', '1'):
            self.assertEqual(point_key(token), '1')

    @known('FLAG-40236')
    def test_unrecognised_points(self):
        for token in MARKERS:
            with self.subTest(token=token):
                try:
                    key = point_key(token)
                except ValueError as exc:
                    if 'invalid literal for int()' not in str(exc):
                        raise
                    self.fail(str(exc))
                self.assertIsNone(key)
