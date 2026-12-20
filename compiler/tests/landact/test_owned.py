"""Cross-check a filtered draw on the held-file inventory, including directory expansions."""
import gzip
import hashlib
import json

import pytest

from compiler.frontends.landact import b1


def _example(tmp):
    scope = tmp / 'inputs'
    scope.mkdir()
    roots = {u: str(tmp / u) for u in ('u', 'v', 'w')}
    (scope / 'UNITS.json').write_text(json.dumps({'units': [dict(unit=u, root=r, line_shim=None,
        retrieved_at='2026-01-01T00:00:00Z') for u, r in roots.items()]}))
    with gzip.open(scope / 'FILES.tsv.gz', 'wt') as f:
        for u, a, cp in [('u', 'doc', 'one.md'), ('u', 'multi', 'versions'), ('u', 'miss', 'miss.md'),
                         ('v', 'doc', 'one.md'), ('v', 'miss', 'miss.md'), ('w', 'miss', 'miss.md')]:
            f.write(f'1\t{u}\t{a}\t{cp}\t3\turl:{a}\n')
    with gzip.open(scope / 'held.gz', 'wt') as f:
        for u, a, cp in [('u', 'multi/b', 'versions/b.md'), ('u', 'doc', 'long-one.md'),
                         ('v', 'doc', 'one.md'), ('u', 'multi/a', 'versions/a.md')]:
            h = hashlib.sha256(a.encode()).hexdigest()
            f.write(f'{u}/{a}\tparse\t{h}\t{roots[u]}/{cp}\n')
        for u in roots:
            f.write(f'{u}/miss\tgap\t\t{roots[u]}/miss.md\n')
    (scope / 'owners').write_text('u\tglc-f-land-act\tdate\n')
    (scope / 'tax').write_text('')
    return scope


def test_owned_draw_preserves_expanded_and_renamed_rows(tmp_path, monkeypatch):
    from compiler.frontends.landact.owned import draw
    s = _example(tmp_path)
    out = tmp_path / 'sample'
    monkeypatch.setattr(b1, 'N', 3)
    draw(s, s / 'held.gz', s / 'owners', s / 'tax', out)
    assert (out / 'eligible.txt').read_text().splitlines() == ['u/doc', 'u/multi/a', 'u/multi/b']
    assert (out / 'gaps.txt').read_text().splitlines() == ['u/miss', 'w/miss']
    rows = [l.split('\t') for l in (out / 'sample.tsv').read_text().splitlines()]
    assert rows[0][3:6] == ['one.md', '3', 'url:doc'] and rows[0][-1].endswith('/long-one.md')
    assert rows[1][3:6] == ['versions/a.md', '', 'url:multi']
    assert (out / 'sample.txt').read_text() == (out / 'eligible.txt').read_text()
    sel = json.loads((out / 'select.json').read_text())
    assert sel['excluded']['other_units'] == 1 and sel['excluded']['other_ids'] == 1
    assert sel['excluded']['gap_only'] == 1
    assert sel['eligible']['sha256'] == hashlib.sha256((out / 'eligible.txt').read_bytes()).hexdigest()
    assert sel['eligible']['claims_sha256'] == hashlib.sha256((s / 'owners').read_bytes()).hexdigest()
    assert sel['eligible']['preclaim_sha256'] == b1.list_hash(['u/doc','u/multi/a','u/multi/b','v/doc'])


def test_claim_drift_cannot_change_sample_silently(tmp_path):
    from compiler.frontends.landact.owned import draw
    s = _example(tmp_path)
    (s / 'owners').write_text('missing\tglc-f-land-act\tdate\n')
    with pytest.raises(ValueError, match='claim'):
        draw(s, s / 'held.gz', s / 'owners', s / 'tax', tmp_path / 'sample')


def test_do_not_stage_path_outside_unit_or_under_seal(tmp_path):
    from compiler.frontends.landact.owned import guard
    root = tmp_path / 'root'
    sub = root / 'docs'
    sub.mkdir(parents=True)
    guard(root, sub / 'a.md')
    with pytest.raises(ValueError):
        guard(root, root / '../outside.md')
    (sub / 'SEALED.md').touch()
    with pytest.raises(ValueError):
        guard(root, sub / 'a.md')
    (root / 'alias').symlink_to(sub)
    with pytest.raises(ValueError):
        guard(root, root / 'alias/a.md')


def test_stage_fixed_corpus_aliases_as_regular_members(tmp_path, monkeypatch):
    import io
    import tarfile
    from compiler.frontends.landact import owned
    monkeypatch.setattr(owned, 'LINT', tmp_path)
    root = tmp_path / 'nat2/corpora'
    br = root / 'br-originais'
    br.mkdir(parents=True)
    sr = tmp_path / 'corpora/brazil-law/federal/textos-originais/lei'
    sr.mkdir(parents=True)
    (br / 'lei').symlink_to(sr)
    assert owned.guard(br, br / 'lei/a.md') == sr / 'a.md'
    (sr.parent / 'SEALED.md').touch()
    with pytest.raises(ValueError):
        owned.guard(br, br / 'lei/a.md')
    pt = root / 'pt-serie2'
    pt.mkdir()
    p = pt / 'a.md'
    dest = tmp_path / 'corpora/portugal-law/serie-2/a/texto.md'
    dest.parent.mkdir(parents=True)
    dest.write_bytes(b'held')
    p.symlink_to(dest)
    assert owned.guard(pt, p) == dest
    (pt / 'b.md').symlink_to(dest)
    with pytest.raises(ValueError):
        owned.guard(pt, pt / 'b.md')
    out = tmp_path / 'out'
    out.mkdir()
    (out / 'UNITS.json').write_text(json.dumps(dict(units=[dict(unit='u', root=str(pt))])))
    h = hashlib.sha256(b'held').hexdigest()
    (out / 'sample.tsv').write_text(f'u/a\tu\ta\ta.md\t\t\t{h}\t{p}\n')
    buf = io.BytesIO()
    from types import SimpleNamespace
    monkeypatch.setattr(owned, 'sys', SimpleNamespace(stdout=SimpleNamespace(buffer=buf)))
    owned.stage(out)
    buf.seek(0)
    with tarfile.open(fileobj=buf) as tar:
        m, = tar.getmembers()
        assert m.isfile() and m.name == str(p).lstrip('/')
        assert m.mtime == dest.stat().st_mtime and tar.extractfile(m).read() == b'held'
    dest.rename(dest.with_suffix('.real'))
    dest.symlink_to(dest.with_suffix('.real'))
    with pytest.raises(ValueError):
        owned.guard(pt, p)
