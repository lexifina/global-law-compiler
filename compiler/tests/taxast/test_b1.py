import json
import random

import pytest

from compiler.frontends.taxast import b1, bundle

from compiler.frontends.taxast import run

from .conftest import make


def snapshot(tmp_path, n=3):
    """As test_bundle.snapshot, but every tree is eligible (the table node, which has no span, is dropped)."""
    import hashlib
    snap = tmp_path / "20990101"
    (snap / "ast" / "xx").mkdir(parents=True)
    (snap / "global" / "xx").mkdir(parents=True)
    metas = []
    for i in range(n):
        raw, src = make(lambda ns: [x for x in ns if x["kind"] != "table"])
        raw = raw.replace(b'"act":"T"', b'"act":"T%d"' % i, 1)
        f = "xx/t%d.json" % i
        (snap / "ast" / f).write_bytes(raw)
        (snap / "global" / "xx" / "t.txt").write_bytes(src)
        metas.append({"file": f, "sha256": hashlib.sha256(raw).hexdigest(), "official_url": None, "src": "xx/t.txt"})
    side = b"{\"rates\": [1, 2]}"
    (snap / "ast" / "xx" / "rates.json").write_bytes(side)
    metas.append({"file": "xx/rates.json", "sha256": hashlib.sha256(side).hexdigest()})
    (snap / "meta3.jsonl").write_text("".join(json.dumps(m) + "\n" for m in metas))
    rd = tmp_path / "run"
    run.main([str(snap), str(rd)])
    return snap, rd


def test_draw_is_seeded_and_capped():
    el = ["f%04d" % i for i in range(2500)]
    s = b1.draw(el, 20261216)
    assert s == random.Random(20261216).sample(el, 2000) and len(set(s)) == 2000
    assert b1.draw(el[:7], 1) == el[:7]


def test_b1_sample_bundle_and_rerun_equal(tmp_path):
    snap, rd = snapshot(tmp_path, n=5)
    outs = []
    for k in ("a", "b"):
        d = tmp_path / ("b1" + k)
        b1.main([str(snap), str(rd), str(d), "--commit", "0" * 40, "--seed", "7", "--per-shard", "2",
                 "--harness", "0" * 40, "--identity", "0" * 40])
        outs.append(d)
    a, b = outs
    el = (a / "eligible.txt").read_text().split()
    assert len(el) == 5 and "xx/rates.json" not in el           # opaque side file is never eligible
    assert (a / "sample.txt").read_text() == (b / "sample.txt").read_text()
    src = [json.loads(x) for x in open(a / "sources.jsonl")]
    assert [r["id"] for r in src] == sorted((a / "sample.txt").read_text().split()) or len(src) == 5
    assert all(r["count_equal"] and r["nodes_equal"] and r["tree_id"].startswith("t:") for r in src)
    ia, ib = (json.load(open(x / "index.json")) for x in (a, b))
    assert [x["digest"] for x in ia["index"]] == [x["digest"] for x in ib["index"]]
    for x in ia["index"]:
        assert x["reload_digest_equal"] and x["reload_replay_ok"] == x["trees"]
        sh = bundle.Shard.load(str(a / "sample" / x["shard"]))
        assert {t["tree_id"] for t in sh.tables["tree"]} <= {r["tree_id"] for r in src}


def test_b1_refuses_existing_output(tmp_path):
    snap, rd = snapshot(tmp_path, n=2)
    (tmp_path / "x").mkdir()
    with pytest.raises(AssertionError):
        b1.main([str(snap), str(rd), str(tmp_path / "x"), "--commit", "0" * 40, "--harness", "0" * 40,
                 "--identity", "0" * 40])
