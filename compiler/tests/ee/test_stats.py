"""stats.jsonl in the generation pass (FLAG-70173): one row per emitted tree, joined on tree_id."""
import json

from compiler.frontends.ee_git import run_bundle as RB

FILES = [("ps/para-001.md", "# § 1. Eesti\n\nEesti on iseseisev.\n".encode("utf-8")),
         ("ps/para-002.md", "# § 2. Riigi territoorium\n\n(Kehtetu)\n".encode("utf-8"))]


def _build():
    b, stats = RB.build(FILES, "t-stats", guard=lambda p, d: ("emit", None))
    return b, RB.stats_rows(b, stats)


def test_one_row_per_tree_joined_on_tree_id():
    b, rows = _build()
    assert sorted(r["tree_id"] for r in rows) == sorted(t["tree_id"] for t in b.rows("tree"))
    assert len({r["tree_id"] for r in rows}) == len(rows) == 2


def test_counts_and_source_read_back_from_tables():
    b, rows = _build()
    for r in rows:
        assert r["nodes"] == sum(1 for n in b.rows("node") if n["tree_id"] == r["tree_id"])
        assert r["provisions"] >= 1 and r["sha_ok"] is True
    assert {r["id"]: r["state"] for r in rows}["ps/para-001.md"] == "text"


def test_written_sorted_and_atomic(tmp_path):
    _, rows = _build()
    p = tmp_path / "stats.jsonl"
    RB.write_stats(str(p), rows)
    back = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines()]
    assert back == rows and [r["tree_id"] for r in back] == sorted(r["tree_id"] for r in back)
    assert not (tmp_path / "stats.jsonl.tmp").exists()
