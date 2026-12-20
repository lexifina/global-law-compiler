"""FLAG-20231: numbered authorities are not the issuing court's own stamp."""
import unittest
from hashlib import sha256
from importlib.util import find_spec

if find_spec('compiler.frontends.courts_repo') is None:
    raise unittest.SkipTest('requires courts_repo')
from compiler.frontends.courts_repo import extra


class Footnote(unittest.TestCase):
    def run_notes(self, body, expected):
        data = b'Neutral Citation: 2026:SHC:157\n\n' + body
        digest = sha256(data).hexdigest()
        refs = [dict(cited_as='case', span=[digest, *m.span()])
                for m in extra.NEUTRAL_B.finditer(data)]
        out = dict(_blobs={digest: data}, decision=[dict(decision_id='d')],
                   text=[dict(text_sha256=digest)], node=[], reference=refs)
        extra.amend(out, {})
        self.assertEqual([data[r['span'][1]:r['span'][2]] for r in refs], expected)

    def test_same_line(self):
        self.run_notes(b'13 (2022) 14 SCC 712.\n14 2026:SHC:13.\n\n'
                       b'15 (2019) 8 SCC 31.\n16 2026:KER:3645.\n17 (2026) 1 SCC 5.\n',
                       [b'2026:SHC:13', b'2026:KER:3645'])

    def test_split_line(self):
        self.run_notes(b'2\n (2005) 13 SCC 477\n3\n 2024:DHC:1676\n4\n (2004) 6 SCC 28\n',
                       [b'2024:DHC:1676'])

    def test_repeated_stamp(self):
        self.run_notes(b'Page 2 of 3 2026:SHC:157\n\n2026:SHC:157\n', [])
