"""A scope regenerated in a different second must pin identical bytes."""
import gzip
import hashlib
import json
import time

import pytest


def test_scope_gzip_mtime(tmp_path, monkeypatch):
    pq = pytest.importorskip('pyarrow.parquet')
    from compiler.frontends.repo_prov import run
    import pyarrow as pa

    (tmp_path / 'META.json').write_text('{}')
    pq.write_table(pa.table(dict(act_id=['id'], corpus_path=['a.md'], official_url=[''], title=['法'])),
                   tmp_path / 'acts.parquet')
    pq.write_table(pa.table(dict(act_id=['id'], provisions=[2])), tmp_path / 'levels.parquet')
    monkeypatch.setattr(run, 'frozen_units', lambda: [dict(unit='n:xx', root='r', acts=1, provisions=2, languages='')])
    monkeypatch.setattr(run, 'other_claims', lambda: {})
    monkeypatch.setattr(run, 'exclusion', lambda *args: None)
    monkeypatch.setattr(run, 'index_dir', lambda u: str(tmp_path))
    monkeypatch.setattr(run, 'licence', lambda r: None)
    monkeypatch.setattr(run, 'source_path', lambda r, p: p)
    outputs = []
    for i in [1, 2]:
        dst = tmp_path / str(i)
        monkeypatch.setattr(time, 'time', lambda: 1700000000 + i)
        run.scope(dst)
        encoded = (dst / 'FILES.tsv.gz').read_bytes()
        assert gzip.decompress(encoded).decode() == '0\tn:xx\tid\ta.md\t2\t\t法\n'
        assert json.loads((dst / 'UNITS.json').read_text())['files_sha256'] == hashlib.sha256(encoded).hexdigest()
        outputs.append(encoded)
    assert outputs[0] == outputs[1]
    assert outputs[0][4:8] == b'\0' * 4
