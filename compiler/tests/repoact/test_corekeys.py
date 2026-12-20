"""Identity core contract keys (compiler.ids @ pinned commit)."""
import os
import sys


HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from compiler.ids import keys as ids                         # noqa: E402
from glcv import checks                                       # noqa: E402
from glcv.bundle import Bundle                                # noqa: E402
from compiler.frontends.repoact import adapter, idkeys        # noqa: E402
from compiler.frontends.repoact.run import PIN, finish             # noqa: E402
from compiler.tests.repoact.test_repoact import FI, YAML, rec   # noqa: E402


def build(items):
    out = {}
    stats = [adapter.emit(out, r, d, idkeys, "t") for r, d in items]
    blobs = out.pop("_blobs")
    out.pop("_seen", None)
    b = finish(Bundle(manifest={"key_spec": idkeys.REF_SPEC, "releasable": False, "run": "t"},
                      tables=out, blobs=blobs), idkeys)
    return b, stats


def test_pin_and_spec():
    assert idkeys.IDS_PIN == "3cc461450a9f9aa1f05f74bb4c2c2304caea2fed"
    assert idkeys.REF_SPEC.endswith("@" + idkeys.IDS_PIN)
    assert PIN["ids"] == idkeys.IDS_PIN
    assert PIN["glcv"] == "f523c07910aa38355e7dbeb3f8383a3e51081e3f"
    assert PIN["store"] == "9cbbe02804ca43399b90903fc1541a7e58eb71b1"


def test_synthetic_vector():
    """Counterexample vector published for B1.5 (root is the empty path)."""
    import hashlib
    h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
    r = ids.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = ids.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert ids.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"
    assert idkeys.node_key(t, [1]) == ids.node_key(t, [])
    assert idkeys.node_key(t, [1, 2, 1]) == ids.node_key(t, [2, 1])


def test_core_keys_in_output():
    b, [(tid, st)] = build([(rec("cz1"), YAML)])
    res, _ = checks.run_all(b)
    bad = [(r["check"], r["examples"][:1]) for r in res if not r["ok"]]
    assert not bad, bad
    t = b.rows("tree")[0]
    sp = t["build_spec"]
    rend = idkeys.rendition_id(sp["expression"], b.rows("rendition")[0]["text"], adapter.PARSER)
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
    assert st["provisions"] == 3


def test_rerun_same_keys():
    a, _ = build([(rec("fi1"), FI), (rec("cz1"), YAML)])
    b, _ = build([(rec("fi1"), FI), (rec("cz1"), YAML)])
    ka = [(n["node_key"], n["content_key"], n["subtree_key"]) for n in a.rows("node")]
    kb = [(n["node_key"], n["content_key"], n["subtree_key"]) for n in b.rows("node")]
    assert ka == kb and len(set(k[0] for k in ka)) == len(ka)


def test_keys_pin_examples():
    """Every worked example of KEYS_PIN.md (keys/1), called through this family's wrappers."""
    import hashlib
    h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
    r = ids.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    assert r == "m:94430454d277461cc6675fb8adeb776aba03c93aac481380032ae97342aa576b"
    spec = {s: h(s) for s in ("schema", "adapter", "rules", "labels")}
    t = idkeys.tree_id("w", "e", r, spec)
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert idkeys.node_key(t, [1]) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"
    assert idkeys.node_key(t, [1, 1]) == "n:57259d8190e30cb35948bd7bf44db410cccf30aeca44de427bd2345d43200d43"
    assert idkeys.node_key(t, [1, 1, 1]) == "n:114b3e3ecb2897d5637e7f27276485bf32b9a8c0a3c22e71f32c7fa598ee0fd0"
    assert idkeys.node_key(t, [1, 2]) == "n:2021d8142abae8d194dfd294aee8aec905b9830691403c4113f3f1acdc7bd84b"
    e = "e:0b5937213c5fc0a226d68dc33c52094f95006bd5375ff44451cd3cca3783ff46"
    assert idkeys.pexpr_key("  The  tax\u00a0is\n10 %. ") == idkeys.pexpr_key("The tax is 10 %.") == e
    data = "# § 16.\n\n\u2013\n".encode("utf-8")
    th = ids.text_key(data)
    assert th == "6f3459104b73dbe5c825827b1e66e2a356b277f661a539f20d36eed3ac947911"
    r2 = ids.rendition_key("x:0000002e1", "marked_text", [(th, "identity@1")])
    assert r2 == "m:ce7df7b67dbea59613b8502e2465aacfd61ced2cb4a2e4ee96d44aac7b34658b"
    t2 = idkeys.tree_id("w:00000017b", "x:0000002e1", r2, spec)
    assert t2 == "t:2b674a42acd685c8f6af61891c9d2f3af71a7f9c226bd29215617777e5a14e70"
    assert idkeys.node_key(t2, [1]) == "n:7f227186c49bfbba9abe0cc33666f0c7d7c7210232aa49fb8d6d0a6af838acd9"
    assert idkeys.node_key(t2, [1, 1]) == "n:f42a88995e9bfeb66e3154b2e98723725d3e421f219a3b75f69982ae076667e2"
    en = ids.enacted_text({th: data}, [(th, 10, 13)])
    assert idkeys.pexpr_key(en) == "e:e73adb8b72736737290b3d932619d39bd3f91fe3db8e9c09fb80d62533c96be4"


def test_build_spec_exactly_four():
    d = idkeys.build_spec_digests(adapter.IMPL, adapter.PARSER, adapter.RULE_FILES, adapter.LABEL_SPEC)
    assert set(d) == {"schema", "adapter", "rules", "labels"} == set(ids.BUILD_SPEC_FIELDS)
    assert all(len(v) == 64 and int(v, 16) >= 0 for v in d.values())


def test_pexpr_on_provisions():
    b, _ = build([(rec("cz1"), YAML)])
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert prov and all(n["ext"]["pexpr"].startswith("e:") for n in prov)
