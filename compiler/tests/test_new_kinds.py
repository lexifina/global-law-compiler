"""The fixture holds a nested quotation, and the suite plants the table 31 row key, table 2 own
words, FLAG-40130, FLAG-40131 and FLAG-20155/20157 shapes; each is rejected by its named check."""
from fixtures.synth import build, build_quoted
from glcv import planted, checks

NEW = {"retrieved_at_missing": "C01_acquisition", "roles_hull": "C02_roles",
       "successor_unknown_text": "C05_references", "successor_past_end": "C05_references",
       "successor_splits_char": "C05_references", "quote_ref_owned_by_host": "C05_references",
       "quote_ref_owned_by_outer": "C05_references", "role_raw_cut_right": "K03_parties",
       "role_raw_cut_left": "K03_parties"}


def test_fixture_quote_is_clean():
    assert not any(r.get("ref_id") == "ref-q1" for r in build().rows("reference"))
    b = build_quoted()
    assert sum(r.get("ref_id") == "ref-q1" for r in b.rows("reference")) == 1
    assert [r["check"] for r in checks.run_all(b)[0] if not r["ok"]] == []


def test_new_kinds_rejected_by_their_check():
    ok, rows = planted.run_suite(build())
    got = {r["fault"]: r for r in rows}
    assert ok
    for name, check in NEW.items():
        assert got[name]["check"] == check and got[name]["error"] is None and got[name]["rejected"], name
