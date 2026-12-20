"""Identity core contract keys (compiler.ids @ pinned commit, fetched untracked by fetch_ids.sh)."""
import hashlib
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
ids = pytest.importorskip("compiler.ids.keys")
from glcv import checks                                       # noqa: E402
from glcv.bundle import Bundle                                # noqa: E402
from compiler.frontends.landact import adapter, idkeys        # noqa: E402
from compiler.frontends.landact.run import finish             # noqa: E402
from compiler.tests.landact.test_adapter import KEYLIST, YAML, rec   # noqa: E402


def build(items):
    out = {}
    stats = [adapter.emit(out, r, d, idkeys, "t") for r, d in items]
    blobs = out.pop("_blobs")
    out.pop("_seen", None)
    b = finish(Bundle(manifest={"key_spec": idkeys.REF_SPEC, "releasable": False, "run": "t"},
                      tables=out, blobs=blobs), idkeys)
    return b, stats


def test_pin_and_spec():
    assert idkeys.IDS_PIN == "97e42aad3cd9de74dd704ed90738f0651e7b2425" and idkeys.KEY_VERSION == "keys/1"
    assert idkeys.REF_SPEC.endswith("@" + idkeys.IDS_PIN)
    assert idkeys.recipe(adapter.PARSER) == "landact@" + adapter.PARSER.split("/", 1)[1]


def test_synthetic_vector():
    """Published counterexample vector (root is the empty path)."""
    h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
    r = ids.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = ids.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert ids.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"
    assert idkeys.node_key(t, [1]) == ids.node_key(t, [])
    assert idkeys.node_key(t, [1, 2, 1]) == ids.node_key(t, [2, 1])


@pytest.mark.parametrize("name,data", [("a1", KEYLIST), ("y1", YAML)])
def test_core_keys_in_output(name, data):
    b, [(tid, st)] = build([(rec(name), data)])
    res, _ = checks.run_all(b)
    bad = [(r["check"], r["examples"][:1]) for r in res if not r["ok"]]
    assert not bad, bad
    t = b.rows("tree")[0]
    sp = t["build_spec"]
    rend = ids.rendition_key(sp["expression"], "marked_text", [(b.rows("rendition")[0]["text"], "landact@" +
                                                                 adapter.PARSER.split("/", 1)[1])])
    assert t["rendition"] == rend
    assert tid == ids.tree_key(sp["work"], sp["expression"], rend, sp["digests"])
    nodes = b.rows("node")
    by = {n["node_key"]: n for n in nodes}
    root = [n for n in nodes if n["parent_key"] is None]
    assert len(root) == 1 and root[0]["node_key"] == ids.node_key(tid, []) == t["root_key"]

    def path(n):
        p = []
        while n["parent_key"] is not None:
            p.insert(0, n["ord"])
            n = by[n["parent_key"]]
        return p
    for n in nodes:
        assert n["node_key"] == ids.node_key(tid, path(n))
        assert n["content_key"].startswith("c:") and n["subtree_key"].startswith("b:")
    assert st["provisions"] >= 2


def test_line_reading_changes_tree_key_only_through_rules():
    (b1, [(t1, _)]), (b2, [(t2, _)]) = build([(rec("a1"), KEYLIST)]), build([(rec("a1", line_shim="pt_md"), KEYLIST)])
    assert t1 != t2
    d1, d2 = b1.rows("tree")[0]["build_spec"]["digests"], b2.rows("tree")[0]["build_spec"]["digests"]
    assert {k for k in d1 if d1[k] != d2[k]} == {"rules"}


def test_rerun_same_keys():
    a, _ = build([(rec("a1"), KEYLIST), (rec("y1"), YAML)])
    b, _ = build([(rec("a1"), KEYLIST), (rec("y1"), YAML)])
    ka = [(n["node_key"], n["content_key"], n["subtree_key"]) for n in a.rows("node")]
    kb = [(n["node_key"], n["content_key"], n["subtree_key"]) for n in b.rows("node")]
    assert ka == kb and len(set(k[0] for k in ka)) == len(ka)


def test_occurrences_feed_the_resolver_and_nodes_carry_no_provision_key():
    """KEYS_PIN keys/1: the parser hands over occurrences; only the resolver mints p: keys."""
    from compiler.ids import resolver, registry, crosswalk, lineage, tombstone
    b, [(tid, st)] = build([(rec("a1"), KEYLIST)])
    nodes = b.rows("node")
    assert not any("provision_key" in n for n in nodes)
    occ = b.rows("occurrence")
    provs = {n["node_key"]: n for n in nodes if n["kind"] == "provision"}
    assert len(occ) == len(provs) == st["provisions"] and {o["node"] for o in occ} == set(provs)
    th = b.rows("rendition")[0]["text"]
    data = b.blobs[th] if isinstance(b.blobs.get(th), bytes) else KEYLIST
    for o in occ:
        n = provs[o["node"]]
        assert o["tree_id"] == tid and o["address"] == "/".join(n["ext"]["path"])
        s, e = n["segments"][0][1], n["segments"][0][2]
        words = data[s:e]
        if o["label"]:
            assert o["label"] == n["label_raw"]
            words = words.split(o["label"].encode(), 1)[1]
        assert o["pexpr"] == ids.pexpr_key(words.decode("utf-8"))
    reg = registry.Registry()
    w = reg.mint("work", "first_seen", "g1")
    v = reg.mint("expression", "first_seen", "g1")
    rows = resolver.resolve(reg, crosswalk.Crosswalk(reg), lineage.Lineage(), tombstone.Tombstones(), "g1", w, v,
                            b.rows("tree")[0]["rendition"], [{k: o[k] for k in ("node", "address", "pexpr", "label")}
                                                             for o in occ], observed_at="2026-12-16T00:00:00Z")
    pks = [r["provision_key"] for r in rows if r.get("provision_key")]
    assert len(set(pks)) == len(occ) and all(p.startswith("p:") for p in pks)


def test_pexpr_matches_published_vector():
    """KEYS_PIN worked example: the en dash of estonia para-016 (bytes 10..13)."""
    data = "# § 16.\n\n\u2013\n".encode("utf-8")
    th = ids.text_key(data)
    assert th.startswith("6f345910")
    assert idkeys.pexpr_span(th, data, 10, 13) == \
        "e:e73adb8b72736737290b3d932619d39bd3f91fe3db8e9c09fb80d62533c96be4"
    assert idkeys.pexpr_span(th, data, 10, 13) == ids.pexpr_key("\u2013")


@pytest.mark.parametrize('parts', [0, 8])
def test_staging_requires_full_schema(tmp_path, monkeypatch, parts):
    from pathlib import Path
    from compiler.frontends.landact import run
    monkeypatch.setattr(run, 'keys', idkeys)
    d = tmp_path / 'schema' / 'core'
    if parts:
        d.mkdir(parents=True)
        for p in sorted((Path(idkeys._ROOT) / 'schema' / 'core').glob('*.txt'))[:parts]:
            (d / p.name).write_bytes(p.read_bytes())
    monkeypatch.setattr(idkeys, '_ROOT', str(tmp_path))
    # Missing build inputs must fail the batch, not become file-level errors.
    with pytest.raises(FileNotFoundError, match='schema/core'):
        run.emit_files({}, {}, [], 't', {}, [])
    with pytest.raises(FileNotFoundError, match='schema/core'):
        idkeys.build_spec_digests('staging-test', 't', [], '')
