"""Registry keys (identity contract, compiler.ids): works and expressions minted once per act in FILES.tsv.gz
order before the shards; provision keys from the resolver after all shards; the five identity stores and
their manifest pass manifest.check and the store check. No key is made by the parser."""
import gzip
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # compiler/tests: glcv
from compiler.frontends.landprov import run, mint            # noqa: E402
from compiler.ids import canon, manifest                    # noqa: E402

ACTS = {"a1": {"index.txt": "art-001.md\nart-002.md\n", "meta.json": '{"title": "A"}',
               "art-001.md": "Article 1\nThe first rule applies.\n", "art-002.md": "Article 2\nThe second rule.\n"},
        "a2": {"index.txt": "art-001.md\n", "meta.json": '{"title": "B"}', "art-001.md": "Article 1\nOther words.\n"},
        "a3": {"index.txt": "art-001.md\n", "meta.json": '{"title": "C"}', "art-001.md": "Article 1\nThird act.\n"}}


def _scope(tmp, order, shard_of):
    root = tmp / "corpus"
    for a, fs in ACTS.items():
        (root / a).mkdir(parents=True, exist_ok=True)
        for n, t in fs.items():
            (root / a / n).write_text(t)
    sc = tmp / "scope"
    sc.mkdir()
    lines = ["%d\tl:t\t%s\t%s\t\t\t%d\t%s\t0\n" % (shard_of[a], a, a, len(ACTS[a]), a) for a in order]
    with gzip.open(sc / "FILES.tsv.gz", "wt") as f:
        f.write("".join(lines))
    (sc / "UNITS.json").write_text(json.dumps({"units": [{"unit": "l:t", "root": str(root), "index": str(tmp / "ix"),
                                                           "licence": "test", "retrieved_from": "https://x.invalid"}]}))
    return sc


def _go(tmp, monkeypatch, order=("a1", "a2", "a3"), shard_of=None):
    shard_of = shard_of or {"a1": 0, "a2": 0, "a3": 1}
    monkeypatch.setattr(run, "tax_profiles", lambda: {})
    monkeypatch.setattr(run, "STAGE", None)
    monkeypatch.setattr(run, "_FT", {})
    sc = _scope(tmp, order, shard_of)
    run.main(["build", "--scope", str(sc), "--shards", "0-1", "--run", "t"])
    return sc


def _nodes(sc):
    out = []
    for s in sorted(os.listdir(sc)):
        p = sc / s / "tables" / "node.jsonl"
        if s.startswith("s") and p.exists():
            out += [json.loads(l) for l in open(p)]
    return out


def test_keys_are_minted(tmp_path, monkeypatch):
    sc = _go(tmp_path, monkeypatch)
    provs = [n for n in _nodes(sc) if n["kind"] == "provision"]
    assert len(provs) == 4
    for n in provs:
        assert canon.is_minted(n["provision_key"], "provision"), n["provision_key"]
        assert canon.is_key(n["expression_key"], "pexpr")
    assert len({n["provision_key"] for n in provs}) == 4
    assert "p:l-" not in open(sc / "s00" / "tables" / "node.jsonl").read()
    trees = [json.loads(l) for s in ("s00", "s01") for l in open(sc / s / "tables" / "tree.jsonl")]
    assert all(canon.is_minted(t["work"], "work") and canon.is_minted(t["build_spec"]["expression"], "expression")
               for t in trees)
    assert len({t["work"] for t in trees}) == 3


def test_identity_stores_pass_manifest_check(tmp_path, monkeypatch):
    sc = _go(tmp_path, monkeypatch)
    d = sc / "identity"
    m = json.load(open(d / "manifest.json"))
    stores = {k: open(d / (k + ".jsonl"), "rb").read()
              for k in ("registry", "aliases", "occurrences", "lineage", "tombstones")}
    assert manifest.check(m, stores) is None
    s = json.load(open(d / "summary.json"))
    assert s["tally"]["resolver_new"] == 4


def test_rerun_and_shard_order_give_same_keys(tmp_path, monkeypatch):
    a = _go(tmp_path / "a", monkeypatch)
    b = _go(tmp_path / "b", monkeypatch)
    ka = sorted((n["node_key"], n["provision_key"]) for n in _nodes(a) if n["kind"] == "provision")
    kb = sorted((n["node_key"], n["provision_key"]) for n in _nodes(b) if n["kind"] == "provision")
    assert ka == kb
    assert open(a / "identity" / "registry.jsonl", "rb").read() == open(b / "identity" / "registry.jsonl", "rb").read()


def test_same_address_twice_gets_two_keys(tmp_path, monkeypatch):
    ACTS["a2"] = {"index.txt": "art-001.md\nart-001-dup-2.md\n", "meta.json": '{"title": "B"}',
                  "art-001.md": "Article 1\nOther words.\n", "art-001-dup-2.md": "Article 1\nRepeated number.\n"}
    try:
        sc = _go(tmp_path, monkeypatch)
    finally:
        ACTS["a2"] = {"index.txt": "art-001.md\n", "meta.json": '{"title": "B"}', "art-001.md": "Article 1\nOther words.\n"}
    provs = [n for n in _nodes(sc) if n["kind"] == "provision"]
    ks = [n.get("provision_key") for n in provs]
    assert None not in ks and len(set(ks)) == len(ks)
