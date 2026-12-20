"""A line boundary is not necessarily one LF byte; report original byte offsets."""
import hashlib
import unittest

from test_global_quote_extent import CASES, MARKERS, absorb
from tlg_expected import known


def observe(text, sep, marker):
    kind, line, cls = marker
    lead = sep.join((text + ' is the expression printed in the earlier version of the rule.',
                     'The amendment applies.', ''))
    data = (lead + line + sep + 'The claim fails.').encode()
    h = hashlib.sha256(data).hexdigest()
    row = dict(tree_id='tree', kind=kind, node_key='host', segments=[[h, 0, len(data)]])
    hits = absorb.scan_tree([row], {h: data}.get)
    return [(x.offset, x.conf) for x in hits if x.cls == cls], len(lead.encode())


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class LogicalLines(unittest.TestCase):
    def check(self, sep, boundary=True):
        for key, text in CASES.items():
            for mark in MARKERS:
                with self.subTest(context=key, sep=repr(sep), marker=mark[1]):
                    hits, start = observe(text, sep, mark)
                    self.assertEqual(hits, [(start, 'high')] if boundary else [])

    def test_controls(self):
        for sep in ('\n', '\r\n'):
            self.check(sep)
        for sep in (' ', '\u00a0'):
            self.check(sep, False)

    @known('FLAG-40255')
    def test_logical_separators(self):
        for sep in ('\r', '\x85', '\u2028', '\u2029'):
            self.check(sep)
