"""Source, member and mark binding for multi-source trees."""
import pytest
from glcv import baseline as B


def pair(tmp_path):
    nodes, texts, mappings, blobs, acqs = [], [], [], {}, []
    tree = dict(tree_id='one', root_key='root', rendition='multi')
    root = dict(node_key='root', tree_id='one', segments=[], ext={'members': [1, 2]})
    nodes.append(root)
    for i, data in enumerate([b'abc', b'def'], 1):
        tx = B.sha(data)
        p = tmp_path / "dir" / str(i)
        p.parent.mkdir(exist_ok=True)
        p.write_bytes(data)
        texts.append(dict(text_sha256=tx, source_sha256=tx))
        blobs[tx] = data
        acqs.append(dict(acquisition_id=str(i), holding='h', path='dir/'+p.name, source_sha256=tx))
        mappings.append(dict(id='h/dir', tree_id='one', shard='s', source_sha256=tx, path=str(p),
                             file=p.name, text_sha256=tx, position=i, acquisition=str(i)))
        root['segments'].append([tx, 0, 3])
    ext = dict(folder='h/dir', files=['1', '2'], components=[[h, 'adapter'] for h in blobs])
    tables = dict(node=nodes, tree=[tree], text=texts, notread=[], acquisition=acqs,
                  rendition=[dict(rendition_id='multi', ext=ext)])
    return B.Bundle(tables=tables, blobs=blobs), mappings


@pytest.mark.parametrize('check', ['loss', 'replay'])
@pytest.mark.parametrize('doc', ['own', 'other', 'bad_prefix', 'sha256', 'tree'])
def test_member_gap(tmp_path, check, doc):
    b, rows = pair(tmp_path)
    a, z = [r['source_sha256'] for r in rows]
    root = b.rows('node')[0]
    root['segments'][:1] = [[a, 0, 1, 'lead_in'], [a, 2, 3, 'closing']]
    root["segments"][2].append("closing")
    d = dict(own=a, other=z, bad_prefix='evil:'+a, sha256='sha256:'+a, tree='one')[doc]
    b.tables['notread'].append(dict(document=d, reason='gap', span=[a, 1, 2]))
    sm = B.Sample({'sample': ['h/dir']}, rows, {'s': b})
    assert B.C.replay_tree(sm.ix['s'], root)[1] == [(a, 1, 2)]
    passed = B.loss_row(sm)['status'] == 'pass' if check == 'loss' else B.C.c03_replay(sm.ix['s'])['ok']
    assert passed == (doc in ('own', 'sha256', 'tree'))


@pytest.mark.parametrize('fault', ['valid', 'position', 'acquisition', 'file', 'text_sha256', 'path', 'folder', 'id', 'shard', 'tree_id'])
def test_member_coordinates(tmp_path, fault):
    b, rows = pair(tmp_path)
    if fault in ("path", "folder"):
        p = tmp_path / ("foreign" if fault == "path" else "1")
        p.write_bytes(b'abc')
        rows[0]['path'] = str(p)
    elif fault in ('id', 'shard', 'tree_id'):
        rows[1][fault] = 'foreign'
    elif fault != 'valid':
        rows[0][fault] = rows[1][fault]
    sm = B.Sample({'sample': ['h/dir']}, rows, {'s': b})
    assert sm.each(B._exact)[0] == int(fault == 'valid')


# Member manifests as the builders write them (measured on 1,999 real trees, 16 Dec): the source
# map carries position, acquisition and path only; `files` and `components` list the members READ;
# a member held and not read keeps its map row and needs a not-read row; `components` and the
# root segments name the TEXT, which a text row derives from the member's source.
REFUSED = "member position, acquisition, path or source differs from rendition"


def held(tmp_path, datas, read=None, names=None, texts=None):
    """One tree over the member files `datas`. `read` = the positions read (default: all);
    `texts` = position -> the text read from that member when it is not the source bytes."""
    read = read or list(range(1, len(datas) + 1))
    names = names or [str(i) for i in range(1, len(datas) + 1)]
    root = dict(node_key='root', tree_id='one', segments=[], ext={'members': list(read)})
    text, blobs, acqs, rows, files, comps = {}, {}, [], [], [], []
    (tmp_path / 'dir').mkdir(exist_ok=True)
    for i, (data, name) in enumerate(zip(datas, names), 1):
        src = B.sha(data)
        p = tmp_path / 'dir' / name
        p.write_bytes(data)
        blobs[src] = data
        acqs.append(dict(acquisition_id=str(i), holding='h', path='dir/' + name, source_sha256=src))
        rows.append(dict(id='h/dir', tree_id='one', shard='s', source_sha256=src, path=str(p),
                         position=i, acquisition=str(i)))
        if i in read:
            body = (texts or {}).get(i, data)
            tx = B.sha(body)
            blobs[tx] = body
            text[tx] = dict(text_sha256=tx, source_sha256=src, method='as_received')
            root['segments'].append([tx, 0, len(body)])
            files.append(name)
            comps.append([tx, 'adapter'])
    ext = dict(folder='h/dir', files=files, components=comps)
    tables = dict(node=[root], tree=[dict(tree_id='one', root_key='root', rendition='multi')],
                  text=list(text.values()), notread=[], acquisition=acqs,
                  rendition=[dict(rendition_id='multi', ext=ext)])
    return B.Bundle(tables=tables, blobs=blobs), rows


def score(b, rows, sid='h/dir'):
    ok, n, bad = B.Sample({'sample': [sid]}, rows, {'s': b}).each(B._exact)
    return ok, n, [w for x in bad for w in x[1:]]


def test_member_rows_without_file_or_text(tmp_path):
    """A bundle's source map has no `file` and no `text_sha256` field: the path and the text rows say both."""
    b, rows = held(tmp_path, [b'abc', b'def'])
    assert not any('file' in r or 'text_sha256' in r for r in rows)
    assert score(b, rows) == (1, 1, [])


def test_member_text_normalised(tmp_path):
    """The text read is the source with LF line ends: its hash is not the source hash."""
    b, rows = held(tmp_path, [b'a\r\nbc', b'def'], texts={1: b'a\nbc'})
    assert rows[0]['source_sha256'] != b.rows('text')[0]['text_sha256']
    assert score(b, rows) == (1, 1, [])
    b.rows('text')[0]['source_sha256'] = rows[1]['source_sha256']  # the text row names the other member
    assert REFUSED in score(b, rows)[2]


@pytest.mark.parametrize('mark', ['bare', 'sha256', 'none', 'foreign', 'tree', 'span', 'blank'])
def test_member_held_not_read(tmp_path, mark):
    """A member held and not read has a map row and no text. It counts only with a not-read row,
    without a span, that names its own source and gives a reason."""
    b, rows = held(tmp_path, [b'abc', b'%PDF', b'def'], read=[1, 3])
    src, why = rows[1]['source_sha256'], 'layout_unrecognised'
    row = dict(bare=dict(document=src, reason=why, span=None),
               sha256=dict(document='sha256:' + src, reason=why),
               foreign=dict(document=rows[0]['source_sha256'], reason=why, span=None),
               tree=dict(document='one', reason=why, span=None),
               span=dict(document=src, reason=why, span=[src, 0, 4]),
               blank=dict(document=src, reason=' ', span=None)).get(mark)
    if row:
        b.tables['notread'].append(row)
    ok, n, got = score(b, rows)
    good = mark in ('bare', 'sha256')
    assert (ok, n) == (int(good), 1)
    assert (REFUSED in got) == (not good)
    if good:
        assert B.loss_row(B.Sample({'sample': ['h/dir']}, rows, {'s': b}))['status'] == 'pass'


def test_member_single_file(tmp_path):
    """An act held as one file: the folder is holding/path and the id is that path without its extension."""
    b, rows = held(tmp_path, [b'abc'], names=['act.md'])
    b.rows('rendition')[0]['ext']['folder'] = 'h/dir/act.md'
    rows[0]['id'] = 'h/dir/act'
    assert score(b, rows, 'h/dir/act') == (1, 1, [])
    rows[0]['id'] = 'h/dir/other'
    assert REFUSED in score(b, rows, 'h/dir/other')[2]


def test_member_single_file_needs_one_member(tmp_path):
    b, rows = held(tmp_path, [b'abc', b'def'], names=['act.md', 'b.md'])
    b.rows('rendition')[0]['ext']['folder'] = 'h/dir/act.md'
    for r in rows:
        r['id'] = 'h/dir/act'
    assert REFUSED in score(b, rows, 'h/dir/act')[2]


def test_member_repeated_bytes(tmp_path):
    """Two members with the same bytes share one text row and one blob; each keeps its own
    position, file and acquisition."""
    b, rows = held(tmp_path, [b'abc', b'abc', b'def'])
    assert len(b.rows('text')) == 2 and rows[0]['source_sha256'] == rows[1]['source_sha256']
    assert score(b, rows) == (1, 1, [])
    rows[1]['acquisition'] = rows[2]['acquisition']  # the repeat borrows another member's acquisition
    assert REFUSED in score(b, rows)[2]


@pytest.mark.parametrize('fault', ['basename', 'swapped', 'component', 'crossed', 'extra_member',
                                   'missing_row', 'bool_position', 'zero_position', 'file_field',
                                   'short_files', 'no_acquisition', 'members_repeat'])
def test_member_occurrence_faults(tmp_path, fault):
    """Each change leaves every digest in place and moves one occurrence fact; all are refused."""
    b, rows = held(tmp_path, [b'abc', b'def'])
    assert score(b, rows) == (1, 1, [])
    root, ext = b.rows('node')[0], b.rows('rendition')[0]['ext']
    if fault == 'basename':  # same bytes under another name
        p = tmp_path / 'dir' / 'x'
        p.write_bytes(b'abc')
        rows[0]['path'] = str(p)
    elif fault == 'swapped':
        ext['files'].reverse()
    elif fault == 'component':
        ext['components'][0][0] = ext['components'][1][0]
    elif fault == 'crossed':  # segments and components agree with each other, not with the sources
        ext['components'].reverse()
        root['segments'].reverse()
    elif fault == 'extra_member':
        root['ext']['members'].append(3)
    elif fault == 'missing_row':
        del rows[1]
    elif fault == 'bool_position':
        rows[0]['position'] = True
    elif fault == 'zero_position':
        rows[0]['position'] = 0
    elif fault == 'file_field':
        rows[0]['file'] = '2'
    elif fault == 'short_files':
        ext['files'].pop()
    elif fault == 'no_acquisition':
        rows[0]['acquisition'] = 'absent'
    elif fault == 'members_repeat':
        root['ext']['members'][1] = 1
    ok, n, got = score(b, rows)
    assert (ok, n) == (0, 1) and REFUSED in got


def test_member_manifest_absent_is_not_a_member_tree(tmp_path):
    """No member list on the root: the general binding (source, held file, text rows) still decides."""
    b, rows = held(tmp_path, [b'abc', b'def'])
    del b.rows('node')[0]['ext']['members']
    assert score(b, rows) == (1, 1, [])
    rows[0]['source_sha256'] = B.sha(b'zzz')
    assert score(b, rows)[0] == 0
