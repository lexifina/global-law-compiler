"""Mixed heading levels must not mask a run of replacement sections (FLAG-10254)."""
import unittest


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


class ReplacementOwners(unittest.TestCase):
    def emit(self, cue):
        from compiler.tests.gazette.test_adapter import bundle, rec, all_pass
        text = ("# Record\n\n## Discussion\n\nSummary.\n\n## Impact\n\nStatement.\n\n"
                "PART 123--RULES\n\n    1. Section 123.2 is revised to read as follows:\n\n"
                "Sec. 123.2  Scope.\n\n    (a) Text.\n\n"
                f"    2. Section 123.3 is amended by revising\nparagraph (a) {cue}:\n\n"
                "Sec. 123.3  Terms.\n\n    (a) More text.\n\n[FR Doc. 00-1 Filed]\n").encode()
        b, _ = bundle([(rec("us", unit="2:us-fr"), text)])
        all_pass(b)
        return [(n, text[s:e]) for n in b.rows("node") for _, s, e, _ in n["segments"]]

    def test_owners(self):
        spans = self.emit("to read as follows")
        self.assertEqual([t for n, t in spans if n["kind"] == "quote"],
                         [b"Sec. 123.2  Scope.\n\n    (a) Text.", b"Sec. 123.3  Terms.\n\n    (a) More text."])
        self.assertTrue(any(t == b"PART 123--RULES" and n["kind"] == "heading" for n, t in spans))
        self.assertEqual(sum(n["kind"] == "provision" and b"is amended" in t for n, t in spans), 1)

    def test_not_a_run(self):
        self.assertFalse(any(n["kind"] == "quote" for n, t in self.emit("see also")))
