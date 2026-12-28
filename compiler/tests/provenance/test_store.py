"""StoreSource on a key store written in K1's layout (provenance-fix/bin/k1_global.publish, SPEC.md v1.1 section 9):
objects/<sha256>.parquet with roles provisions (one shard per level), aliases (one per scheme), snapshots, registry,
releases/<digest>.json (no g: prefix in the file name), CURRENT = g:<digest>; node texts from index folders."""
import hashlib
import json
import os

import pytest

pa = pytest.importorskip("pyarrow")
pq = pytest.importorskip("pyarrow.parquet")
pytest.importorskip("duckdb")

from compiler.provenance import store as store_mod  # noqa: E402
from compiler.provenance.model import AMBIGUOUS, INVALID, MISSING, RESOLVED  # noqa: E402
from compiler.provenance.produce import place_for, record  # noqa: E402
from compiler.provenance.resolver import resolve_key, resolve_record  # noqa: E402

from .fixture import FixtureSource, node, real_nodes  # noqa: E402

NODES, CASES = real_nodes()


def _obj(root, role, name, rows, objs):
    t = pa.Table.from_pylist(rows)
    tmp = os.path.join(root, "t.parquet")
    pq.write_table(t, tmp)
    h = hashlib.sha256(open(tmp, "rb").read()).hexdigest()
    os.replace(tmp, os.path.join(root, "objects", h + ".parquet"))
    objs.append({"role": role, "name": name, "sha256": h, "rows": len(rows)})


def build(tmp_path, fx):
    root = str(tmp_path / "store")
    os.makedirs(root + "/objects")
    os.makedirs(root + "/releases")
    objs = []
    occ = [dict(o, act_ident="h:x", act_basis="h", label_path="", line_start=1, line_end=2, flags="")
           for os_ in fx.occ.values() for o in os_]
    for o in occ:
        o.pop("official_url", None)
    _obj(root, "provisions", "provisions-national", occ, objs)
    _obj(root, "registry", "registry", [{"serial": i + 1, "provision_key": k, "address": a, "generation": "pf-1"}
                                        for i, (a, k) in enumerate(sorted(fx.registry.items()))], objs)
    al = [{"scheme": sch, "value": v, "provision_key": ks[0] if len(set(ks)) == 1 else None,
           "status": "resolved" if len(set(ks)) == 1 else "ambiguous", "candidates": None if len(set(ks)) == 1 else sorted(set(ks)),
           "level": "national", "unit": v.split("|")[0].split("/")[-1], "basis": "index"} for (sch, v), ks in fx.alias_rows.items()]
    al.append({"scheme": "ledger-key", "value": "r:" + "f" * 32, "provision_key": None, "status": "not_indexed", "candidates": None,
               "level": "jud", "unit": "x", "basis": "ledger:jud"})
    _obj(root, "aliases", "alias_prov", al, objs)
    _obj(root, "snapshots", "snapshots", [{"level": d["level"], "unit": d["unit"], "snapshot": s, "rows": 1}
                                          for s, d in fx.snaps.items() if d["level"] == "national"], objs)
    digest = "ab" * 32
    json.dump({"objects": objs, "generation": "pf-1", "key": "g:" + digest}, open(root + "/releases/%s.json" % digest, "w"))
    open(root + "/CURRENT", "w").write("g:%s\n" % digest)
    idx = tmp_path / "index"
    for n in fx.nodes:
        d = idx / n["level"] / n["unit"]
        d.mkdir(parents=True, exist_ok=True)
    for (level, unit) in {(n["level"], n["unit"]) for n in fx.nodes}:
        ns = [n for n in fx.nodes if (n["level"], n["unit"]) == (level, unit)]
        d = idx / level / unit
        pq.write_table(pa.Table.from_pylist([{"prov_id": n["prov_id"], "act_id": n["act_id"], "text": n["text"],
                                              "text_sha256": n["text_sha256"]} for n in ns]), str(d / "provisions.parquet"))
        pq.write_table(pa.Table.from_pylist([{"act_id": n["act_id"], "official_url": n["official_url"]} for n in ns]),
                       str(d / "acts.parquet"))
    extra = tmp_path / "extra.json"
    json.dump({u: {"idx-fix": {"snapshot": s}} for s, d in fx.snaps.items() if d["level"] == "idx-fix" for u in [d["unit"]]},
              open(extra, "w"))
    return root, str(idx), str(extra)


def test_store_source_in_k1_layout(tmp_path, monkeypatch):
    prov = "legislacao/aviso/1987/418822#art:3"
    fx = FixtureSource([node(NODES, "national", prov), node(NODES, "idx-fix", prov),
                        node(NODES, "national", "constitution#art:378a~2")])
    root, idx, extra = build(tmp_path, fx)
    monkeypatch.setattr(store_mod, "INDEX", {"national": idx + "/national/{unit}", "idx-fix": idx + "/idx-fix/{unit}"})
    monkeypatch.setattr(store_mod, "SNAPSHOTS_EXTRA", extra)
    src = store_mod.StoreSource(root=root)
    assert src.release == "g:" + "ab" * 32
    pk = fx.key("national", prov)
    p_nat = place_for(fx, pk, "national", "pt", chars=(0, 30))
    r = resolve_record(record("lean_theorem", "T.x", "f", "0" * 64, src.release, [p_nat]), src)
    assert r["status"] == AMBIGUOUS        # "º O Governo da República Port" occurs twice in the national text
    p_nat = place_for(fx, pk, "national", "pt", chars=(0, 30), span_basis="recorded")
    p_fix = place_for(fx, pk, "idx-fix", "pt", chars=(0, 20))
    r = resolve_record(record("lean_theorem", "T.x", "f", "0" * 64, src.release, [p_nat, p_fix]), src)
    assert r["status"] == RESOLVED, r
    assert r["places"][0]["official_url"] == node(NODES, "national", prov)["official_url"]
    k = resolve_key(pk, src)
    assert k["status"] == RESOLVED and k["node"]["prov_id"] == prov
    assert resolve_key("national/pt|" + prov, src)["provision_key"] == pk
    assert resolve_key("pt|" + prov, src)["provision_key"] == pk
    r = resolve_key("r:" + "f" * 32, src)
    assert r["status"] == MISSING and "not_indexed" in r["reasons"][0]
    assert resolve_key(pk[:-2] + "zz", src)["status"] in (MISSING, INVALID)
    assert src.addresses(pk) == [p_nat["address"]]
    deva = fx.key("national", "constitution#art:378a~2")
    assert resolve_key(deva, src)["node"]["unit"] == "in"


def test_parquet_side_table_registry(tmp_path, monkeypatch):
    rec = {"schema": "glc-prov/1", "artefact": {"kind": "counted_error", "id": "r:a"}, "places": [{"quote_key": "k:x"}]}
    f = tmp_path / "side.parquet"
    pq.write_table(pa.Table.from_pylist([{"key": "r:a", "record": json.dumps(rec)}, {"key": "r:b", "record": None}]), str(f))
    out = list(store_mod.iter_registry_records([str(f)]))
    assert out[0] == rec and out[1]["artefact"]["id"] == "r:b" and out[1]["places"] == []


def test_record_index(tmp_path, monkeypatch):
    monkeypatch.setattr(store_mod, "INDEX_CACHE", str(tmp_path / "cache"))
    recs = [{"artefact": {"file": "f", "id": 'N.a"b', "kind": "lean_theorem"}, "places": [], "schema": "glc-prov/1"},
            {"artefact": {"file": "f", "id": "N.c", "kind": "lean_theorem"}, "places": [], "schema": "glc-prov/1"}]
    f = tmp_path / "r.prov.jsonl"
    f.write_text("\n".join(json.dumps(r, sort_keys=True, separators=(",", ":"), ensure_ascii=False) for r in recs) + "\n",
                 encoding="utf-8")
    idx = store_mod.RecordIndex([str(f)])
    assert idx.get('N.a"b') == [recs[0]] and idx.get("N.c") == [recs[1]] and idx.get("N.x") == []
    assert store_mod.RecordIndex([str(f)]).get("N.c") == [recs[1]]             # second build from the offsets cache
    assert len(os.listdir(tmp_path / "cache")) == 1


def test_record_index_spaced_json(tmp_path, monkeypatch):
    monkeypatch.setattr(store_mod, "INDEX_CACHE", str(tmp_path / "cache"))
    f = tmp_path / "z3.prov.jsonl"
    rec = {"artefact": {"file": "q.smt2", "id": "ab12#file", "kind": "z3_check"}, "places": [], "schema": "glc-prov/1"}
    f.write_text(json.dumps(rec) + "\n", encoding="utf-8")                      # as the solver registry is written
    compact = store_mod.re.compile(rb'"artefact":\{[^{}]*?"id":"([^"]*)"')
    assert store_mod._file_offsets(str(f), compact, "id") == {}                 # what an older pattern left in the cache
    assert store_mod.RecordIndex([str(f)]).get("ab12#file") == [rec]


def test_file_index_spaced_json(tmp_path, monkeypatch):
    monkeypatch.setattr(store_mod, "INDEX_CACHE", str(tmp_path / "cache"))
    registry = tmp_path / "registry.jsonl"
    row = {"artefact": {"file": "acts/example.md"}}
    registry.write_text(json.dumps(row) + "\n", encoding="utf-8")
    assert store_mod.FileIndex([str(registry)]).get("example.md") == [row]
