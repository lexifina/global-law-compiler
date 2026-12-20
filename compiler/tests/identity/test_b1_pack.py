"""B1 pack: two runs equal byte for byte, keys recomputed without the core, refusals by code."""
import hashlib
import json
import os
import struct

import pytest

from compiler.ids import keys as K, manifest, spans
from compiler.ids.canon import IdentityError

from . import b1_pack as P

B32, PRE = "0123456789abcdefghjkmnpqrstvwxyz", {"work": "w", "expression": "x", "provision": "p"}
COMMIT = "0" * 40


def dg(domain, parts):
    """The hash rule of the contract, written here from its text: not imported from the core."""
    d = domain.encode("ascii")
    h = hashlib.sha256(b"glc-hash/1\x00" + struct.pack(">I", len(d)) + d + struct.pack(">I", len(parts)))
    for p in parts:
        b = str(p).encode("ascii") if type(p) is int else p.encode("utf-8")
        h.update(struct.pack(">Q", len(b)) + b)
    return h.hexdigest()


def files(root):
    out = {}
    for d, _, names in os.walk(root):
        for f in names:
            with open(os.path.join(d, f), "rb") as fh:
                out[os.path.relpath(os.path.join(d, f), root)] = fh.read()
    return out


def corpus(tmp_path, changed=None):
    for a in P.ACTS:
        os.makedirs(tmp_path / "held" / "seadused" / a)
        (tmp_path / "held" / P.path_of(a)).write_bytes(P.TEXT + (b"x" if a == changed else b""))
        (tmp_path / "held" / "seadused" / a / "README.md").write_text(
            "| [§ 16](para-016.md) |\n" if a in ("ees", "vks") else "| none |\n", encoding="utf-8")
    return str(tmp_path / "held")


def code(fn, *args):
    with pytest.raises(IdentityError) as e:
        fn(*args)
    return e.value.code


def test_two_runs_and_a_reordered_run_write_the_same_bytes(tmp_path):
    held = corpus(tmp_path)
    a, b, c = (str(tmp_path / n) for n in "abc")
    P.main(["--corpus", held, "--commit", COMMIT, "--out", a])
    P.main(["--corpus", held, "--commit", COMMIT, "--out", b])
    assert P.read_corpus(held) == {"ees": 1, "vks": 1}
    P.write(c, COMMIT, held, {"ees": 1, "vks": 1}, acts=P.ACTS[::-1])
    assert files(a) == files(b) == files(c) and len(files(a)) == 19
    stores = {n: files(a)["core/identity/%s.bin" % n] for n in manifest.STORES}
    manifest.check(json.loads(files(a)["core/identity/manifest.json"]), stores)
    assert json.loads(files(a)["bundle.json"])["rows"] == {
        "acquisition": 7, "crosswalk": 7, "node": 14, "provision": 7, "rendition": 7, "source": 1,
        "stated_count": 2, "text": 1, "tree": 7}


def test_keys_are_recomputed_from_the_written_rules():
    t, stores, man = P.rows()
    spec = [P.SPEC[f] for f in ("schema", "adapter", "rules", "labels")]
    pexpr = "e:" + dg("pexpr", ["\u2013"])
    c_prov, c_root = "c:" + dg("content", ["# \u00a7 16. \u2013"]), "c:" + dg("content", [""])
    b_prov = "b:" + dg("subtree", [c_prov, "provision", "read"])
    b_root = "b:" + dg("subtree", [c_root, "instrument", "read", "provision", b_prov])
    for i, tree in enumerate(t["tree"]):
        m, root, prov, p = t["rendition"][i], t["node"][2 * i], t["node"][2 * i + 1], t["provision"][i]
        assert m["rendition_id"] == "m:" + dg("rendition", [m["expression"], "marked_text", P.SHA, "identity@1"])
        assert tree["tree_id"] == "t:" + dg("tree", [tree["work"], tree["expression"], m["rendition_id"]] + spec)
        assert root["node_key"] == tree["root_key"] == "n:" + dg("node", [tree["tree_id"]])
        assert prov["node_key"] == p["node_key"] == "n:" + dg("node", [tree["tree_id"], 1])
        assert (prov["content_key"], prov["subtree_key"], p["pexpr"]) == (c_prov, b_prov, pexpr)
        assert (root["content_key"], root["subtree_key"]) == (c_root, b_root)
        assert root["segments"] == [[P.SHA, 0, 14, None]] and prov["segments"] == [[P.SHA, 0, 13, None]]
        assert prov["parent_key"] == root["node_key"] and P.TEXT[13:].strip() == b""
    assert len({r["provision_key"] for r in t["provision"]}) == len({r["tree_id"] for r in t["tree"]}) == 7
    assert {r["text_sha256"] for r in t["text"]} == {P.SHA} and len({r["pexpr"] for r in t["provision"]}) == 1
    prev, reg = "0" * 64, [json.loads(ln) for ln in stores["registry"].splitlines()]
    for n, row in enumerate(reg, 1):
        body = json.dumps({k: v for k, v in row.items() if k != "hash"}, sort_keys=True, ensure_ascii=False,
                          separators=(",", ":"))
        assert (row["seq"], row["prev"], row["hash"]) == (n, prev, dg("registry-row", [body]))
        s, k = "", n
        while k:
            s, k = B32[k % 32] + s, k // 32
        assert row["key"] == PRE[row["kind"]] + ":" + s.rjust(7, "0") + dg("keycheck", [row["kind"], n])[:2]
        prev = row["hash"]
    assert [r["kind"] for r in reg] == ["work", "expression", "provision"] * 7
    assert {r["provision_key"] for r in t["provision"]} == {r["key"] for r in reg if r["kind"] == "provision"}
    assert man["manifest_id"] == "g:ed56e099c545e4715a40a0141ab298d1d8aaf18498645e6428a308e856833bf2"


def test_refusals_by_code(tmp_path):
    t, stores, man = P.rows()
    tree, th = t["tree"][0], P.SHA
    assert code(K.text_key, "e\u0301".encode("utf-8")) == "text_not_nfc"
    assert code(K.text_key, b"a\r\nb") == "text_line_ends"
    assert code(K.tree_key, tree["work"], tree["expression"], tree["rendition"],
                dict(P.SPEC, time="2026-12-16T00:00:00Z")) == "tree_key_field"
    assert code(K.node_key, tree["tree_id"], [0]) == "bad_ord"
    assert code(spans.check_span, (th, 0, 15), {th: P.TEXT}) == "span_out_of_range"
    assert code(spans.check_span, (th, 11, 13), {th: P.TEXT}) == "span_utf8_boundary"
    assert code(K.rendition_key, tree["expression"], "nonsense", [(th, "identity@1")]) == "bad_format"
    assert code(spans.text_record, P.TEXT, P.TEXT + b"x", "identity@1", "0" * 64, "as_received") == "identity_text"
    assert code(P.rows, P.ACTS + ("ees",)) == "b1_input"
    assert code(P.read_corpus, corpus(tmp_path, changed="nts")) == "b1_input"
    assert code(manifest.check, man, P.rows(P.ACTS[:6])[1]) == "manifest_mismatch"
