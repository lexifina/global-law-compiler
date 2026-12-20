"""FLAG-20295–6: native literal evidence is not proof of a heading or a clean tail."""
import hashlib
from importlib.util import find_spec
import json
import unittest
import pytest

if find_spec('compiler.frontends.taxast') is None:
    raise unittest.SkipTest('requires taxast checkout')

from compiler.frontends.taxast import importer


class NativeEvidence(unittest.TestCase):
    def rows(self, cc, num, title, text):
        raw = text.encode()
        source = dict(parser='p_generic' if cc in ('WS', 'IN', 'BT') else 'p_single', file='sample.txt', bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
        node = dict(id=f'{cc}/A/{num}', kind='section', parent=None, num=num, title=title,
                    text=text, text_sha1=importer.sha1_rule(text), span=dict(start=0, end=len(raw)),
                    repealed=False, in_force_from=None, amended_by=[], refs=[])
        doc = dict(format='taxast/1', cc=cc, act='A', title='A', lang='ja' if cc == 'JP' else 'en',
                   source=source, versions=[], nodes=[node], stats={})
        rows = importer.import_tree(json.dumps(doc).encode(), cc.lower() + '/a.json',
                                    '20261216b', raw)['nodes']
        return rows

    def reject(self, cc, num, title, text):
        rows = self.rows(cc, num, title, text)
        self.assertTrue(any(r['kind'] == 'provision' for r in rows))
        self.assertFalse(any(r['kind'] == 'heading' and r['quality'] == 'ok' for r in rows))

    def test_continuation(self):
        self.reject('BT', '71', 'to the Department before removal',
                    '71. Written notice shall be given to the Department before removal of goods.')

    def test_table(self):
        self.reject('IN', '2', 'in column C.', '2. Person specified against No. 3 ₹ 50. ₹ 100. in column C.')

    def test_subsection(self):
        self.reject('WS', '1', '(1) This Act may be cited as the Test Act.',
                    '1. Short title: (1) This Act may be cited as the Test Act. (2) It commences today.')

    def tail(self, text):
        rows = self.rows('US', '1', 'Fee', '§1. Fee. A fee is payable. ' + text)
        provision, = [r for r in rows if r['kind'] == 'provision']
        self.assertNotEqual('ok', provision['quality'])

    def test_navigation(self):
        self.tail('Open Data Help Click to return on the top page Alert Okay')

    def test_adjacent_and_chrome(self):
        self.tail('Next §2. Bonds. Articles 0.06254506111145 Bill Status database . Scroll Up')

    def test_valid(self):
        rows = self.rows('US', '1', 'Fee', '§1. Fee. A fee is payable.')
        self.assertEqual(['heading', 'provision'], sorted(r['kind'] for r in rows
                         if r['quality'] == 'ok' and r['kind'] in ('heading', 'provision')))
