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


def test_missing_fetch_is_held(tmp_path):
    import json
    p = tmp_path / 'court.txt'
    p.write_text('Uitspraak\nBeslissing\nDe Hoge Raad verwerpt het beroep.')
    row = dict(decision_id='case', file=p.name, official_url='https://example.invalid/')
    dest = tmp_path / 'out'
    run.build_shard([('nl-hr', str(tmp_path), row)], 'r', str(dest))
    attempt = json.loads((dest / 'attempts.jsonl').read_text())
    assert attempt['status'] == 'held' and 'C01_acquisition' in attempt['failed']
    assert not (dest / 'stats.jsonl').read_text()


def test_ledger_receipt_gives_release_not_time(tmp_path):
    import hashlib
    p = tmp_path / 'court.xml'
    p.write_bytes(b'<x>Uitspraak</x>')
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    led = tmp_path / 'led'
    led.mkdir()
    (led / 'nl-x.sha').write_text(h + '\thttps://data.rechtspraak.nl/uitspraken/content?id=ECLI%3ANL%3AHR%3A2026%3A1\n')
    row = dict(decision_id='case', file=p.name, official_url='https://example.invalid/',
               official_identifier='ECLI:NL:HR:2026:1')
    other = dict(row, official_identifier='ECLI:NL:HR:2026:2')
    captured = []
    def collect(out, keys, name, rec, src):
        captured.append((rec.get('release'), rec.get('retrieved_at')))
        raise ValueError('end of acquisition probe')
    with patch.object(run, 'NL_LEDGER_DIR', str(led)), patch.object(run, '_NL_LEDGER', None), \
            patch.object(run.adapter, 'emit', collect):
        run.build_shard([('nl-hr', str(tmp_path), row)], 'r', str(tmp_path / 'a'))
        run.build_shard([('nl-hr', str(tmp_path), other)], 'r', str(tmp_path / 'b'))
    assert captured[0][0] and 'nl-x.sha' in captured[0][0] and captured[0][1] is None
    assert captured[1] == (None, None)  # same bytes, different ECLI: no receipt
