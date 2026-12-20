"""Binding to compiler/ids (identity/1). Runs only when GLC_IDS names a checkout of compiler/ids."""
import os
import sys

import pytest

ROOT = os.environ.get("GLC_IDS")
pytestmark = pytest.mark.skipif(not ROOT, reason="GLC_IDS not set (compiler/ids not merged)")

from compiler.frontends.ee_git.run_bundle import build
from compiler.frontends.ee_git import ids_bind

PKG = os.path.dirname(ids_bind.__file__)


def _ids():
    import importlib
    import compiler
    extra = os.path.join(ROOT, "compiler")
    if extra not in list(compiler.__path__):     # unmerged checkout: add it as a portion
        compiler.__path__.append(extra)
    ids = importlib.import_module("compiler.ids")
    for m in ("keys", "canon", "registry"):
        importlib.import_module("compiler.ids." + m)
    return ids


def run(files):
    ids = _ids()
    b, _ = build(files, "test")
    reg = ids.registry.Registry()
    spec = ids_bind.build_spec(PKG, "ast/1")
    out = ids_bind.bind(b.tables, b.blobs.__getitem__, ids, reg, "p2-ee-test", spec)
    path = {t["tree_id"]: t["build_spec"]["digests"]["file"] for t in b.rows("tree")}
    prov = {path[n["tree_id"]]: out.node.get(n["node_key"], {}) for n in b.rows("node") if n["kind"] == "provision"}
    return out, prov, reg, b


FILES = [("seadused/demo/para-001.md", "# § 1. Pealkiri\n\nEsimene lõige.\n".encode()),
         ("seadused/demo/para-002.md", "# § 2. Teine\n\nTeine lõige.\n".encode()),
         ("seadused/other/para-001.md", "# § 1. Pealkiri\n\nEsimene lõige.\n".encode())]


def test_kinds_and_no_errors():
    out, prov, _, _ = run(FILES)
    assert out.errors == {}
    assert out.counts["minted_work"] == 2 and out.counts["minted_expression"] == 2
    assert out.counts["minted_provision"] == 3 and out.counts["trees"] == 3 and out.counts["nodes"] == 9
    for t in out.tree.values():
        assert [t[k][:2] for k in "qmtwx"] == ["q:", "m:", "t:", "w:", "x:"]
    for p in prov.values():
        assert p["n"].startswith("n:") and p["c"].startswith("c:") and p["b"].startswith("b:")
        assert p["e"].startswith("e:") and p["p"].startswith("p:")


def test_expression_key_is_words_not_address():
    _, prov, _, _ = run(FILES)
    a, b = prov["seadused/demo/para-001.md"], prov["seadused/other/para-001.md"]
    assert a["e"] == b["e"] and a["p"] != b["p"]
    assert prov["seadused/demo/para-002.md"]["e"] != a["e"]


def test_enacted_words_leave_out_label():
    ids = _ids()
    _, prov, _, _ = run(FILES[:1])
    want = ids.keys.pexpr_key("Pealkiri\nEsimene lõige.")
    assert prov["seadused/demo/para-001.md"]["e"] == want


def test_collision_not_minted_both_orders():
    pair = [("seadused/demo/para-%03d.md" % i, ("# § 1. T\n\n%d\n" % i).encode()) for i in (1, 2)]
    for rows in (pair, pair[::-1]):
        extra = ("seadused/demo/para-003.md", "# § 3. Kolmas\n\nx\n".encode())
        out, prov, _, _ = run(rows + [extra])
        assert "p" not in prov[pair[0][0]] and "p" not in prov[pair[1][0]]
        assert prov["seadused/demo/para-003.md"]["p"].startswith("p:")
        assert out.counts["pending_rows"] == 2 and out.counts["pending_groups"] == 1


def test_reversed_input_same_keys():
    _, a, ra, _ = run(FILES)
    _, b, rb, _ = run(FILES[::-1])
    assert a == b and ra.snapshot() == rb.snapshot()


def test_crlf_source_binds_through_replayed_text():
    out, _, _, b = run([("seadused/demo/para-001.md", b"# \xc2\xa7 1. T\r\n\r\nx\r\n")] + FILES[1:2])
    assert out.errors == {} and out.counts["trees"] == 2
    assert {t["method"] for t in b.rows("text")} == {"as_received"}


def test_text_not_replayed_from_source_is_an_identity_error():
    ids = _ids()
    b, _ = build(FILES[:2], "test")
    t0 = b.rows("text")[0]
    fake = "# § 1. Muu\n\nx\n".encode()
    fh = ids.keys.text_key(fake)
    b.blobs[fh] = fake
    t0_old = t0["text_sha256"]
    t0["text_sha256"] = fh
    for r in b.rows("rendition"):
        if r["text"] == t0_old:
            r["text"] = fh
    out = ids_bind.bind(b.tables, b.blobs.__getitem__, ids, ids.registry.Registry(), "g", ids_bind.build_spec(PKG, "ast/1"))
    assert out.errors == {"text_not_replayed": 1} and out.counts["trees"] == 1


def test_manifest_draft_validates():
    ids = _ids()
    import importlib
    store = importlib.import_module("compiler.store")
    for m in ("manifest", "canon"):
        importlib.import_module("compiler.store." + m)
    out, _, reg, _ = run(FILES)
    m = ids_bind.manifest_draft(ids, store, out, reg, "p2-ee-test", "ast/1", "ee_git@1", "0" * 40,
                                "a" * 64, "b" * 64, "statute text")
    assert m["units"]["ee"]["counts"]["minted_provision"] == 3


def test_text_labels_located_counted_labels_kept_apart():
    out, _, _, _ = run(FILES + [("seadused/demo/para-004.md", "Ilma pealkirjata tekst.\n".encode())])
    assert out.counts.get("label_not_located", 0) == 0
    assert out.counts.get("label_counted", 0) == out.counts["provisions"] - 3
