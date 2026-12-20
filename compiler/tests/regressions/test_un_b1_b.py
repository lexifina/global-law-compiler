"""UN text-layer: distinguish language plates, and require persisted core keys."""
import pytest
pytest.importorskip("compiler.frontends.un_pdf")
import json
import os
from pathlib import Path
from unittest import SkipTest


def test_banner_only():
    from compiler.frontends.un_pdf.adapter import textless
    prefix = '    Volume 2421, I-43718\n\n\n[ '
    for name in ('ENGLISH TEXT – TEXTE ANGLAIS', 'FRENCH TEXT – TEXTE FRANÇAIS'):
        page = (prefix + name + ' ]\n\n\n\n\n              463\n').encode()
        assert not textless(page + b'Article 1\nThe rule applies on entry into force.\n')
        assert textless(page), name


def _rows():
    # Historical b1/ may predate the parser under test. Select the release explicitly.
    if not os.getenv('GLC_UN_B1'):
        raise SkipTest('set GLC_UN_B1 to a pinned UN bundle directory')
    base = Path(os.environ['GLC_UN_B1']).resolve()
    if any((d / 'SEALED.md').exists() for d in (base, *base.parents)):
        raise SkipTest('sealed')
    if not (base / 'bundle.json').exists():
        raise AssertionError('selected UN bundle is missing')
    def rows(name):
        f = base / (name + '.jsonl')
        assert not any((d / 'SEALED.md').exists() for d in f.parents)
        with f.open() as stream:
            return list(map(json.loads, stream))
    return rows


def test_un_draw_coverage():
    rows = _rows()
    actual = {t['tree_id'] for t in rows('trees/tables/tree')}
    expected = [r['tree_id'] for r in rows('source_map')]
    assert actual and len(actual) == len(expected) and actual == set(expected), (len(actual), len(expected))


def test_un_persisted_core():
    from compiler.ids import keys
    rows = _rows()
    trees = rows('trees/tables/tree')
    matched = sum(t['root_key'] == keys.node_key(t['tree_id'], []) for t in trees)
    assert trees and matched == len(trees), (matched, len(trees))


def test_un_persisted_nodes():
    rows = _rows()
    nodes = {n['node_key'] for n in rows('trees/tables/node')}
    mapped = {r['n'] for r in rows('keys')}
    assert nodes and nodes == mapped, (len(nodes), len(mapped), len(nodes & mapped))


def test_un_explicit_single_articles():
    """Two parallel-language instruments explicitly state the singleton count."""
    rows = _rows()
    expected = {'unts-i-44', 'unts-i-13270'}
    selected = {r['tree_id']: r['id'] for r in rows('source_map') if r['id'] in expected}
    if not selected:
        raise SkipTest('witnesses not in this draw')
    assert None not in selected
    found = {selected[n['tree_id']] for n in rows('trees/tables/node')
             if n['kind'] == 'provision' and n['tree_id'] in selected}
    # Lower bound only: separate language streams may each contain a provision.
    assert found == set(selected.values())


def test_un_appended_singletons():
    """German, Italian and Dutch streams, as in UNTS I-10793."""
    from compiler.frontends.un_pdf.adapter import plan
    missing = []
    for word, label in [('Artikel', 'Einziger Artikel'), ('Articolo', 'Articolo unico'),
                        ('Artikel', 'Enig artikel')]:
        src = ''.join(f'{word} {n}\nSome binding text about a protocol.\n' for n in range(1, 10))
        src += f'\n    {label}\nThe measure applies provisionally.\n'
        data = src.encode()
        spans = plan(data, [[1, 0, len(data)]])
        assert b''.join(data[i:j] for _, i, j, _, _ in spans) == data
        headings = {info[0] for kind, _, _, info, _ in spans if kind == 'provision'}
        assert f'{word} 9' in headings
        if label not in headings:
            missing.append(label)
    assert not missing
