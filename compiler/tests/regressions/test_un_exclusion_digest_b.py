"""Frozen receipt integrity applies before the layer-size exclusion."""
import hashlib

import pytest
pytest.importorskip("compiler.frontends.un_pdf")


def _receipt(tmp_path, monkeypatch, size):
    from compiler.frontends.un_pdf import adapter, extract
    monkeypatch.setattr(adapter, 'READ_ROOT', str(tmp_path))
    monkeypatch.setattr(adapter, 'TOO_LARGE', 4)
    monkeypatch.setattr(extract, 'extract', lambda *_: pytest.fail('unexpected extraction'))
    (tmp_path / 'held.pdf').write_bytes(b'a' * size)
    return ('unts-i-1', 'held.pdf', hashlib.sha256(b'a' * size).hexdigest())


def test_intact_exclusion(tmp_path, monkeypatch):
    from compiler.frontends.un_pdf.b1 import layer_reason
    item = _receipt(tmp_path, monkeypatch, 5)
    row = layer_reason(item)
    assert (row['bytes'], row['reason'], row['source_sha256']) == (5, 'too_large', item[2])


@pytest.mark.parametrize('size', [4, 5])
def test_changed_exclusion(tmp_path, monkeypatch, size):
    from compiler.frontends.un_pdf.b1 import layer_reason
    item = _receipt(tmp_path, monkeypatch, size)
    (tmp_path / 'held.pdf').write_bytes(b'b' * size)
    with pytest.raises(ValueError, match='hash'):
        layer_reason(item)
