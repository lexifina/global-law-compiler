"""Held file times are not retrieval attestations."""
import os
from unittest.mock import patch
from compiler.frontends.courts import run


def test_local_timestamp(tmp_path):
    p = tmp_path / 'holding.txt'
    p.write_text('Reasons\nOrder')
    captured = []
    def collect(*args, **kw):
        captured.append(run.adapter.provenance(args[2], kw.get('fetched_at'))['retrieved_at'])
        raise ValueError('end of provenance probe')
    with patch.object(run.inventory, 'resolve', return_value=p), patch.object(run.adapter, 'emit', collect):
        for t in (978307200, 1009843200):
            os.utime(p, (t, t))
            run.build('xx-test', [{'source': 'official portal'}], 'test')
    assert captured == [None, None]
