import hashlib
import json
import os

from compiler.frontends.taxast import bundle, run

from .conftest import make


def snapshot(tmp_path, n=3):
    snap = tmp_path / "20990101"
    (snap / "ast" / "xx").mkdir(parents=True)
    (snap / "global" / "xx").mkdir(parents=True)
    metas = []
    for i in range(n):
        raw, src = make()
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


def test_shards_reload_equal_and_replay(tmp_path):
    snap, rd = snapshot(tmp_path)
    out = tmp_path / "gen1"
    idx = bundle.build(str(snap), str(rd), str(out), "c0", per_shard=2)
    assert [x["shard"] for x in idx] == ["s00", "s01"]
    assert sum(x["files"] for x in idx) == 4 and sum(x["trees"] for x in idx) == 3
    for x in idx:
        assert x["reload_digest_equal"] and x["reload_replay_ok"] == x["trees"]
        m = json.load(open(out / x["shard"] / "manifest.json"))
        assert m["releasable"] is False and m["replay"]["bad"] == []
        assert set(m["inventory"]) == set(os.listdir(out / x["shard"] / "blobs"))
        for h in m["inventory"]:
            assert hashlib.sha256((out / x["shard"] / "blobs" / h).read_bytes()).hexdigest() == h
    assert not any(p.endswith(".tmp") for p in os.listdir(out))


def test_opaque_side_file_kept_as_blob(tmp_path):
    snap, rd = snapshot(tmp_path)
    out = tmp_path / "gen1"
    bundle.build(str(snap), str(rd), str(out), "c0", per_shard=10)
    sh = bundle.Shard.load(str(out / "s00"))
    op = [t for t in sh.tables["tree"] if t["status"] == "opaque"]
    assert len(op) == 1 and op[0]["sha256"] in sh.blobs


def test_acquisition_gaps_are_stated(tmp_path):
    snap, rd = snapshot(tmp_path)
    out = tmp_path / "gen1"
    bundle.build(str(snap), str(rd), str(out), "c0")
    sh = bundle.Shard.load(str(out / "s00"))
    a = sh.tables["acquisition"][0]
    assert a["licence"] == "not_stated_upstream" and "licence_not_stated_upstream" in a["gaps"]
    assert "official_url_absent_upstream" in a["gaps"]


def test_tampered_node_row_fails_replay(tmp_path):
    snap, rd = snapshot(tmp_path)
    out = tmp_path / "gen1"
    bundle.build(str(snap), str(rd), str(out), "c0")
    sh = bundle.Shard.load(str(out / "s00"))
    d0 = sh.digest()
    r = next(r for r in sh.tables["node"] if r["kind"] == "provision")
    r["label_raw"] = r["label_raw"] + "x"
    assert sh.digest() != d0
    ok, bad = bundle.replay(sh)
    assert ok == 2 and len(bad) == 1


def test_node_key_order_survives_store(tmp_path):
    snap, rd = snapshot(tmp_path)
    out = tmp_path / "gen1"
    bundle.build(str(snap), str(rd), str(out), "c0")
    import gzip
    first = gzip.open(rd / "nodes.jsonl.gz", "rt").readline()
    stored = open(out / "s00" / "tables" / "node.jsonl").readline()
    assert list(json.loads(stored))[:-1] == list(json.loads(first))
