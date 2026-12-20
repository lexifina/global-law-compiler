"""Synthetic controls for the two-store direct inventory walk (no parser)."""
from hashlib import sha256
import unittest

from glcv.bundle import Bundle
from positions import observe, compare


X = '§ A.\n'.encode()
Y = b'B\n'


def fixture():
    inv, rows, stores = {}, [], {}
    for route, key, payloads in [('held', 'u/a', [X, X]), ('emit', 'u/b', [X, Y])]:
        held = route == 'held'
        t = 't' + key
        tables = {'tree': [dict(tree_id=t, root_key=t)], 'acquisition': [], 'text': []}
        root = dict(node_key=t, tree_id=t, parent_key=None, ord=1, segments=[],
                    ext=dict(unit='u', act=key[2:], members=[1, 2]))
        nodes = tables['node'] = [root]
        blobs = {}
        inv[key] = []
        for p, data in enumerate(payloads, 1):
            name = f'file{p}'
            path = key[2:] + '/' + name
            inv[key].append((path, data, data))
            h = sha256(data).hexdigest()
            if h not in blobs:
                tables['text'].append(dict(text_sha256=h, source_sha256=h))
            blobs[h] = data
            k, aid = t + name, 'a' + path
            tables['acquisition'].append(dict(acquisition_id=aid, holding='u', path=path,
                                              source_sha256=h))
            root['segments'].append([h, 0, len(data)])
            nodes.append(dict(node_key=k, tree_id=t, parent_key=t, ord=p,
                              segments=[[h, 0, len(data)]], ext=dict(member=p, file=name)))
            rows.append(dict(id=key, tree_id=t, route=route, file=name, path=path,
                             position=p, acquisition=aid, source_sha256=h, bytes=len(data),
                             text_sha256=h, read=True, duplicate_index=(p-1 if held else 0),
                             node_keys=[k], leaf_spans=[[k, 0, len(data)]]))
        stores[route] = Bundle(dict(held=held, releasable=False), tables, blobs)
    return inv, rows, stores


class Positions(unittest.TestCase):
    def test_separate_denominators(self):
        inv, rows, stores = fixture()
        a = observe(inv, rows, stores)
        b = observe(inv, rows[::-1], stores)
        self.assertEqual(compare(a, b), dict(ids=2, positions=4, emitted=1, held=1,
                                             emitted_positions=2, held_positions=2,
                                             normalized_bytes=3*len(X)+len(Y)))

    def rejects(self, change):
        inv, rows, stores = fixture()
        held = stores['held']
        change(inv, rows, held, held.rows('node'))
        with self.assertRaises(ValueError):
            observe(inv, rows, stores)

    def test_independent_inventory(self):
        for change in [lambda i, r, b, n: r.pop(0),
                       lambda i, r, b, n: r.append(r[0]),
                       lambda i, r, b, n: r[1].update(position=1),
                       lambda i, r, b, n: r[1].update(path=r[0]['path']),
                       lambda i, r, b, n: r[1].update(duplicate_index=0),
                       lambda i, r, b, n: r[1].update(acquisition=r[0]['acquisition']),
                       lambda i, r, b, n: r[0].update(id='u/c'),
                       lambda i, r, b, n: b.rows('acquisition')[1].update(holding='other'),
                       lambda i, r, b, n: i['u/a'].reverse(),
                       lambda i, r, b, n: i['u/a'].pop(),
                       lambda i, r, b, n: b.blobs.update({r[0]['source_sha256']: Y})]:
            with self.subTest(change=change.__code__.co_firstlineno):
                self.rejects(change)

    def test_route_and_span(self):
        for change in [lambda i, r, b, n: b.manifest.update(releasable=True),
                       lambda i, r, b, n: r[0].update(route='emit'),
                       lambda i, r, b, n: r[1].update(leaf_spans=r[0]['leaf_spans']),
                       lambda i, r, b, n: r[1].update(node_keys=r[0]['node_keys']),
                       lambda i, r, b, n: n[2]['ext'].update(member=1),
                       lambda i, r, b, n: n[0]['ext'].update(members=[2, 1]),
                       lambda i, r, b, n: n[0]['segments'].pop(),
                       lambda i, r, b, n: n[1].update(ord=3),
                       lambda i, r, b, n: n[1].update(parent_key=n[2]['node_key']),
                       lambda i, r, b, n: n.append(n[1]),
                       lambda i, r, b, n: n.pop()]:
            with self.subTest(change=change.__code__.co_firstlineno):
                self.rejects(change)

    def test_gap_overlap_and_backwards(self):
        def split(stop, start):
            inv, rows, stores = fixture()
            b = stores['held']
            a, c = b.rows('node')[1:]
            c['ord'] = 3
            h = a['segments'][0][0]
            a['segments'][0][2] = stop
            other = dict(a, node_key='z', ord=2, segments=[[h, start, len(X)]])
            b.rows('node').append(other)
            rows[0]['node_keys'].append('z')
            rows[0]['leaf_spans'][0][2] = stop
            rows[0]['leaf_spans'].append(['z', start, len(X)])
            return inv, rows, stores
        self.assertEqual(len(observe(*split(3, 3))), 2)
        for pair in [(2, 4), (4, 2), (1, 1), (3, 7)]:
            with self.subTest(pair=pair), self.assertRaises(ValueError):
                observe(*split(*pair))
        inv, rows, stores = split(3, 3)
        n = stores['held'].rows('node')
        n[1]['ord'], n[-1]['ord'] = 2, 1
        with self.assertRaises(ValueError):
            observe(inv, rows, stores)

    def test_rerun_acquisition_drift(self):
        inv, rows, stores = fixture()
        a = observe(inv, rows, stores)
        rows[0].update(acquisition='changed')
        stores['held'].rows('acquisition')[0].update(acquisition_id='changed')
        b = observe(inv, rows, stores)
        with self.assertRaises(ValueError):
            compare(a, b)

    def test_store_intersection_and_absence(self):
        inv, rows, stores = fixture()
        stores['held'].rows('tree').append(stores['emit'].rows('tree')[0])
        with self.assertRaises(ValueError):
            observe(inv, rows, stores)
        with self.assertRaises(ValueError):
            observe(inv, rows, {'emit': stores['emit']})
        with self.assertRaises(ValueError):
            compare({}, {})


    def test_descendant_and_flanking_spaces(self):
        def nested():
            i, r, s = fixture()
            store = s['held']
            a = store.rows('node')[1]
            h = r[0]['text_sha256']
            a['segments'][0][2] = 5  # newline outside parent is whitespace
            store.rows('node').append(dict(a, parent_key=a['node_key'], node_key='n',
                                           ext={'member': 1}, segments=[[h, 3, 5]]))
            r[0]['node_keys'].append('n')
            r[0]['leaf_spans'] = [['n', 3, 5]]
            return i, r, s
        self.assertEqual(len(observe(*nested())), 2)
        for bad in ['move', 'escape']:
            i, r, s = nested()
            n = s['held'].rows('node')[-1]
            if bad == 'move':  # even if the map agrees
                n['ext']['member'] = 2
                r[1]['node_keys'].append(r[0]['node_keys'].pop())
                r[1]['leaf_spans'].append(r[0]['leaf_spans'].pop())
            else:
                n['segments'][0][2] = r[0]['leaf_spans'][0][2] = 6
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                observe(i, r, s)

    def test_distinct_sources_equal_normalized_text(self):
        i, r, s = fixture()
        raw = X.replace(b'\n', b'\r\n')
        h = sha256(raw).hexdigest()
        i['u/a'][1] = (r[1]['path'], raw, X)
        r[1].update(bytes=len(raw), source_sha256=h)
        b = s['held']
        b.rows('acquisition')[1].update(source_sha256=h)
        b.blobs[h] = raw
        self.assertEqual(observe(i, r, s)['u/a'].members[1].duplicate_index, 1)
        b.blobs[h] = X
        with self.assertRaises(ValueError):
            observe(i, r, s)

    def test_unsupported_or_malformed(self):
        for change in [lambda i, r, b, n: r[0].update(position=True),
                       lambda i, r, b, n: r[0].update(read=False),
                       lambda i, r, b, n: n[1]['segments'][0].append('closing'),
                       lambda i, r, b, n: b.tables.update(notread=[{}]),
                       lambda i, r, b, n: b.rows('acquisition').append(b.rows('acquisition')[0]),
                       lambda i, r, b, n: b.manifest.pop('held')]:
            with self.subTest(change=change.__code__.co_firstlineno):
                self.rejects(change)


if __name__ == '__main__':
    unittest.main()
