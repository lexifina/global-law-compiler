"""Multi-file controls: the first input alone cannot vouch for a folder."""
from hashlib import sha256
from unittest import TestCase
from .components import component_errors


def key(expression, fmt, components):
    return ':'.join([expression, fmt] + [h + recipe for h, recipe in components])


class ComponentTests(TestCase):
    def setUp(self):
        self.acqs, self.held, self.blobs = {}, {}, {}
        self.items, self.divs = [], []
        for name, raw in [('a.md', b'One'), ('b.md', b'e\xcc\x81\r\n'), ('c.md', b'\xc3\xa9\n')]:
            aid, path, h = 'acq:' + name, '/held/' + name, sha256(raw).hexdigest()
            self.acqs[aid] = dict(source_sha256=h, path=name, retrieved_from='file:' + path)
            self.held[path] = h
            self.blobs[h] = raw
            self.items.append(dict(source_sha256=h, path=path, acquisition_id=aid))
        a, _, b = list(self.blobs)
        pairs = [(a, 'parser@1'), (b, 'parser@1')]
        rid = key('v', 'marked_text', pairs)
        self.row = dict(components=self.items, rendition=rid, tree_id='t')
        self.tree = dict(tree_id='t', acquisition='acq:a.md', rendition=rid, root_key='r')
        self.rend = dict(rendition_id=rid, text=a, components=[list(p) for p in pairs],
                         format='marked_text', expression='v')
        self.root = dict(node_key='r', segments=[[a, 0, 3, None], [b, 0, 3, None]])
        for i, name in enumerate(('a.md', 'b.md')):
            self.divs.append(dict(ord=i+1, parent_key='r', segments=[self.root['segments'][i][:]],
                                  ext=dict(file=name, twins=['c.md'] if i else [])))

    def errors(self):
        return component_errors(self.row, self.tree, self.rend, self.root, self.divs,
                                self.acqs, self.held, self.blobs.get, 'parser@1', key)

    def test_normalized_twin(self):
        self.assertEqual([], self.errors())

    def test_later_acquisition(self):
        del self.acqs['acq:c.md']
        self.assertIn(('acquisition', 'acq:c.md'), self.errors())

    def test_second_path_points_elsewhere(self):
        self.acqs['acq:b.md']['retrieved_from'] = 'file:/held/a.md'
        self.assertIn(('path', '/held/b.md'), self.errors())

    def test_second_held_bytes_changed(self):
        self.held['/held/b.md'] = self.held['/held/a.md']
        self.assertIn(('held', '/held/b.md'), self.errors())

    def test_crop_second_lf(self):
        self.root['segments'][1][2] -= 1
        self.assertIn(('root', 'r'), self.errors())

    def test_twins_are_named(self):
        self.divs[1]['ext'].pop('twins')
        self.assertIn(('division', 'b.md'), self.errors())

    def test_second_raw_changed(self):
        self.blobs[self.held['/held/b.md']] = b'One'
        self.assertIn(('raw', '/held/b.md'), self.errors())

    def test_tampered_order(self):
        self.rend['components'].reverse()
        self.assertIn(('components', 't'), self.errors())

    def test_forged_rendition_link(self):
        self.row['rendition'] = self.tree['rendition'] = self.rend['rendition_id'] = 'forged'
        self.assertIn(('rendition', 't'), self.errors())
