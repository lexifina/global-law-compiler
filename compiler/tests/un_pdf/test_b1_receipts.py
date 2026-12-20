"""Objective receipt and text-layer eligibility, before the seeded draw."""
import json
import os
import sys

import pytest
from compiler.frontends.un_pdf import adapter, b1, extract, run


def corpus(tmp_path, monkeypatch):
    monkeypatch.setattr(adapter, 'HOLDING', str(tmp_path))
    monkeypatch.setattr(adapter, 'READ_ROOT', str(tmp_path))
    monkeypatch.setattr(adapter, 'TOO_LARGE', 10)
    docs = {}
    for i in range(1, 7):
        path = tmp_path / f'{i}.pdf'
        data = b'x' * 11 if i == 5 else bytes([i])
        path.write_bytes(data)
        source = dict(url='https://example.invalid/file', retrieved_at_utc='2026-01-01T00:00:00+00:00')
        if i == 2:
            source.pop('retrieved_at_utc')
            source['retrieved_date_utc'] = '2026-01-01'
        if i == 3:
            source['retrieved_at_utc'] = '2026-02-30T00:00:00Z'
        if i == 4:
            source.pop('retrieved_at_utc')
        k = f'unts-i-{i}'
        docs[k] = dict(id=k, path=path.name, sha256=b1._sha(data), document_source=source)
    frozen = [[k, d['path'], d['sha256']] for k, d in docs.items()]
    calls = []

    def layer(path):
        calls.append(os.path.basename(path))
        return extract.split(b'\f' if path.endswith('6.pdf') else b'ARTICLE 1\nHeld text.\n\f')

    monkeypatch.setattr(extract, 'extract', layer)
    return frozen, docs, calls


def test_receipts_frozen_integrity(tmp_path, monkeypatch):
    frozen, docs, calls = corpus(tmp_path, monkeypatch)
    for bad in (frozen + frozen[:1], [[frozen[0][0], 'other.pdf', frozen[0][2]]]):
        with pytest.raises(ValueError):
            b1.receipt_pool(bad, docs)
    (tmp_path / '1.pdf').write_bytes(b'drift')
    with pytest.raises(ValueError, match='hash'):
        b1.receipt_pool(frozen, docs)


@pytest.mark.skipif(not os.getenv('GLC_IDS'), reason='requires pinned identity core')
def test_receipts_baseline(tmp_path, monkeypatch):
    frozen, docs, calls = corpus(tmp_path, monkeypatch)
    f = tmp_path / 'frozen.json'
    f.write_text(json.dumps(dict(ids=frozen, metadata_sha256='a' * 64)))
    monkeypatch.setattr(run, 'rows', lambda: (docs, 'a' * 64))
    monkeypatch.setattr(b1, '_planted', lambda *args: {})
    monkeypatch.setattr(sys, 'argv', ['b1', '--out', str(tmp_path), '--workers', '1', '--frozen', str(f),
                                      '--receipt-baseline', '--harness', 'b' * 40])
    b1.main()
    assert calls == ['1.pdf', '6.pdf', '1.pdf', '1.pdf']
    m = json.loads((tmp_path / 'bundle.json').read_text())
    assert m['eligible'] == m['sample'] == ['unts-i-1']
    assert m['store'] == ['trees']
    assert m['harness'] == 'b' * 40
    assert m['identity'] == b1.IDS['glc-core-id']
    row = json.loads((tmp_path / m['source_map']).read_text())
    assert row['shard'] == 'trees' and row['path'] == str(tmp_path / '1.pdf')
    omitted = [json.loads(line) for line in (tmp_path / m['exclusions']).read_text().splitlines()]
    assert [r['reason'] for r in omitted] == ['day_only', 'invalid_instant', 'no_revision',
                                               'too_large', 'no_text_layer']


def test_no_empty_or_reused_receipt_bundle(tmp_path, monkeypatch):
    frozen, docs, calls = corpus(tmp_path, monkeypatch)
    f = tmp_path / 'frozen.json'
    f.write_text(json.dumps(dict(ids=frozen[1:4], metadata_sha256='a' * 64)))
    monkeypatch.setattr(run, 'rows', lambda: (docs, 'a' * 64))
    monkeypatch.setattr(sys, 'argv', ['b1', '--out', str(tmp_path), '--frozen', str(f),
                                      '--receipt-baseline', '--harness', 'b' * 40])
    with pytest.raises(SystemExit, match='no eligible receipts'):
        b1.main()
    assert not (tmp_path / 'bundle.json').exists()
    assert len((tmp_path / 'exclusions.jsonl').read_text().splitlines()) == 3
    with pytest.raises(SystemExit) as err:
        b1.main()
    assert err.value.code == 2
    assert not calls
