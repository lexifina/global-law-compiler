"""Direct B1.1 controls: physical order is free; bindings are not."""
from hashlib import sha256
from random import Random
import unittest

from glcv.bundle import Bundle
from glcv.checks import Index
from draw_link import link


def demo(total=2):
    ids = [f'u/act/{i}' for i in range(total)]
    m = dict(eligible=ids, seed=71,
             sample=list(reversed(Random(71).sample(ids, 2000) if total > 2000 else ids)))
    h = sha256(b'same').hexdigest()
    sample, held, sources = [], {}, []
    tables = dict(acquisition=[], tree=[], rendition=[], node=[])
    for i in m['sample']:
        rel = i[2:] + '.md'
        p = '/unit/' + rel
        held[i] = (rel, p, h)
        sample.append((i, p, h))
        sources.insert(0, dict(id=i, path=p, tree_id='t'+i, source_sha256=h))
        tables['tree'].append(dict(tree_id='t'+i, acquisition='a'+i, rendition='r'+i,
                                    root_key='n'+i, build_spec=dict(work='w:'+i, file='u/'+rel)))
        tables['node'].append(dict(tree_id='t'+i, node_key='n'+i, ext=dict(unit='u', act=i[2:], file=rel)))
        tables['rendition'].append(dict(rendition_id='r'+i, work='w:'+i, text=h))
        tables['acquisition'].append(dict(acquisition_id='a'+i, holding='u', path=rel,
                                          source_sha256=h, retrieved_from='file:'+p))
    return m, sample, held, sources, Index(Bundle({}, tables, {h:b'same'}))


class TestDrawLink(unittest.TestCase):
    def test_scope_order_and_same_bytes(self):
        out = link(*demo())
        self.assertEqual([(r['id'], r['sample_row'], r['source_row']) for r in out],
                         [('u/act/0', 2, 1), ('u/act/1', 1, 2)])
        self.assertNotEqual(out[0]['acquisition'], out[1]['acquisition'])

    def test_large(self):
        args = demo(2011)
        m = args[0]
        out = link(*args)
        self.assertEqual([(r['rank'], r['id']) for r in out],
                         list(enumerate(Random(71).sample(m['eligible'], 2000), 1)))
        m['seed'] += 1
        with self.assertRaises(ValueError):
            link(*args)

    def test_rotate_tree(self):
        args = demo()
        a, b = args[3]
        a['tree_id'], b['tree_id'] = b['tree_id'], a['tree_id']
        with self.assertRaisesRegex(ValueError, 'tree binding'):
            link(*args)

    def test_rotate_acquisition(self):
        args = demo()
        a, b = args[4].trees.values()
        a['acquisition'], b['acquisition'] = b['acquisition'], a['acquisition']
        with self.assertRaisesRegex(ValueError, 'acquisition'):
            link(*args)

    def test_wrong_path(self):
        args = demo()
        args[1][0] = (args[1][0][0], *args[1][1][1:])
        with self.assertRaisesRegex(ValueError, 'sample row'):
            link(*args)

    def test_repeat_source(self):
        args = demo()
        args[3].append(args[3][0])
        with self.assertRaisesRegex(ValueError, 'source'):
            link(*args)

    def test_wrong_member(self):
        args = demo()
        args[0]['sample'][0] = 'u/act/missing'
        with self.assertRaisesRegex(ValueError, 'draw'):
            link(*args)

    def test_rotate_root(self):
        args = demo()
        a, b = args[4].trees.values()
        a['root_key'], b['root_key'] = b['root_key'], a['root_key']
        with self.assertRaisesRegex(ValueError, 'root'):
            link(*args)
