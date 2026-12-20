"""An explicit note in a heading is not part of the heading's legal words."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec('compiler.frontends.publisher') and find_spec('glcv'), 'publisher + harness')
class HeadingNote(unittest.TestCase):
    def test_existing_target_inside_heading(self):
        from compiler.tests.publisher.test_flags import _uslm_rows
        body = ('<heading>Scope<ref class="footnoteRef" idref="fn1">1</ref>'
                '<note type="footnote" id="fn1"><num>1</num> Editorial.</note></heading>')
        out, stats = _uslm_rows(body)
        self.assertFalse(out.get('reference'))
        self.assertEqual(len(out.get('anchor', [])), 1, stats.get('anchor_unresolved'))
        anchor = out['anchor'][0]
        nodes = {n['node_key']: n for n in out['node']}
        self.assertEqual(nodes[anchor['note']]['kind'], 'editorial')
        self.assertEqual(nodes[anchor['host']]['kind'], 'heading')
        h, a, z = anchor['span']
        self.assertEqual(out['_blobs'][h][a:z], b'1')
        self.assertNotEqual(anchor['host'], anchor['note'])
