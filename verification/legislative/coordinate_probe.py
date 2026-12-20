"""Synthetic diagnostics only: no corpus input and no acceptance decisions.

Load the two common modules from 0220ed0 and f9aa5d8 respectively, with the
unchanged repository provision adapter from 305106b and its dependencies.
"""
from hashlib import sha256
from itertools import combinations_with_replacement, groupby, product
from unicodedata import normalize

from compiler.frontends.common.own_gaps import own_gaps
from compiler.frontends.common.line_coordinates import line_coordinates
from compiler.frontends.repo_prov import adapter, ids


def refused(func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except (ValueError, TypeError):
        return
    raise AssertionError((func.__name__, args, kwargs))


def endpoints():
    text = 'a界é𐐀z'
    data = text.encode()
    offsets = [len(text[:i].encode()) for i in range(len(text)+1)]
    intervals = [('s', a, b) for a, b in combinations_with_replacement(offsets, 2)]
    valid = invalid = 0
    for parent, left, right in product(intervals, repeat=3):
        _, a, b = parent
        children = [left, right]
        sets = [set(range(i, j)) for _, i, j in children]
        if sets[0] & sets[1] or any(i < a or j > b for _, i, j in children):
            refused(own_gaps, data, parent, children)
            invalid += 1
            continue
        free = set(range(a, b)).difference(*sets)
        runs = [list(x) for k, x in groupby(range(a, b), free.__contains__) if k]
        expected = [('s', x[0], x[-1]+1) for x in runs]
        assert own_gaps(data, parent, iter(children)) == expected
        valid += 1
    assert own_gaps(b'word', ('s', 0, 4), [('s', 2, 2)]) == [('s', 0, 4)]
    bad = [('s', 0, 2), ('s', 3, 3), ('s', -1, 0), ('s', 4, 2), ('s', 0, 12),
           ('s', False, 0), ('s', 1., 1), ('', 1, 1), ('s', 1, 1, None)]
    for span in bad:
        refused(own_gaps, data, span, [])
        refused(own_gaps, data, ('s', 0, len(data)), [span])
    refused(own_gaps, data, ('s', 0, 1), [('t', 0, 0)])
    return valid, invalid, 2*len(bad)+1


def compare_lines():
    alphabet = '界é𐐀e\u0301 \n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029'
    total = 0
    for n in range(4):
        for chars in product(alphabet, repeat=n):
            text = ''.join(chars)
            bare = text.splitlines()
            pieces = text.splitlines(keepends=True)
            separators = [piece[len(line):] for piece, line in zip(pieces, bare, strict=True) if piece != line]
            if len(bare) == len(separators):
                bare.append('')
            lf = text.split('\n')
            for mode, lines, seps in [('index', bare, separators), ('lf', lf, ['\n']*(len(lf)-1))]:
                actual = line_coordinates(text, mode=mode)
                rebuilt = b''
                starts = []
                for line, sep in zip(lines, seps+[''], strict=True):
                    starts.append(len(rebuilt))
                    rebuilt += (line+sep).encode()
                assert rebuilt == text.encode() and (lines, seps, starts) == actual
                if mode == 'index':
                    assert adapter.split_lines(text) == (lines, seps)
                    assert adapter.line_offsets(lines, seps) == starts
            total += 1
    refused(line_coordinates, 'x', mode='other')
    for mode in ('index', 'lf'):
        refused(line_coordinates, b'', mode=mode)
        refused(line_coordinates, '\ud800', mode=mode)
    return total


def replay():
    rec = dict(unit='x', act='a', path='a.md', holding='x', work='w:a', expression='e:a')
    total = gap = changed = 0
    for prefix, body, suffix in product(('', '  ', '\t', '\n', '\r\n'),
                                         ('', 'word', 'e\u0301界', 'abc\rdef', 'abc\r\ndef'),
                                         ('', ' ', '\t', '\n', '\r\n')):
        raw = (prefix+body+suffix).encode()
        expected = normalize('NFC', raw.decode().replace('\r\n', '\n').replace('\r', '\n')).encode()
        key = sha256(expected).hexdigest()
        out = {}
        tid, _ = adapter.emit(out, rec, raw, ids, 'fixture')
        assert out['_blobs'][sha256(raw).hexdigest()] == raw
        root, = [n for n in out['node'] if n['parent_key'] is None]
        assert root['tree_id'] == tid and root['node_key'] == out['tree'][0]['root_key']
        assert root['segments'] == [[key, 0, len(expected), None]]
        direct = [n for n in out['node'] if n['parent_key'] == root['node_key']]
        spans = []
        for child in direct:
            (segment,) = child['segments']
            assert segment[3] is None
            spans.append(tuple(segment[:3]))
        holes = own_gaps(expected, root['segments'][0][:3], spans)
        rebuilt = b''
        for src, a, b in sorted(holes+spans):
            assert src == key and a == len(rebuilt) and a <= b <= len(expected)
            rebuilt += expected[a:b]
        assert rebuilt == expected
        gap += bool(holes)
        changed += expected != raw
        total += 1
    return total, gap, changed


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('requires assertions')
    print('disjoint, rejected pairs, other rejections:', endpoints())
    print('strings in both modes:', compare_lines())
    print('root replays, with gaps, normalized:', replay())
