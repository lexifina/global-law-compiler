"""Planted faults run on the fixture whatever the scope; a live bundle never gets them by copy."""
from fixtures.synth import build
from glcv import accept, planted


def test_live_scope_runs_on_fixture(monkeypatch):
    seen = []
    real = planted.run_suite
    monkeypatch.setattr(planted, "run_suite", lambda b, c=None: (seen.append(b.rows("decision")[0]["decision_id"]), real(b, c))[1])
    live = build()
    live.tables["decision"][0]["decision_id"] = "ee-rk/live-marker"
    r = accept.planted_row(live, None, "live")
    assert seen == ["ee-rk/3-2-1-5-24"]
    assert r["status"] == "pass" and r["value"] == r["den"] >= accept.MIN_KINDS
    assert r["measured_on"].startswith("fixture")


def test_fixture_scope_uses_given_bundle():
    r = accept.planted_row(build(), None, "fixture")
    assert r["status"] == "pass" and r["measured_on"] == "fixture"
