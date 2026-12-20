import json

import pytest

from compiler.frontends.taxast import exporter, ids, importer
from compiler.frontends.taxast.importer import IntegrityError

from .conftest import make


def stored(rows):
    return [json.loads(json.dumps(r, ensure_ascii=False)) for r in rows]


def test_round_trip_bytes(tree):
    raw, src = tree
    r = importer.import_tree(raw, "xx/t.json", "S", src)
    assert exporter.dumps(exporter.export_imported(stored(r["nodes"]), src)) == raw


def test_round_trip_without_source_keeps_text_and_span(tree):
    raw, _ = tree
    r = importer.import_tree(raw, "xx/t.json", "S", None)
    assert r["tree"]["gaps"] == ["source_not_held"]
    assert exporter.dumps(exporter.export_imported(stored(r["nodes"]), None)) == raw


def test_round_trip_key_order_matters(tree):
    raw, src = tree
    r = importer.import_tree(raw, "xx/t.json", "S", src)
    rows = [json.loads(json.dumps(n, ensure_ascii=False, sort_keys=True)) for n in r["nodes"]]
    assert exporter.dumps(exporter.export_imported(rows, src)) != raw  # a sorted store would lose payload


def test_lost_field_is_detected(tree):
    raw, src = tree
    rows = stored(importer.import_tree(raw, "xx/t.json", "S", src)["nodes"])
    for n in rows:
        n["ext"].get("tax", {}).get("x", {}).pop("num_rows", None)
    assert exporter.dumps(exporter.export_imported(rows, src)) != raw


def test_tilde_ids_scoped_and_unique(tree):
    raw, src = tree
    r = importer.import_tree(raw, "xx/t.json", "S", src)
    occ = {}
    for n in r["nodes"]:
        t = n["ext"].get("tax", {})
        if "id" in t:
            k = ids.scoped_id("S", "xx/t.json", t["id"])
            assert k not in occ
            occ[k] = n["node_key"]
    assert ("S", "xx/t.json", "XX/T/\u00a71/1~2") in occ
    by_key = {n["node_key"]: n for n in r["nodes"]}
    for k, nk in occ.items():
        assert ("S", "xx/t.json", by_key[nk]["ext"]["tax"]["id"]) == k


def test_parent_child_agreement(tree):
    raw, src = tree
    rows = importer.import_tree(raw, "xx/t.json", "S", src)["nodes"]
    keys = {n["node_key"]: n for n in rows}
    up = json.loads(raw)["nodes"]
    pid = {n["id"]: n["parent"] for n in up}
    for n in rows:
        t = n["ext"].get("tax", {})
        if "seq" in t:
            p = keys[n["parent_key"]]
            assert (p["ext"]["tax"].get("id") if "seq" in p["ext"]["tax"] else None) == pid[t["id"]]
            assert n["path"][:-1] == p["path"]


def test_kinds_and_labels(tree):
    raw, src = tree
    rows = importer.import_tree(raw, "xx/t.json", "S", src)["nodes"]
    kinds = [(n["kind"], n["kind_native"]) for n in rows]
    assert kinds[0] == ("instrument", "taxast:act")
    assert ("provision", "section") in kinds and ("heading", "taxast:title") in kinds
    counted = [n for n in rows if n.get("label_source") == "counted" and n["kind"] == "paragraph"]
    assert counted and counted[0]["label_raw"] == ""


@pytest.mark.parametrize("plant,msg", [
    (lambda ns: ns + [dict(ns[0])], "duplicate id"),
    (lambda ns: [dict(ns[0], parent="nope")] + ns[1:], "not before it"),
    (lambda ns: [ns[1], ns[0]] + ns[2:], "not before it"),
    (lambda ns: [dict(ns[0], kind="clause")] + ns[1:], "unknown kind"),
    (lambda ns: [{k: v for k, v in ns[0].items() if k != "refs"}] + ns[1:], "base fields"),
])
def test_planted_integrity_faults(plant, msg):
    raw, src = make(plant)
    with pytest.raises(IntegrityError, match=msg):
        importer.import_tree(raw, "xx/t.json", "S", src)


def test_node_count_against_listing(tree):
    raw, src = tree
    with pytest.raises(IntegrityError, match="node count"):
        importer.import_tree(raw, "xx/t.json", "S", src, {"nodes": 4})


def test_source_bytes_must_match(tree):
    raw, src = tree
    with pytest.raises(IntegrityError, match="source bytes"):
        importer.import_tree(raw, "xx/t.json", "S", src + b" ")


def test_text_sha1_mismatch_quarantined_and_kept():
    raw, src = make(lambda ns: [dict(ns[0], text_sha1="da39a3ee5e6b4b0d3255bfef95601890afd80709")] + ns[1:])
    r = importer.import_tree(raw, "xx/t.json", "S", src)
    assert ("XX/T/\u00a71", "text_sha1_mismatch") in r["faults"]
    assert [f for f in r["faults"] if f[1] != "span_missing"] == [("XX/T/\u00a71", "text_sha1_mismatch")]
    assert exporter.dumps(exporter.export_imported(stored(r["nodes"]), src)) == raw


def test_span_out_of_range_kept_as_gap():
    raw, src = make(lambda ns: [dict(ns[0], span={"start": 0, "end": 10 ** 6})] + ns[1:])
    r = importer.import_tree(raw, "xx/t.json", "S", src)
    assert r["checks"]["XX/T/\u00a71"] == "unaligned"
    assert exporter.dumps(exporter.export_imported(stored(r["nodes"]), src)) == raw


def test_non_utf8_source_is_a_gap():
    raw, src = make(source="caf\u00e9 \u00a7 1 Scope\r\n(1) Income is taxed.\r\n(2) Re\u0301sumé items.\r\nThe rate is 20 %.\r\n")
    bad = src.replace("caf\u00e9".encode(), b"caf\xe9!")
    d = json.loads(raw)
    import hashlib
    d["source"]["sha256"] = hashlib.sha256(bad).hexdigest(); d["source"]["bytes"] = len(bad)
    raw2 = exporter.dumps(d)
    r = importer.import_tree(raw2, "xx/t.json", "S", bad)
    assert r["tree"]["gaps"][0].startswith("source_unaligned")
    assert r["tree"]["text"] is None
    assert exporter.dumps(exporter.export_imported(stored(r["nodes"]), bad)) == raw2


def test_span_text_rereads_through_alignment(tree):
    raw, src = tree
    r = importer.import_tree(raw, "xx/t.json", "S", src)
    assert r["checks"]["XX/T/\u00a71/1~2"] in ("T0", "T1")  # combining accent read as NFC
    # FLAG-20102: own words with no place in the source are a fault, not "no_span"
    assert r["checks"]["XX/T/\u00a72/t"] == "missing"
    assert ("XX/T/\u00a72/t", "span_missing") in r["faults"]


def test_empty_text_without_span_is_not_a_fault():
    raw, src = make(lambda ns: ns[:-1] + [dict(ns[-1], text="", text_sha1=importer.sha1_rule(""))])
    r = importer.import_tree(raw, "xx/t.json", "S", src)
    assert r["checks"]["XX/T/\u00a72/t"] == "no_span"
    assert not [f for f in r["faults"] if f[0] == "XX/T/\u00a72/t"]
    assert exporter.dumps(exporter.export_imported(stored(r["nodes"]), src)) == raw
