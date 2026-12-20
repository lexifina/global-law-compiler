"""K17 (18 Dec 2026): the new-artefact rule. Every artefact not held at the recorded cutoff must resolve, whatever its
gate's mode; legacy artefacts keep the gate's mode. Planted failures must be refused, and the rule fails closed."""
import json
import os

from compiler.provenance import gate
from compiler.provenance.model import INVALID, RESOLVED
from compiler.provenance.produce import lean_mark, place_for, record, smt_mark

from .fixture import RELEASE, FixtureSource, node, real_nodes

NODES, CASES = real_nodes()
PROV = CASES["value_only"]["spans"][0][0]
GATES = {g: "report" for g in gate.GATES}


def setup():
    src = FixtureSource([node(NODES, "national", PROV)])
    p = place_for(src, src.key("national", PROV), "national", "ro", start=0, end=40)
    return src, p


def seal(tmp_path, monkeypatch, ids, gates=None, write_mode=True, policy=None):
    reg = str(tmp_path / "register.tsv.gz")
    sha = gate.write_register(reg, ids)
    mf = tmp_path / "mode.json"
    if write_mode:
        pol = {"mode": "enforce", "cutoff": "2026-12-18T09:00:00Z", "register": reg, "sha256": sha} if policy is None else policy
        mf.write_text(json.dumps({"default": "report", "gates": dict(GATES, **(gates or {})), "new_artefacts": pol}))
    elif mf.exists():
        mf.unlink()
    monkeypatch.setattr(gate, "MODE_FILE", str(mf))
    monkeypatch.setattr(gate, "LOG", str(tmp_path / "log.jsonl"))
    monkeypatch.setattr(gate, "LEGACY_DEFAULT", reg)
    return reg, sha


def lean_with_record(tmp_path, name, rec, stmt="1 = 1"):
    f = tmp_path / ("%s.lean" % name)
    f.write_text("%s\ntheorem %s : %s := rfl\n" % (lean_mark(rec), name, stmt))
    (tmp_path / ("%s.lean.prov.jsonl" % name)).write_text(json.dumps(rec, ensure_ascii=False) + "\n")
    return str(f)


def test_new_theorem_without_record_refused_legacy_reported(tmp_path, monkeypatch):
    src, _ = setup()
    old = tmp_path / "Old.lean"
    old.write_text("theorem old_one : 1 = 1 := rfl\n")
    seal(tmp_path, monkeypatch, gate.file_identities(str(old)))
    passes, line, v = gate.gate_artefact("proof-standard", "old", str(old), src)
    assert passes and not v["ok"] and line["mode"] == "report" and line["legacy"] == 1 and not line.get("refused")
    new = tmp_path / "New.lean"
    new.write_text("theorem new_one : 2 = 2 := rfl\n")                       # planted: a new theorem, no record
    passes, line, v = gate.gate_artefact("proof-standard", "new", str(new), src)
    assert not passes and line["refused"] and line["new_refused"] == 1 and line["mode"] == "enforce"
    assert "new since the cutoff 2026-12-18T09:00:00Z" in line["why"] and any("new_one" in r for r in line["reasons"])
    logged = [json.loads(x) for x in (tmp_path / "log.jsonl").read_text().splitlines()]
    assert [x.get("refused", False) for x in logged] == [False, True]


def test_new_theorem_planted_bad_records_refused_good_passes(tmp_path, monkeypatch):
    src, p = setup()
    seal(tmp_path, monkeypatch, [("lean_name", "Unrelated.thm")])
    good = record("lean_theorem", "N.fresh", "glc@0:fresh.lean", "0" * 64, RELEASE, [p])
    passes, line, v = gate.gate_artefact("proof-standard", "good", lean_with_record(tmp_path, "fresh", good), src)
    assert passes and v["ok"] and line["new"] == 1 and line["status"] == RESOLVED
    plants = {
        "quote_hash": dict(p, quote_sha256="0" * 64),                                   # quote hash of other bytes
        "span": dict(p, span=dict(p["span"], start=p["span"]["start"] + 1)),             # span moved by one byte
        "no_quote_key": {k: x for k, x in p.items() if k != "quote_key"},                # a required key missing
        "no_provision_key": {k: x for k, x in p.items() if k != "provision_key"},
        "other_key": dict(p, provision_key="p:" + "f" * 12),                            # a key the store never minted
        "snapshot": dict(p, snapshot="s:" + "0" * 64),                                  # a snapshot not registered
    }
    for i, (why, bad) in enumerate(sorted(plants.items())):
        name = "fresh_%d" % i
        rec = record("lean_theorem", "N." + name, "glc@0:%s.lean" % name, "0" * 64, RELEASE, [bad])
        passes, line, v = gate.gate_artefact("proof-standard", why, lean_with_record(tmp_path, name, rec), src)
        assert not passes and line["refused"] and not v["ok"], why


def test_statement_identity(tmp_path, monkeypatch):
    src, _ = setup()
    f = tmp_path / "T.lean"
    f.write_text("namespace A.B\ntheorem t1 : 1 = 1 := rfl\nend A.B\n")
    d = gate.lean_declarations(f.read_text())
    assert [(x["short"], x["full"]) for x in d] == [("t1", "A.B.t1")]
    seal(tmp_path, monkeypatch, gate.file_identities(str(f)))
    f.write_text("namespace A.B\n-- a note\ntheorem t1 : -- why\n  1 = 1 := by\n  rfl\nend A.B\n")    # new proof, same statement
    assert gate.gate_artefact("proof-standard", "proof", str(f), src)[0]
    assert gate.classify(gate.file_identities(str(f)))[0] is False
    f.write_text("namespace A.B\ntheorem t1 : 2 = 2 := rfl\nend A.B\n")                    # planted: new statement, old name
    passes, line, _ = gate.gate_artefact("proof-standard", "stmt", str(f), src)
    assert not passes and line["new_refused"] == 1
    f.write_text("theorem t1 : 1 = 1 := rfl\ntheorem t2 : 3 = 3 := rfl\n")                 # an old theorem plus a new one
    passes, line, _ = gate.gate_artefact("proof-standard", "mixed", str(f), src)
    assert not passes and line["new"] == 1 and line["legacy"] == 1 and any("t2" in r for r in line["reasons"])
    assert gate.gate_artefact("proof-standard", "decl", str(f), src, decl="t1")[0]            # the old one alone: report
    assert not gate.gate_artefact("proof-standard", "decl", str(f), src, decl="t2")[0]        # the new one alone: refused
    assert not gate.gate_artefact("proof-standard", "decl", str(f), src, decl="gone")[0]      # unknown declaration: new


def test_file_with_legacy_failure_and_new_resolving_theorem(tmp_path, monkeypatch):
    src, p = setup()
    f = tmp_path / "M.lean"
    f.write_text("theorem legacy_bad : 1 = 1 := rfl\n")
    seal(tmp_path, monkeypatch, gate.file_identities(str(f)))
    rec = record("lean_theorem", "fresh_ok", "glc@0:M.lean", "0" * 64, RELEASE, [p])
    f.write_text("theorem legacy_bad : 1 = 1 := rfl\n%s\ntheorem fresh_ok : 5 = 5 := rfl\n" % lean_mark(rec))
    (tmp_path / "M.lean.prov.jsonl").write_text(json.dumps(rec, ensure_ascii=False) + "\n")
    passes, line, v = gate.gate_artefact("proof-standard", "m", str(f), src)
    assert passes and not v["ok"] and line["new"] == 1 and line["new_refused"] == 0 and line["legacy"] == 1
    (tmp_path / "M.lean.prov.jsonl").write_text(json.dumps(dict(rec, places=[dict(p, quote_sha256="0" * 64)])) + "\n")
    assert not gate.gate_artefact("proof-standard", "m", str(f), src)[0]                    # planted: its record breaks
    f.write_text(f.read_text() + "-- glc-prov: sha256:%s\n" % ("a" * 64))                    # a mark with no record, no theorem
    (tmp_path / "M.lean.prov.jsonl").write_text(json.dumps(rec, ensure_ascii=False) + "\n")
    passes, line, _ = gate.gate_artefact("proof-standard", "m", str(f), src)
    assert not passes and any("has no record" in r for r in line["reasons"])


def test_smt_body_ignores_marks(tmp_path, monkeypatch):
    src, p = setup()
    f = tmp_path / "a.smt2"
    f.write_text("(declare-const x Int)\n(assert (> x 1))\n(check-sat)\n")
    seal(tmp_path, monkeypatch, gate.file_identities(str(f)))
    assert gate.gate_artefact("proof-standard", "smt", str(f), src)[0]                       # legacy, no record: report
    bad = record("z3_check", "abc#1", "glc@0:a.smt2", "0" * 64, RELEASE, [dict(p, quote_sha256="0" * 64)])
    f.write_text(smt_mark(bad) + "\n(declare-const x Int)\n(assert (> x 1))\n(check-sat)\n")
    assert gate.gate_artefact("proof-standard", "smt", str(f), src)[0]                       # a record added: still legacy
    f.write_text("(declare-const x Int)\n(assert (> x 2))\n(check-sat)\n")                   # planted: a changed check
    passes, line, _ = gate.gate_artefact("proof-standard", "smt", str(f), src)
    assert not passes and line["new_refused"] == 1
    good = record("z3_check", "abc#2", "glc@0:a.smt2", "0" * 64, RELEASE, [p])
    f.write_text(smt_mark(good) + "\n(declare-const x Int)\n(assert (> x 2))\n(check-sat)\n")
    assert gate.gate_artefact("proof-standard", "smt", str(f), src)[0]                       # new and resolving


def test_records_errors_and_producers(tmp_path, monkeypatch):
    src, p = setup()
    seal(tmp_path, monkeypatch, [("z3_id", "old#1"), ("error", "r:" + "a" * 32), ("z3_entry", "show.json#old")])
    bad_place = dict(p, quote_sha256="0" * 64)
    old_z3 = record("z3_check", "old#1", "f", "0" * 64, RELEASE, [bad_place])
    new_z3 = record("z3_check", "new#1", "f", "0" * 64, RELEASE, [bad_place])
    ok, line = gate.decide_parts("proof-standard", "r", [(gate.record_identities(old_z3), gate.check_record(old_z3, src))])
    assert ok and line["legacy"] == 1
    ok, line = gate.decide_parts("proof-standard", "r", [(gate.record_identities(x), gate.check_record(x, src)) for x in (old_z3, new_z3)])
    assert not ok and line["new_refused"] == 1
    ctx = record("counted_error", "r:" + "b" * 32, "ledger", "0" * 64, RELEASE, [dict(p, role="context")])   # planted: no witness
    assert not gate.decide("error-admit", "e", gate.check_record(ctx, src), identities=gate.record_identities(ctx))[0]
    wit = dict(ctx, places=[p])
    assert gate.decide("error-admit", "e", gate.check_record(wit, src), identities=gate.record_identities(wit))[0]
    old_err = record("counted_error", "r:" + "a" * 32, "ledger", "0" * 64, RELEASE, [dict(p, role="context")])
    assert gate.decide("error-admit", "e", gate.check_record(old_err, src), identities=gate.record_identities(old_err))[0]
    miss = dict(ok=False, status=INVALID, reasons=["formal route without a record"])
    assert gate.decide("error-admit", "e", miss, identities=[("z3_entry", "show.json#old")])[0]
    assert not gate.decide("error-admit", "e", miss, identities=[("z3_entry", "show.json#new")])[0]
    assert not gate.decide("error-admit", "e", miss, identities=[("lean_name", "Proved.new")])[0]


def test_fail_closed(tmp_path, monkeypatch):
    miss = dict(ok=False, status=INVALID, reasons=["no glc-prov record"])
    legacy = [("lean_name", "Old.thm")]
    reg, sha = seal(tmp_path, monkeypatch, legacy)
    assert gate.decide("proof-intake", "x", miss, identities=legacy)[0]                     # legacy: report
    assert not gate.decide("proof-intake", "x", miss)[0]                                     # no identity: new
    assert not gate.decide("proof-intake", "x", miss, identities=legacy + [("lean_name", "New.thm")])[0]
    gate.write_register(reg, legacy + [("lean_name", "Smuggled.thm")])                       # planted: register rewritten
    new, why = gate.classify([("lean_name", "Smuggled.thm")])
    assert new and "does not hash" in why
    assert not gate.decide("proof-intake", "x", miss, identities=legacy)[0]                  # nothing is legacy any more
    os.remove(reg)
    assert gate.classify(legacy)[0] and not gate.decide("proof-intake", "x", miss, identities=legacy)[0]
    reg, sha = seal(tmp_path, monkeypatch, legacy, write_mode=False)                          # no mode file: default register
    assert gate.mode("proof-intake") == "report"
    assert gate.decide("proof-intake", "x", miss, identities=legacy)[0]
    assert not gate.decide("proof-intake", "x", miss, identities=[("lean_name", "New.thm")])[0]
    os.remove(reg + ".sha256")                                                                # and no recorded hash
    assert not gate.decide("proof-intake", "x", miss, identities=legacy)[0]
    seal(tmp_path, monkeypatch, legacy, policy={"mode": "enforce", "cutoff": "c", "register": reg, "sha256": "0" * 64})
    assert gate.classify(legacy)[0]                                                           # wrong recorded hash
    seal(tmp_path, monkeypatch, legacy, policy={"mode": "off"})                               # the explicit switch-off only
    assert gate.decide("proof-intake", "x", miss, identities=[("lean_name", "New.thm")])[0]
    seal(tmp_path, monkeypatch, legacy, gates={"proof-intake": "enforce"})                    # an enforcing gate refuses legacy too
    assert not gate.decide("proof-intake", "x", miss, identities=legacy)[0]
    assert gate.decide("error-admit", "x", miss, identities=legacy)[0]
