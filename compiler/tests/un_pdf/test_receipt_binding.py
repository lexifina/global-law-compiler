"""Receipts: frozen hash checked before the size exclusion (FLAG-20188); receipt key carries the
revision kind and the normalised UTC instant (FLAG-20191)."""
import hashlib

import pytest


def _held(tmp_path, monkeypatch, size, tamper=False):
    from compiler.frontends.un_pdf import adapter, extract
    monkeypatch.setattr(adapter, 'READ_ROOT', str(tmp_path))
    monkeypatch.setattr(adapter, 'TOO_LARGE', 4)
    monkeypatch.setattr(extract, 'extract', lambda *_: pytest.fail('no extraction expected'))
    (tmp_path / 'h.pdf').write_bytes((b'b' if tamper else b'a') * size)
    return ('unts-i-1', 'h.pdf', hashlib.sha256(b'a' * size).hexdigest())


def test_too_large_is_hashed_and_kept(tmp_path, monkeypatch):
    from compiler.frontends.un_pdf.b1 import layer_reason
    item = _held(tmp_path, monkeypatch, 9)
    row = layer_reason(item)
    assert (row['reason'], row['bytes'], row['source_sha256']) == ('too_large', 9, item[2])


@pytest.mark.parametrize('size', [3, 9])
def test_changed_bytes_refused_before_exclusion(tmp_path, monkeypatch, size):
    from compiler.frontends.un_pdf.b1 import layer_reason
    item = _held(tmp_path, monkeypatch, size, tamper=True)
    with pytest.raises(ValueError, match='hash'):
        layer_reason(item)


def _acq(**ds):
    from compiler.frontends.un_pdf.adapter import _source
    rows = {}
    _source(rows, {'path': 'x.pdf', 'document_source': dict(url='https://example.invalid/x.pdf', **ds)},
            b'same', lambda t, r: rows.setdefault(t, []).append(r))
    return rows['acquisition'][0]


def test_two_instants_two_receipts():
    a = _acq(retrieved_date_utc='2026-12-15', retrieved_at_utc='2026-12-15T01:02:03Z')
    b = _acq(retrieved_date_utc='2026-12-15', retrieved_at_utc='2026-12-15T01:02:04Z')
    assert a['acquisition_id'] != b['acquisition_id'] and a['retrieved_at'] != b['retrieved_at']


@pytest.mark.parametrize('spelling', ['2026-12-15T01:02:03+00:00', '2026-12-15T02:02:03+01:00',
                                      '2026-12-15T01:02:03.000Z'])
def test_one_instant_two_spellings_one_receipt(spelling):
    a = _acq(retrieved_date_utc='2026-12-15', retrieved_at_utc='2026-12-15T01:02:03Z')
    b = _acq(retrieved_date_utc='2026-12-15', retrieved_at_utc=spelling)
    assert a['acquisition_id'] == b['acquisition_id'] and b['retrieved_at'] == '2026-12-15T01:02:03Z'
    assert b['ext']['retrieved_at_as_held'] == spelling


def test_absent_instant_is_pending_not_invented():
    a = _acq(retrieved_date_utc='2026-12-15')
    b = _acq(retrieved_date_utc='2026-12-16')
    c = _acq(retrieved_date_utc='2026-12-15', retrieved_at_utc='2026-12-15T00:00:00Z')
    assert 'retrieved_at' not in a and a['ext']['retrieved_date'] == '2026-12-15'
    assert len({a['acquisition_id'], b['acquisition_id'], c['acquisition_id']}) == 3


def test_local_time_without_offset_is_not_an_instant():
    a = _acq(retrieved_date_utc='2026-12-15', retrieved_at_utc='2026-12-15T01:02:03')
    assert 'retrieved_at' not in a and a['ext']['retrieved_at_as_held'] == '2026-12-15T01:02:03'
