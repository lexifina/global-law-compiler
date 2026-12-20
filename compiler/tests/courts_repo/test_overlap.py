"""Tests for courts_repo.overlap: a repository decision held also in a jud table is marked duplicate_of, only on a
one-to-one (decided, number) match; the mark never changes the tree or its keys. Run with pytest or as a script."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import test_lb as L  # noqa: E402
from courts_repo import overlap as O  # noqa: E402
from glcv.checks import run_all  # noqa: E402


def rows(*pairs):
    return [dict(decision_id="1952/%d" % i, decided=d, number=n) for i, (d, n) in enumerate(pairs)]


def jud(*pairs, court="lb-shura"):
    return [dict(decision_id="%s/%d" % (court, i), court_id=court, date=d, case_number=n) for i, (d, n) in enumerate(pairs)]


def test_unique_match_marked():
    rs = rows(("1925-03-01", "65"))
    n = O.annotate(rs, jud(("1925-03-01", "65/1925")), "lb-shura")
    assert rs[0]["duplicate_of"] == "lb-shura/0" and n["marked"] == 1, (rs, n)


def test_pair_held_twice_not_marked():
    rs = rows(("1925-03-01", "65"), ("1925-03-01", "65"))
    n = O.annotate(rs, jud(("1925-03-01", "65/1925")), "lb-shura")
    assert all("duplicate_of" not in r for r in rs) and n["ambiguous"] == 2, n
    rs = rows(("1925-03-01", "65"))
    n = O.annotate(rs, jud(("1925-03-01", "65/1925"), ("1925-03-01", "65/1926")), "lb-shura")
    assert "duplicate_of" not in rs[0] and n["ambiguous"] == 1, n


def test_no_match_or_empty_key_not_marked():
    rs = rows(("1925-03-01", "66"), ("", "65"), ("1925-03-01", ""))
    n = O.annotate(rs, jud(("1925-03-01", "65/1925"), ("", "65")), "lb-shura")
    assert all("duplicate_of" not in r for r in rs) and n["unmatched"] == 3, n


def test_other_jud_court_ignored():
    rs = rows(("1925-03-01", "65"))
    O.annotate(rs, jud(("1925-03-01", "65/1925"), court="lb-cassation"), "lb-shura")
    assert "duplicate_of" not in rs[0]


def _build(dup):
    court, text, _ = L.TEXTS["PLAIN"]
    key = "1952/plain"
    r = dict(decision_id=key, court_id=court, decided="1925-03-01", number="65", source=L.SRC,
             _path=L.R.COURTS[court]["folder"] + "/" + key + ".md", _text=text)
    if dup:
        r["duplicate_of"] = dup
    return L.CR.build_shard(court, [r], "run-courts-repo-test")


def test_emitted_decision_row_carries_mark_and_keys_unchanged():
    a, sa = _build(None)
    b, sb = _build("lb-shura/7")
    da = list(a.rows("decision")); db = list(b.rows("decision"))
    assert "duplicate_of" not in (da[0].get("ext") or {})
    assert db[0]["ext"]["duplicate_of"] == "lb-shura/7" and db[0]["ext"]["duplicate_basis"] == O.BASIS
    assert sb[0].get("duplicate_of") == "lb-shura/7" and "duplicate_of" not in sa[0]
    for t in ("node",):
        assert [n["node_key"] for n in a.rows(t)] == [n["node_key"] for n in b.rows(t)]
    assert da[0]["tree_id"] == db[0]["tree_id"] and da[0]["decision_id"] == db[0]["decision_id"]
    assert sa[0]["tree_id"] == sb[0]["tree_id"]
    res, _ = run_all(b)
    assert not [x["check"] for x in res if not x["ok"]]


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok", k)
            except Exception as e:  # noqa: BLE001
                bad += 1; print("FAIL", k, repr(e)[:400])
    sys.exit(1 if bad else 0)
