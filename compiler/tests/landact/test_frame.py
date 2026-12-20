"""Transfer frame checks are independent of parsing and of prior passes."""
import gzip
import json

import pytest

from .test_children import frame, _write
from compiler.frontends.landact import census, owned


@pytest.fixture(autouse=True)
def countries(monkeypatch):
    monkeypatch.setattr(census, 'country', {'u': 'LT', 'w': 'CZ'}.__getitem__)


def prepare(args, path):
    from compiler.frontends.landact.frame import prepare
    return prepare(*args[:4], path, size=1)


def test_full_frame_repeatable(tmp_path):
    from compiler.frontends.landact.frame import extract
    args = frame(tmp_path)
    root = tmp_path / 'run'
    doc = prepare(args, root)
    again = tmp_path / 'repeat'
    assert doc == prepare(args, again)
    assert (root/'manifest.json').read_bytes() == (again/'manifest.json').read_bytes()
    assert doc['countries'] == {'LT': {'direct': 1, 'children': 2, 'gap': 1},
                                'CZ': {'direct': 0, 'children': 0, 'gap': 1}}
    assert doc['empty'] == [0] and list(doc['shards']) == ['1', '2', '3']
    assert doc['sample'] == {'direct': 1, 'children': 2}
    rows = []
    for n in range(1, 4):
        assert (root / f's{n}.tsv.gz').read_bytes()[4:8] == bytes(4)
        dest = tmp_path / str(n)
        extract(root, n, dest, owned.digest(root/'manifest.json'))
        rows.append((dest/'sample.tsv').read_text())
        assert [u['unit'] for u in json.loads((dest/'UNITS.json').read_bytes())['units']] == ['u']
    assert ''.join(rows) == (args[3]/'sample.tsv').read_text()
    assert rows[0].split('\t')[3] == 'one.md' and rows[0].endswith('/long-one.md\n')
    assert [r.split('\t')[4] for r in rows] == ['3', '', '']


def change(p, key, value):
    doc = json.loads(p.read_bytes())
    doc['eligible'][key] = value
    p.write_text(json.dumps(doc))


def test_non_markdown_regular_file_and_late_empty(tmp_path):
    args = frame(tmp_path)
    idx = args[0]/'FILES.tsv.gz'
    _write(idx, [r.replace('one.md', 'one').replace('1\tw\t', '5\tw\t')
                 for r in gzip.open(idx, 'rt')])
    new = tmp_path/'new'
    owned.draw(*args[:2], args[3]/'claims.tsv', args[2], new)
    doc = prepare((*args[:3], new), tmp_path/'frame')
    assert doc['empty'] == [0, 2, 3, 4, 5] and list(doc['shards']) == ['1', '6', '7']
    assert doc['direct'] == 1


@pytest.mark.parametrize('case', ['sealed', 'changed', 'traversal', 'duplicate', 'escape',
                                  'tax', 'missing', 'gap', 'sample', 'claim', 'extra', 'parent'])
def test_invalid_no_partial_frame(tmp_path, case):
    args = frame(tmp_path)
    scope, held, tax, sel = args[:4]
    doc = sel/'select.json'
    idx = scope/'FILES.tsv.gz'
    if case in {'sealed', 'changed', 'traversal', 'parent'}:
        cp = {'sealed': 'SEALED.md', 'changed': 'other.md', 'traversal': '../one.md', 'parent': 'x.md'}[case]
        _write(idx, [r.replace('versions' if case == 'parent' else 'one.md', cp)
                     for r in gzip.open(idx, 'rt')])
        if case != 'changed':
            change(doc, 'files_tsv_sha256', owned.digest(idx))
    elif case in {'duplicate', 'missing', 'escape', 'extra'}:
        rows = list(gzip.open(held, 'rt'))
        if case == 'duplicate':
            rows.append(rows[1])
        elif case == 'missing':
            rows.pop(1)
        elif case == 'extra':
            rows.append(rows[1].replace('u/doc', 'u/extra'))
        else:
            rows[1] = rows[1].replace('/u/long-one', '/v/long-one')
        _write(held, rows)
        change(doc, 'inventory_sha256', owned.digest(held))
    elif case == 'tax':
        tax.write_text(list(gzip.open(held, 'rt'))[1].split('\t')[2]+'\tx\ty\n')
        change(doc, 'tax_sha256', owned.digest(tax))
    else:
        file = sel / {'gap': 'gaps.txt', 'sample': 'sample.tsv', 'claim': 'claims.tsv'}[case]
        file.write_text(file.read_text().replace('u/', 'v/').replace('glc-f-land-act', 'other'))
    out = tmp_path / 'out'
    with pytest.raises(ValueError):
        prepare(args, out)
    assert not out.exists()


@pytest.mark.parametrize('case', ['manifest', 'shard', 'units', 'empty'])
def test_extraction_is_bound(tmp_path, case):
    from compiler.frontends.landact.frame import extract
    args = frame(tmp_path)
    root = tmp_path / 'run'
    prepare(args, root)
    sha = owned.digest(root/'manifest.json')
    if case != 'empty':
        path = root / {'manifest': 'manifest.json', 'shard': 's2.tsv.gz', 'units': 'UNITS.json'}[case]
        path.write_bytes(path.read_bytes() + b' ')
    dest = tmp_path / 'dest'
    with pytest.raises(ValueError):
        extract(root, 0 if case == 'empty' else 2, dest, sha)
    assert not dest.exists()


def stat(key='u/doc', **kwargs):
    row = dict(id=key, unit=key.split('/')[0], route='emit', replay='pass', validator='pass',
               sha_ok=True, tree_id='t:'+key, errors=[])
    return dict(row, **kwargs)


def test_actual_stats_separate_rejects():
    from compiler.frontends.landact.frame import reconcile
    stats = [stat(), stat('w/bad', route='error', errors=['IndexError']), stat('w/lost', replay='fail'),
             stat('w/read', sha_ok=False), stat('u/bad', validator='fail'), stat('u/p7', route='profile')]
    result = reconcile([s['id'] for s in stats], stats[::-1])
    assert result['countries'] == {'LT': {'ok': 1, 'reject': 2}, 'CZ': {'ok': 0, 'reject': 3}}
    assert result['rejects'] == {'w/bad': 'error: IndexError', 'w/lost': 'replay', 'w/read': 'bytes',
                                 'u/bad': 'validator', 'u/p7': 'profile'}


@pytest.mark.parametrize('stats', [[], [stat('u/other')], [stat(), stat()], [stat(unit='w')]])
def test_inexact_stats_fail_closed(stats):
    from compiler.frontends.landact.frame import reconcile
    with pytest.raises(ValueError):
        reconcile(['u/doc'], stats)


def test_reused_tree_cannot_cover_two_inputs():
    from compiler.frontends.landact.frame import reconcile
    stats = [stat(), stat('w/doc', tree_id='t:u/doc')]
    with pytest.raises(ValueError, match='duplicate tree'):
        reconcile(['u/doc', 'w/doc'], stats)
