"""Supplement only one-level expansions omitted by a flat file-list transfer."""
import gzip
import hashlib
import json

import pytest

from .test_owned import _example
from compiler.frontends.landact import owned, run


def _write(p, lines):
    p.write_bytes(gzip.compress(''.join(lines).encode(), mtime=0))


def frame(tmp):
    s = _example(tmp)
    sel = tmp / 'sample'
    owned.draw(s, s / 'held.gz', s / 'owners', s / 'tax', sel)
    flat = tmp / 'flat.gz'
    _write(flat, [r for r in gzip.open(s / 'FILES.tsv.gz', 'rt') if '\tv\t' not in r])
    return s, s / 'held.gz', s / 'tax', sel, flat


def plan(args, out):
    from compiler.frontends.landact.children import prepare
    return prepare(*args, out, size=1)


def test_flat_list_children_deterministic_and_pinned_reader_compatible(tmp_path):
    args = frame(tmp_path)
    out = tmp_path / 'delta'
    meta = plan(args, out)
    assert (meta['children'], meta['parents'], meta['direct'], meta['sample']) == (2, 1, 1, 2)
    assert meta['source_shards'] == {'1': 2}
    assert meta == plan(args, tmp_path / 'again')
    data = (out / 'FILES.tsv.gz').read_bytes()
    assert data == (tmp_path / 'again/FILES.tsv.gz').read_bytes() and not any(data[4:8])
    for n, k in enumerate('ab', 2):
        rows = list(run.rows_of(out, n))
        assert rows == [('u', 'multi/' + k, 'versions/' + k + '.md', None, 'url:multi')]
        assert not (out / f's{n}').exists()  # pinned reader replaces sN atomically
        stage = out / 'stage' / f's{n}'
        assert list(run.units_meta(stage)) == ['u']
        assert (stage / 'sample.tsv').read_text().splitlines() == [
            l for l in (args[3] / 'sample.tsv').read_text().splitlines() if l.startswith('u/multi/' + k)]
    assert not list(run.rows_of(out, 1))
    assert json.loads((out / 'manifest.json').read_text()) == meta
    assert set(run.units_meta(out)) == {'u'}


@pytest.mark.parametrize('which', ['flat', 'scope', 'eligible', 'units', 'claims', 'held', 'tax', 'sample'])
def test_bind_frame(tmp_path, which):
    s, held, tax, sel, flat = args = frame(tmp_path)
    if which == 'flat':
        _write(flat, [r.replace('versions', 'wrong') for r in gzip.open(flat, 'rt')])
    else:
        p = {'scope': s / 'FILES.tsv.gz', 'eligible': sel / 'eligible.txt', 'units': s / 'UNITS.json',
             'claims': sel / 'claims.tsv', 'held': held, 'tax': tax, 'sample': sel / 'sample.tsv'}[which]
        p.write_bytes(p.read_bytes().replace(b'versions', b'changed') if which == 'sample' else b'x')
    with pytest.raises(ValueError):
        plan(args, tmp_path / 'bad')
    assert not (tmp_path / 'bad').exists()


@pytest.mark.parametrize('fault', ['traversal', 'sealed', 'parent', 'duplicate', 'profile', 'route',
                                   'direct', 'not-owned', 'digest', 'held-duplicate'])
def test_inconsistent_even_with_updated_digests(tmp_path, fault):
    s, held, tax, sel, flat = args = frame(tmp_path)
    doc = json.loads((sel / 'select.json').read_text())
    idx = s / 'FILES.tsv.gz'
    if fault in {'traversal', 'sealed', 'parent', 'duplicate', 'direct'}:
        for p in (idx, flat):
            lines = list(gzip.open(p, 'rt'))
            if fault == 'duplicate':
                lines.append(lines[1])
            elif fault == 'direct':
                lines.pop(0)
            else:
                cp = {'traversal': '../v', 'sealed': 'SEALED.md/sub', 'parent': 'other'}[fault]
                lines[1] = lines[1].replace('versions', cp)
            _write(p, lines)
        if fault in {'traversal', 'sealed'}:
            _write(held, [l.replace('versions', cp) for l in gzip.open(held, 'rt')])
    elif fault == 'profile':
        tax.write_text(hashlib.sha256(b'multi/a').hexdigest() + '\tx\tprofile\n')
    elif fault == 'not-owned':
        (sel / 'claims.tsv').write_text('v\tglc-f-land-act\tt\n')
    else:
        lines = list(gzip.open(held, 'rt'))
        if fault == 'held-duplicate':
            lines.append(lines[0])
        elif fault == 'route':
            lines[0] = lines[0].replace('parse', 'gap')
        else:
            lines[0] = lines[0].replace(lines[0].split('\t')[2], 'z' * 64)
        _write(held, lines)
    doc['eligible'].update(files_tsv_sha256=owned.digest(idx), claims_sha256=owned.digest(sel/'claims.tsv'),
                           inventory_sha256=owned.digest(held), tax_sha256=owned.digest(tax))
    (sel / 'select.json').write_text(json.dumps(doc))
    with pytest.raises(ValueError):
        plan(args, tmp_path / 'bad')
    assert not (tmp_path / 'bad').exists()
