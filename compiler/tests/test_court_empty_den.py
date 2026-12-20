"""A bundle without decisions reports court checks as 0/0 (not applicable), never 0/1 passing."""
from fixtures.synth import build
from glcv.checks import run_all


def test_no_decisions_zero_denominator():
    b = build()
    for t in ("decision", "party", "opinion", "docket"):
        b.tables[t] = []
    keep = {n["tree_id"] for n in b.rows("node") if n.get("kind") == "decision"}
    b.tables["node"] = [n for n in b.rows("node") if n["tree_id"] not in keep]
    b.tables["tree"] = [t for t in b.rows("tree") if t["tree_id"] not in keep]
    got = {r["check"]: r for r in run_all(b)[0]}
    for c in ("K01_decision", "K03_parties", "K04_opinions"):
        assert (got[c]["num"], got[c]["den"]) == (0, 0), (c, got[c])
