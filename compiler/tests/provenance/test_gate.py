"""pf-gate/1: a record without the keys is refused, a good one is accepted; Lean / SMT marks; modes."""
import json
import os

import pytest

from compiler.provenance import gate
from compiler.provenance.model import INVALID, RESOLVED, record_digest
from compiler.provenance.produce import lean_mark, place_for, record, smt_mark

from .fixture import RELEASE, FixtureSource, node, real_nodes

NODES, CASES = real_nodes()
PROV = CASES["value_only"]["spans"][0][0]


def setup():
    src = FixtureSource([node(NODES, "national", PROV)])
    p = place_for(src, src.key("national", PROV), "national", "ro", start=0, end=40)
    return src, p


def test_record_without_keys_is_refused_and_good_one_accepted():
    src, p = setup()
    good = record("lean_theorem", "National.DefRO.par_jump_d40430729c70", "glc@0:formal/DefRO.lean", "0" * 64, RELEASE, [p])
    v = gate.check_record(good, src)
    assert v["ok"] and v["status"] == RESOLVED
    legacy = {"theorem": "National.DefRO.par_jump_d40430729c70", "provision": PROV, "text_sha256": p["text_sha256"]}
    v = gate.check_record(legacy, src)
    assert not v["ok"] and v["status"] == INVALID
    for k in ("provision_key", "quote_key", "snapshot", "quote_sha256", "span"):
        bad = dict(good, places=[{x: y for x, y in p.items() if x != k}])
        v = gate.check_record(bad, src)
        assert not v["ok"] and v["status"] == INVALID, k
    assert "missing:quote_key" in gate.missing_keys(dict(good, places=[{x: y for x, y in p.items() if x != "quote_key"}]))
    assert gate.missing_keys(good) == []


def test_counted_error_has_one_witness():
    src, p = setup()
    e = record("counted_error", "r:" + "a" * 32, "ledger", "0" * 64, RELEASE, [dict(p, role="context")])
    assert not gate.check_record(e, src)["ok"]
    assert gate.check_record(dict(e, places=[p]), src)["ok"]


def test_lean_marks_and_sidecar(tmp_path):
    src, p = setup()
    rec = record("lean_theorem", "National.DefRO.par_jump_d40430729c70", "glc@0:formal/DefRO.lean", "0" * 64, RELEASE, [p])
    f = tmp_path / "DefRO.lean"
    f.write_text("namespace National.DefRO\n%s\ntheorem par_jump_d40430729c70 : True := trivial\nend National.DefRO\n" % lean_mark(rec))
    (tmp_path / "DefRO.lean.prov.jsonl").write_text(json.dumps(rec, ensure_ascii=False) + "\n")
    v = gate.check_artefact(str(f), src)
    assert v["ok"], v["reasons"]
    f.write_text(f.read_text() + "theorem other : True := trivial\n")               # an unmarked theorem
    v = gate.check_artefact(str(f), src)
    assert not v["ok"] and any("other" in r for r in v["reasons"])
    g = tmp_path / "Bare.lean"
    g.write_text("theorem t : 1 = 1 := rfl\n")
    assert not gate.check_artefact(str(g), src)["ok"]
    h = tmp_path / "Mark.lean"
    h.write_text("-- glc-prov: sha256:%s\ntheorem t : 1 = 1 := rfl\n" % ("a" * 64))         # mark without its record
    assert not gate.check_artefact(str(h), src)["ok"]
    m = tmp_path / "Lemmas.lean"
    m.write_text("-- glc-prov: method\ntheorem helper : 1 = 1 := rfl\n")
    assert gate.check_artefact(str(m), src)["status"] == gate.METHOD
    assert not gate.check_artefact(str(m), src)["ok"]                                # never admitted as law
    assert gate.check_artefact(str(m), src, allow_method=True)["ok"]
    assert record_digest(rec) in lean_mark(rec)
    v = gate.check_declaration(str(f), "par_jump_d40430729c70", src)
    assert v["ok"]
    assert not gate.check_declaration(str(f), "other", src)["ok"]
    assert gate.check_declaration(str(m), "helper", src)["status"] == gate.METHOD


def test_smt_header(tmp_path):
    src, p = setup()
    rec = record("z3_check", "abc#1", "glc@0:formal/z3/a.smt2", "0" * 64, RELEASE, [p])
    f = tmp_path / "a.smt2"
    f.write_text(smt_mark(rec) + "\n(declare-const x Int)\n(check-sat)\n", encoding="utf-8")
    assert gate.check_artefact(str(f), src)["ok"]
    f.write_text("; source: Estonia s 62\n(declare-const x Int)\n(check-sat)\n")
    assert not gate.check_artefact(str(f), src)["ok"]


def test_modes(tmp_path, monkeypatch):
    log = tmp_path / "log.jsonl"
    mf = tmp_path / "mode.json"
    monkeypatch.setattr(gate, "LOG", str(log))
    monkeypatch.setattr(gate, "MODE_FILE", str(mf))
    reg = str(tmp_path / "register.tsv.gz")                                            # K17: modes govern legacy artefacts
    monkeypatch.setattr(gate, "LEGACY_DEFAULT", reg)
    old = [("lean_name", "x")]
    gate.write_register(reg, old)
    bad = dict(ok=False, status=INVALID, reasons=["missing:provision_key"])
    assert gate.mode("proof-intake") == "report"                                       # no mode file: report
    assert gate.decide("proof-intake", "x", bad, identities=old)[0] is True
    mf.write_text(json.dumps({"default": "report", "gates": {"proof-intake": "enforce"}}))
    assert gate.decide("proof-intake", "x", bad, identities=old)[0] is False
    assert gate.decide("error-admit", "x", bad, identities=old)[0] is True
    assert gate.decide("proof-intake", "x", dict(ok=True, status=RESOLVED, reasons=[]), identities=old)[0] is True
    lines = [json.loads(l) for l in log.read_text().splitlines()]
    assert [l["mode"] for l in lines] == ["report", "enforce", "report", "enforce"]


def test_trace_scan_from_compile_inventory(tmp_path):
    from compiler.provenance.scan import NoStore, scan
    src, p = setup()
    rec = record("lean_theorem", "T.good", "glc@0:Good.lean", "0" * 64, RELEASE, [p])
    good = tmp_path / "Good.lean"
    good.write_text("%s\ntheorem good : True := trivial\n" % lean_mark(rec))
    (tmp_path / "Good.lean.prov.jsonl").write_text(json.dumps(rec, ensure_ascii=False) + "\n")
    bare = tmp_path / "Bare.lean"
    bare.write_text("theorem bare : True := trivial\n")
    inv = tmp_path / "status.jsonl"
    inv.write_text("\n".join(json.dumps({"path": str(f), "kind": "lean-loose", "status": s})
                             for f, s in ((good, "pass"), (bare, "pass"), (tmp_path / "Gone.lean", "fail"))) + "\n")
    out = tmp_path / "trace.jsonl"
    s = scan(None, src, inventory=str(inv), out=str(out), registries=[])
    assert s["artefacts"] == 3 and s["failed"] == 2 and s["verified_compiled_and_resolved"] == 1
    assert s["by_status"]["GONE"] == 1 and s["places"] == {"RESOLVED": 1}
    rows = [json.loads(l) for l in out.read_text().splitlines()]
    assert [r["verified"] for r in rows] == [True, False, False]
    s = scan(None, NoStore(), inventory=str(inv), registries=[])   # no store yet: presence still counted
    assert s["with_record"] == 1 and s["verified_compiled_and_resolved"] == 0
    side = tmp_path / "reg.prov.jsonl"                               # a registry row (sealed file: no mark, no sidecar)
    rec2 = record("lean_theorem", "T.bare", "glc@0:sub/Bare.lean", "0" * 64, RELEASE, [p])
    side.write_text(json.dumps(rec2, ensure_ascii=False) + "\n")
    bare_rel = str(bare).replace(str(tmp_path), "").lstrip("/")
    rec2["artefact"]["file"] = "glc@0:" + bare_rel
    side.write_text(json.dumps(rec2, ensure_ascii=False) + "\n")
    s = scan(None, src, inventory=str(inv), registries=[str(side)])
    assert s["verified_compiled_and_resolved"] == 2


def test_confirm_over_registered_records():
    from compiler.provenance.scan import confirm
    src, p = setup()
    good = record("lean_theorem", "T.good", "f", "0" * 64, RELEASE, [p])
    bad = record("lean_theorem", "T.bad", "f", "0" * 64, RELEASE, [dict(p, quote_sha256="0" * 64)])
    s = confirm(src, records=[good, bad])
    assert s["records"] == 2 and s["by_status"] == {"RESOLVED": 1, "INVALID": 1} and s["share_resolved"] == 0.5
    assert confirm(src, records=[good, bad], unit="xx")["records"] == 0


def test_malformed_records_are_invalid_and_never_stop_a_run(tmp_path):
    from compiler.provenance.scan import confirm, scan
    src, p = setup()
    good = record("lean_theorem", "T.good", "f", "0" * 64, RELEASE, [p])
    bad = [dict(good, artefact="T.x"), dict(good, artefact=["T.x"]), dict(good, artefact={"kind": ["z3_check"], "id": 7, "file": 7}),
           dict(good, places=5), dict(good, places="p:1"), dict(good, places=[dict(p, span=5)])]
    for r in bad:
        assert gate.check_record(r, src)["status"] == INVALID, r
    assert confirm(src, records=bad + [good])["by_status"] == {"INVALID": len(bad), "RESOLVED": 1}
    f = tmp_path / "Good.lean"
    f.write_text("%s\ntheorem good : True := trivial\n" % lean_mark(good))
    (tmp_path / "Good.lean.prov.jsonl").write_text("".join(json.dumps(r) + "\n" for r in [good] + bad))
    s = scan(str(tmp_path), src, registries=[])
    assert s["artefacts"] == 1 and s["failed"] == 1


def test_a_run_that_stops_keeps_the_last_complete_output(tmp_path, monkeypatch):
    from compiler.provenance import scan
    src, p = setup()
    good = record("lean_theorem", "T.good", "f", "0" * 64, RELEASE, [p])
    out = tmp_path / "rows.jsonl"
    scan.confirm(src, records=[good, good], out=str(out))
    whole, calls = out.read_text(), []

    def stops(rec, s):
        calls.append(rec)
        if len(calls) == 2:
            raise OSError("index unreadable")
        return gate.check_record(rec, s)
    monkeypatch.setattr(scan, "check_record", stops)
    with pytest.raises(OSError):
        scan.confirm(src, records=[good, good], out=str(out))
    assert len(calls) == 2 and out.read_text() == whole and os.listdir(tmp_path) == ["rows.jsonl"]


def test_places_by_reference_transitive():
    from compiler.provenance.scan import confirm
    src, p = setup()
    main = record("lean_theorem", "NatLaw.RO.ro_date_law", "f", "0" * 64, RELEASE, [p])
    helper = dict(record("lean_theorem", "NatLaw.RO.date_chunk0", "f", "0" * 64, RELEASE, []),
                  k3={"places_by_reference": "NatLaw.RO.ro_date_law"})
    helper2 = dict(record("lean_theorem", "NatLaw.RO.date_count", "f", "0" * 64, RELEASE, []),
                   places_by_reference="NatLaw.RO.date_chunk0")                        # a reference to a reference
    src.records = [main, helper, helper2]
    assert gate.check_record(helper, src)["ok"] and gate.check_record(helper2, src)["ok"]
    bad_main = dict(main, places=[dict(p, quote_sha256="0" * 64)])
    src.records = [bad_main, helper, helper2]
    v = gate.check_record(helper2, src)
    assert not v["ok"] and v["status"] == "INVALID"                                   # a reference passes only if its target does
    src.records = [helper, helper2]
    assert gate.check_record(helper, src)["status"] == "MISSING"
    loop = dict(record("lean_theorem", "A", "f", "0" * 64, RELEASE, []), places_by_reference="B")
    loop2 = dict(record("lean_theorem", "B", "f", "0" * 64, RELEASE, []), places_by_reference="A")
    src.records = [loop, loop2]
    assert gate.check_record(loop, src)["status"] == "INVALID"
    both = dict(main, places_by_reference="X")
    assert not gate.check_record(both, src)["ok"]
    err = dict(record("counted_error", "r:x", "ledger", "0" * 64, RELEASE, []), places_by_reference="NatLaw.RO.ro_date_law")
    assert not gate.check_record(err, src)["ok"]
    src.records = [main, helper, helper2]
    s = confirm(src, records=[helper2, helper, main])
    assert s["by_status"] == {"RESOLVED": 3} and s["references"] == 2


def test_deferred_references_take_target_status():
    from compiler.provenance.scan import resolve_references
    st = {"Main": "RESOLVED", "Bad": "INVALID"}
    d = [["H1", "Main", "f", "lean_theorem"], ["H2", "H1", "f", "lean_theorem"], ["H3", "Bad", "f", "lean_theorem"],
         ["H4", "Gone", "f", "lean_theorem"], ["L1", "L2", "f", "lean_theorem"], ["L2", "L1", "f", "lean_theorem"]]
    assert [s for _, _, s in resolve_references(st, d)] == ["RESOLVED", "RESOLVED", "INVALID", "MISSING", "INVALID", "INVALID"]
