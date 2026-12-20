"""The eligibility digest is a function of the input, not wall time."""
import gzip

from compiler.frontends.repoact import run


def test_frozen_scope_compression(tmp_path, monkeypatch):
    monkeypatch.setattr(run, 'other_claims', lambda: [])
    monkeypatch.setattr(run, 'frozen_units', lambda: [])
    monkeypatch.setattr(run, 'MANIFEST', __file__)
    run.scope(str(tmp_path))
    payload = (tmp_path / 'FILES.tsv.gz').read_bytes()
    assert gzip.decompress(payload) == b''
    assert payload[4:8] == bytes(4)
