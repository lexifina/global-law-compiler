"""Do not count a named rejection if the clean fixture was already red."""
import json
from pathlib import Path


def test_clean_control_required(tmp_path, monkeypatch):
    from compiler.tests.courts2.test_ids import rec, TEXTS, R
    from compiler.frontends.courts2 import b1
    from glcv import checks, planted
    monkeypatch.setattr(planted, "run_suite", lambda _: (True, []))
    monkeypatch.setattr(checks, "run_all", lambda _: ([{"check": "C01_inventory", "ok": False}],))
    for c in b1.COURTS3:
        b, _ = R.build_shard(c, [rec(c, c, TEXTS[c])], 'plant')
        b.save(str(tmp_path / 'trees' / c / 's00'))
    monkeypatch.setattr(b1, 'COURT_FAULTS', [('noop', 'C01_inventory', lambda b: None)])
    b1.planted(str(tmp_path))
    report = json.loads((Path(tmp_path) / 'planted.json').read_text())
    assert report['court_rejected'] == 0
