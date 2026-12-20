"""B1 v2: zero loss: exercise actual command aggregation, not row() with a test threshold."""
from types import SimpleNamespace

import pytest

B = pytest.importorskip("glcv.baseline")
pytestmark = pytest.mark.skipif(not hasattr(B, "loss_row"), reason="requires tree loss row")


def evaluate(mp, faults, size=2000, groups=None):
    # One node per tree; an input may bind multiple trees. Only the loss and spot rows matter.
    ids = list(range(size))
    owners = [max(0, i - (size - groups)) for i in ids] if groups else ids
    man = dict(sample=sorted(set(owners)), seed=39, branch="test", harness="test", identity="test", commit="test")
    rows = [dict(id=owners[i], shard="part", tree_id=i, stated_provisions=1) for i in ids]
    roots = {i: dict(node_key=str(i), kind="provision") for i in ids}
    ix = SimpleNamespace(trees={i: dict(tree_id=i, root_key=str(i)) for i in ids},
                         by_key={str(i): roots[i] for i in ids}, tree_nodes={i: [roots[i]] for i in ids},
                         extent=lambda x: [(x["node_key"], 0, 1)], own_words=lambda x: "a",
                         b=SimpleNamespace(rows=lambda name: []),
                         own_pieces=lambda n: [(n["node_key"], 0, 1)])
    mp.setattr(B, "read_inputs", lambda _: (None, man, rows, {"part": ix}))
    mp.setattr(B.C, "Index", lambda b: b)
    mp.setattr(B.C, "replay_tree", lambda _, r: (None, [("t", 1, 2)] if int(r["node_key"]) < faults else []))
    mp.setattr(B, "bundle_row", lambda *a: dict(check="bundle", status="pass"))
    mp.setattr(B, "planted_row", lambda: dict(check="planted", status="pass"))
    mp.setattr(B, "_exact", lambda *a: [])
    mp.setattr(B, "load_core", lambda *a: None)
    mp.setattr(B, "_keys", lambda *a: lambda *args: [])
    return B.run("fixture")


@pytest.mark.parametrize("lost,expected", [
    (0, "pass"),
    (10, "fail"),
    (11, "fail"),
])
def test_loss_gate(monkeypatch, lost, expected):
    out = evaluate(monkeypatch, lost)
    row = next(r for r in out["rows"] if r["check"] == "nothing_lost")
    assert (row["value"], row["den"], row["exceptions_total"]) == (2000 - lost, 2000, lost)
    assert row["status"] == expected, row


@pytest.mark.parametrize("size", [12, 2000])
def test_default_draw(monkeypatch, size):
    first = evaluate(monkeypatch, 0, size)["spot"]
    assert first == evaluate(monkeypatch, 0, size)["spot"]
    assert len(first) == len({node["node_key"] for node in first})
    assert len(first) == min(size, 100)


@pytest.mark.parametrize("groups,lost,status", [(10, 10, "fail"), (1980, 11, "fail"),
                                                (1, 201, "fail"), (1, 0, "pass")])
def test_tree_denominator(monkeypatch, groups, lost, status):
    result = evaluate(monkeypatch, lost, groups=groups)
    row = next(r for r in result["rows"] if r["check"] == "nothing_lost")
    assert (row["value"], row["den"], row["status"], row["exceptions_total"]) == (
        2000 - lost, 2000, status, lost)
    assert len(row["exceptions"]) == lost
    assert {str(x[1]) for x in row["exceptions"]} == {str(i) for i in range(lost)}
