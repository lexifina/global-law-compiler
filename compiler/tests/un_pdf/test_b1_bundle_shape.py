"""Top-level bundle fields read by the baseline harness, in both cohorts."""
import importlib.util
import json
import os
import sys

import pytest
from compiler.frontends.un_pdf import b1, run
from test_b1_receipts import corpus

HEX = set('0123456789abcdef')


def _shape():
    spec = importlib.util.find_spec('compiler.frontends.common.bundle_shape')
    if spec is None:
        return None
    from compiler.frontends.common.bundle_shape import shape_issues
    return shape_issues


def _run(tmp_path, monkeypatch, extra, ids_rows=None):
    frozen, docs, calls = corpus(tmp_path, monkeypatch)
    f = tmp_path / 'frozen.json'
    f.write_text(json.dumps(dict(ids=ids_rows or frozen, metadata_sha256='a' * 64)))
    monkeypatch.setattr(run, 'rows', lambda: (docs, 'a' * 64))
    monkeypatch.setattr(b1, '_planted', lambda *args: {})
    out = tmp_path / 'out'
    monkeypatch.setattr(sys, 'argv', ['b1', '--out', str(out), '--workers', '1', '--frozen', str(f),
                                      '--harness', 'b' * 40] + extra)
    b1.main()
    return json.loads((out / 'bundle.json').read_text()), out


@pytest.mark.parametrize('extra', [[], ['--receipt-baseline']])
def test_top_level_fields(tmp_path, monkeypatch, extra):
    m, out = _run(tmp_path, monkeypatch, extra)
    for k in ('branch', 'commit', 'harness', 'identity', 'seed', 'store', 'source_map', 'eligible', 'sample'):
        assert k in m, k
    assert m['branch'] == 'glc-p8-pdf'
    for k in ('commit', 'harness', 'identity'):
        assert len(m[k]) == 40 and not set(m[k]) - HEX, k
    assert m['harness'] == 'b' * 40
    assert m['identity'] == b1.IDENTITY
    assert m['store'] == ['trees'] and m['source_map'] == 'source_map.jsonl'
    assert isinstance(m['eligible'], list) and len(set(m['eligible'])) == len(m['eligible'])
    assert isinstance(m['sample'], list) and set(m['sample']) <= set(m['eligible'])
    # predeclared population and its rule are kept next to the lists
    assert m['eligible_info']['n'] == len(m['eligible']) and m['eligible_info']['rule']
    assert m['sample_info']['n'] == len(m['sample']) and m['sample_info']['seed'] == m['seed']
    assert (out / 'eligible.txt').read_text().split() == m['eligible']
    assert (out / 'sample.txt').read_text().split() == m['sample']
    man = json.loads((out / 'trees' / 'manifest.json').read_text())
    assert man.get('commit') == m['commit']
    shape = _shape()
    if shape is not None:
        assert shape(m, {'trees': man}) == ()


def test_broad_cohort_lists(tmp_path, monkeypatch):
    m, out = _run(tmp_path, monkeypatch, [])
    assert m['eligible'] == ['unts-i-1', 'unts-i-2', 'unts-i-3', 'unts-i-4']
    assert m['sample'] == b1.draw(m['eligible'])
    assert m['eligible_info']['sha256'] == b1.list_hash(m['eligible'])


def test_identity_is_main_commit():
    assert len(b1.IDENTITY) == 40 and not set(b1.IDENTITY) - HEX
    assert b1.IDS['glc-core-id'] == b1.IDENTITY


@pytest.mark.parametrize('extra', [[], ['--receipt-baseline']])
def test_source_map_shards_in_store(tmp_path, monkeypatch, extra):
    m, out = _run(tmp_path, monkeypatch, extra)
    rows = [json.loads(l) for l in (out / m['source_map']).read_text().splitlines()]
    assert rows
    for r in rows:
        assert r.get('shard') in m['store'], r
