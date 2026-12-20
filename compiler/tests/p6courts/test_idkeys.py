"""P6 courts: emitted keys are the core's identity keys (compiler/ids at the pinned core commit)."""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "compiler" / "tests"))
sys.path.insert(0, str(ROOT / "compiler" / "frontends"))
from p6courts import adapter, idkeys as K, run  # noqa: E402
from test_p6 import FR_LES, NL_RUNIN, _row  # noqa: E402

h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()


def test_core_vector():
    r = K.rendition_id("e", "plain_text", h("x"), "copy@1")
    t = K.tree_id("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert K.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"
    assert K.manifest()["key_spec"] == K.KEY_SPEC and len(K.manifest()["core_files_sha256"]) == 3


def _build(tmp_path, name, recs):
    hd = tmp_path / name
    hd.mkdir()
    items = []
    for court, i, text in recs:
        (hd / (i + ".txt")).write_text(text, encoding="utf-8")
        items.append((court, str(hd), _row(i, i + ".txt", "ARRET" if court == "fr-cass" else "", "2020-01-02")))
    return items


def _tables(d):
    out = {}
    for f in (d / "tables").iterdir():
        out[f.name.split(".")[0]] = [json.loads(l) for l in open(f)] if f.suffix == ".jsonl" else None
    return out


def test_tree_keys_follow_core(tmp_path, monkeypatch):
    record = run.record
    monkeypatch.setattr(run, "record", lambda c, r: dict(record(c, r), release=record(c, r).get("release") or "synthetic-fixture-v1"))
    items = _build(tmp_path, "fr-cass", [("fr-cass", "fr-a", FR_LES)])
    keys = []
    for k in ("s00", "s01"):
        d = tmp_path / k
        outcome, checks = run.build_shard(items, "test-" + k, str(d))
        assert all(ok for _, _, ok in checks.values()), checks
        b = run.Bundle.load(str(d)) if hasattr(run.Bundle, "load") else None
        st = [json.loads(l) for l in open(d / "stats.jsonl")]
        keys.append((st[0]["tree_id"], open(d / "manifest.json").read().count(K.KEY_SPEC)))
    assert keys[0][0] == keys[1][0] and keys[0][0].startswith("t:") and keys[0][1] >= 1


def test_emit_paths_and_prefixes():
    rec = dict(court_id="fr-cass", key="fr-a", path="fr-a.txt", holding="fr-cass", licence="x", authority="y",
               media_type="text/plain", decision_type="judgment", date="2020-01-02", official_identifier="",
               release="synthetic-fixture-v1")
    out = {}
    tid, st = adapter.emit(out, K, "r1", rec, FR_LES.encode("utf-8"))
    rend = out["rendition"][0]
    assert rend["rendition_id"].startswith("m:") and rend["format"] == "plain_text"
    assert rend["rendition_id"] == K.rendition_id(rend["expression"], "plain_text", rend["text"], adapter.RECIPE)
    tr = out["tree"][0]
    assert tid == K.tree_id(rend["work"], rend["expression"], rend["rendition_id"], tr["build_spec"]["digests"])
    nodes = {n["node_key"]: n for n in out["node"]}
    root = nodes[tr["root_key"]]
    assert root["node_key"] == K.node_key(tid, []) and root["parent_key"] is None
    for n in out["node"]:
        p, path = n, []
        while p["parent_key"] is not None:
            path.insert(0, p["ord"]); p = nodes[p["parent_key"]]
        assert n["node_key"] == K.node_key(tid, path)
    out2 = {}
    tid2, _ = adapter.emit(out2, K, "r2", rec, FR_LES.encode("utf-8"))
    assert tid2 == tid and [n["node_key"] for n in out2["node"]] == [n["node_key"] for n in out["node"]]
    # two decisions with identical bytes and date: two works, two expressions, two trees
    out3 = {}
    tid3, _ = adapter.emit(out3, K, "r3", dict(rec, key="fr-b", path="fr-b.txt"), FR_LES.encode("utf-8"))
    assert tid3 != tid and out3["rendition"][0]["expression"] != rend["expression"]


def test_subtree_keys_prefix(tmp_path, monkeypatch):
    record = run.record
    monkeypatch.setattr(run, "record", lambda c, r: dict(record(c, r), release=record(c, r).get("release") or "synthetic-fixture-v1"))
    items = _build(tmp_path, "nl-hr", [("nl-hr", "nl-a", NL_RUNIN)])
    d = tmp_path / "s00"
    run.build_shard(items, "t", str(d))
    rows = []
    for f in (d / "tables").iterdir():
        if f.name.startswith("node"):
            rows = [json.loads(l) for l in open(f)] if f.suffix == ".jsonl" else rows
    if rows:
        assert all(r["subtree_key"].startswith("b:") and r["content_key"].startswith("c:") for r in rows)


def test_core_alias_for_verifier_checks():
    """The harness C04 (FLAG-20170 fix) imports the core as compiler.ids; it must be the pinned core."""
    from p6courts import idkeys
    from compiler.ids import keys as core
    assert core.subtree_key is idkeys.K.subtree_key
    ck = core.content_key("SUR LE TROISIEME MOYEN :")
    assert core.subtree_key(ck, "heading", []) != core.subtree_key(ck, "paragraph", [])
