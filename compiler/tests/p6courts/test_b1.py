import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "frontends"))
from p6courts import b1, COURTS


def test_draw_is_seeded_sorted_and_bounded():
    items = list(range(963564))
    a, b = b1.draw(items), b1.draw(items)
    assert a == b and a == sorted(a) and len(a) == 2000 and len(set(a)) == 2000
    assert b1.draw(list(range(50))) == list(range(50))


def test_sealed_court_not_in_scope():
    assert "coe-ecthr" not in COURTS


def _shard(d, keys):
    os.makedirs(os.path.join(d, "tables"))
    with open(os.path.join(d, "tables", "node.jsonl"), "w") as fh:
        for t, k in keys:
            fh.write(json.dumps(dict(tree_id=t, node_key=k, content_key="c", subtree_key="b")) + "\n")
    with open(os.path.join(d, "tables", "decision.jsonl"), "w") as fh:
        for t in sorted({t for t, _ in keys}):
            fh.write(json.dumps(dict(decision_id="x/" + t, tree_id=t)) + "\n")


def test_compare_detects_a_changed_key(tmp_path):
    _shard(str(tmp_path / "a"), [("t1", "n1"), ("t1", "n2")])
    _shard(str(tmp_path / "b"), [("t1", "n1"), ("t1", "n2")])
    _shard(str(tmp_path / "c"), [("t1", "n1"), ("t1", "n3")])
    same = b1.compare(str(tmp_path / "a"), str(tmp_path / "b"))
    assert same["same_tree_ids"] and same["same_node_content_subtree_keys"]
    diff = b1.compare(str(tmp_path / "a"), str(tmp_path / "c"))
    assert not diff["same_node_content_subtree_keys"] and diff["differ"] == ["t1"]


def test_counts_scope_names_fields():
    c = b1.counts_scope()
    assert c["applicable"] is False and len(c["fields_checked"]) == 5


def test_eligible_gzip_is_deterministic(tmp_path, monkeypatch):
    import gzip
    items = [("fr-cass", None, {"decision_id": "a"}), ("nl-hr", None, {"decision_id": "b"})]
    monkeypatch.setattr(b1, "items_all", lambda corpora, ineligible=None: (items, {}))
    monkeypatch.setattr(b1, "harness", lambda: {"commit": "x" * 40, "files_sha256": ""})
    monkeypatch.setattr(b1, "draw", lambda it: (_ for _ in ()).throw(StopIteration()))
    shas = []
    for d in ("x", "y"):
        try:
            b1.build(None, str(tmp_path / d))
        except (StopIteration, RuntimeError):
            pass
        p = tmp_path / d / "eligible.lst.gz"
        assert gzip.decompress(p.read_bytes()) == b"fr-cass/a\nnl-hr/b\n"
        shas.append(p.read_bytes())
    assert shas[0] == shas[1]


def test_topups_leave_base_draw_intact_and_take_remainder_when_small():
    from collections import Counter
    items = [(c, None, {}) for c, size in zip(COURTS, (4400, 700, 3400, 500)) for _ in range(size)]
    base = b1.draw(items)
    extra = b1.topups(items, base)
    assert base == sorted(b1.random.Random(20261215).sample(range(len(items)), 2000))
    assert extra == b1.topups(items, base) == sorted(set(extra) - set(base))
    totals = Counter(items[i][0] for i in base + extra)
    assert totals['nl-hr'] == 600 and totals['de-bverwg'] == 500
    assert set(items[i][0] for i in extra) == {'nl-hr', 'de-bverwg'}
    assert not b1.topups(items[:10], list(range(10)))
