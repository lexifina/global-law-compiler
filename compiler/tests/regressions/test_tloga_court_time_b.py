"""A local copy time is not a publisher retrieval time."""
import os
from unittest.mock import patch
from compiler.frontends.p6courts import run


def test_copy_time(tmp_path):
    p = tmp_path / 'court.txt'
    p.write_text('Uitspraak\nBeslissing\nDe Hoge Raad verwerpt het beroep.')
    row = dict(decision_id='case', file=p.name, official_url='https://example.invalid/')
    captured = []
    def collect(out, keys, name, rec, src):
        captured.append(rec.get('retrieved_at'))
        raise ValueError('end of acquisition probe')
    with patch.object(run.adapter, 'emit', collect):
        for t in (978307200, 1009843200):
            os.utime(p, (t, t))
            run.build_shard([('nl-hr', str(tmp_path), row)], 'r', str(tmp_path / str(t)))
    assert captured == [None, None]
