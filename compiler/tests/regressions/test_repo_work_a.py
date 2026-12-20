"""A shared text rendition cannot identify the issuing work, in either order."""
from importlib.util import find_spec
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


@unittest.skipUnless(find_spec('compiler.frontends.repo_prov') and find_spec('compiler.ids'),
                     'requires repository provisions and identity')
class WorkScope(unittest.TestCase):
    def test_same_text_distinct_acts(self):
        from compiler.frontends.repo_prov import adapter, folder, ids
        data = b'# Section 1 Scope\n\nThis Act applies.\n'
        for grouped in (False, True):
            for order in ('ab', 'ba'):
                with self.subTest(folder=grouped, order=order), TemporaryDirectory() as root:
                    out = {}
                    for act in order:
                        rel = act if grouped else act + '.md'
                        rec = dict(unit='t:xx', act=act, path=rel, root=root, title='Test',
                                   work='w:t:xx/' + act, expression='current', holding='t:xx',
                                   licence='test', retrieved_from='file:' + rel)
                        if grouped:
                            d = Path(root, rel)
                            d.mkdir()
                            (d / '001-section-1.md').write_bytes(data)
                            folder.emit_act(out, rec, ids, 'dev', {})
                        else:
                            adapter.emit(out, rec, data, ids, 'dev')
                    self.assertEqual(len({t['tree_id'] for t in out['tree']}), 2)
                    for t, act in zip(out['tree'], order, strict=True):
                        works = {r['work'] for r in out['rendition']
                                 if r['rendition_id'] == t['rendition']}
                        self.assertEqual({t['work']} if t.get('work') else works, {'w:t:xx/' + act})
