"""Mixed heading levels must not mask a run of replacement sections (FLAG-10254)."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec("compiler.frontends.gazette") is not None, "requires gazette frontend")
class AmendingText(unittest.TestCase):
    def check_run(self, headings):
        from compiler.frontends.gazette import adapter
        from glcv import keys
        unit = '2:us-fr-r1'
        row = dict(unit=unit, act='1998/1', path='1998/1.md', work='w:' + unit + '/1998/1',
                   expression='current', holding=unit, retrieved_from='file:/fixture/test.md',
                   release='fixture')
        text = '# Record\n\n' + ''.join(f'## Discussion {j}\n\nSummary.\n\n' for j in range(headings))
        text += 'PART 260--GUIDES\n\n'
        expected = set()
        for j, section in enumerate([2, 5, 6, 7, 8], 1):
            text += f'    {j}. Section 260.{section} is revised to read as follows:\n\n\n'
            expected.add(len(text.encode()))
            text += f'Sec. 260.{section}  Scope.\n\n    (a) Text.\n\n'
        out = {}
        adapter.emit(out, row, text.encode(), keys, 'test')
        starts = {s[1] for n in out['node'] for s in n['segments']}
        self.assertFalse(expected - starts, expected - starts)

    def test_plain(self):
        self.check_run(0)

    def test_markdown_discussion(self):
        self.check_run(15)

    def test_mixed_german_designations(self):
        from compiler.frontends.gazette import adapter
        from glcv import keys
        unit = '2:de-bgbl'
        row = dict(unit=unit, act='acts/1', path='acts/1.md', work='w:' + unit + '/acts/1',
                   expression='current', holding=unit, retrieved_from='file:/fixture/test.md',
                   release='fixture')
        for marker in ['§', 'Artikel']:
            for count in (1, 2):
                with self.subTest(marker=marker, count=count):
                    text = '# Gesetz\n\n' + ''.join(f'## Teil {j}\n\nText.\n\n' for j in range(count))
                    starts = set()
                    for i in range(1, 6):
                        starts.add(len(text.encode()))
                        text += f'{marker} {i}  Geltungsbereich.\n\n    (1) Text.\n\n'
                    out = {}
                    adapter.emit(out, row, text.encode(), keys, 'test')
                    actual = {s[1] for n in out['node'] for s in n['segments']}
                    self.assertFalse(starts - actual, starts - actual)
