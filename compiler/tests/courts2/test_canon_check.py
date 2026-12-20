"""FLAG-70212: node and subtree keys recompute from the core; a stale row is reported."""
import json
from compiler.tests.courts2.test_ids import rec, TEXTS, R
from compiler.frontends.courts2 import canon_check


def shard(tmp_path):
    c = "hr-vsrh"
    b, _ = R.build_shard(c, [rec(c, str(i), TEXTS[c] + str(i)) for i in range(5)], "canon")
    sd = tmp_path / "s00"; b.save(str(sd))
    return sd


def test_clean_rows_recompute(tmp_path):
    assert canon_check.check(str(shard(tmp_path)))


def _mutate(sd, f):
    p = sd / "tables" / "node.jsonl"
    rows = [json.loads(l) for l in p.read_text().splitlines()]
    f(rows)
    p.write_text("".join(json.dumps(r) + "\n" for r in rows))


def test_stale_subtree_rejected(tmp_path):
    sd = shard(tmp_path)
    _mutate(sd, lambda rows: rows[0].update(kind="note"))
    assert not canon_check.check(str(sd))


def test_wrong_ord_path_rejected(tmp_path):
    sd = shard(tmp_path)
    def f(rows):
        n = next(r for r in rows if r["parent_key"])
        n["ord"] += 7
    _mutate(sd, f)
    assert not canon_check.check(str(sd))


def test_missing_parent_rejected(tmp_path):
    sd = shard(tmp_path)
    def f(rows):
        n = next(r for r in rows if r["parent_key"])
        n["parent_key"] = "n:" + "1" * 64
    _mutate(sd, f)
    assert not canon_check.check(str(sd))
