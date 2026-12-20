"""Printed list punctuation in Arabic decision text, with calendar controls."""
from tlogb_known import known_case
from hashlib import sha256
from importlib.util import find_spec
import unittest

_CASES = {
    'test_list_labels': ('frontends/courts_repo', 'FLAG-20267', [
        {'court': 'qa-repo-cassation', 'kind': 'note', 'first': '1-'},
        {'court': 'ae-repo-federal-supreme', 'kind': 'paragraph', 'first': '1-'},
        {'court': 'ae-repo-federal-supreme', 'kind': 'note', 'first': '1-'},
        {'court': 'qa-repo-qicdrc', 'kind': 'paragraph', 'first': '.25'},
        {'court': 'qa-repo-qicdrc', 'kind': 'paragraph', 'first': '.3'},
    ]),
}



@unittest.skipUnless(find_spec('compiler.frontends.courts_repo'), 'repository profile absent')
class VisualNumber(unittest.TestCase):
    def test_list_labels(self):
        from compiler.frontends.courts_repo.extra import amend
        for court, kind, labels, gap in (
            ('qa-repo-cassation', 'note', ['1-', '2-'], ' '),  # FLAG-20273
            ('ae-repo-federal-supreme', 'paragraph', ['1-', '2-'], ' '),
            ('ae-repo-federal-supreme', 'note', ['1-', '2-'], ' '),
            ('qa-repo-qicdrc', 'paragraph', ['.25', '.26', '.27'], ''),
            ('qa-repo-qicdrc', 'paragraph', ['.3', '.4', '.5'], ''),
        ):
            lines = [s + gap + 'كما ورد في النص.' for s in labels] + ['25-1-2018 تاريخ.']
            raw = ('\n'.join(lines) + '\n').encode()
            h = sha256(raw).hexdigest()
            nodes = []
            for line in lines:
                start = raw.index(line.encode())
                nodes.append(dict(kind=kind, segments=[[h, start, start + len(line.encode()), 'own']]))
            out = dict(node=nodes, _blobs={h: raw}, decision=[dict(decision_id=court+'/a', court_id=court)],
                       text=[dict(text_sha256=h)], reference=[])
            amend(out, {})
            with known_case(self, _CASES, court=court, kind=kind, first=labels[0]):
                self.assertIsNone(nodes[-1].get('label_raw'))
                self.assertEqual([n.get('label_raw') for n in nodes[:-1]], labels)
                self.assertTrue(all(n['label_source'] == 'text' for n in nodes[:-1]))
