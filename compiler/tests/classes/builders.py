"""Build one tree from a fixture excerpt with a family's own emitter (rows as the store holds them)."""
from __future__ import annotations


def courts2(court, rules):
    def build(data: bytes):
        from compiler.frontends.courts2 import common
        import importlib
        mod = importlib.import_module("compiler.frontends.courts2." + rules)
        rec = dict(court_id=court, key="fixture", path="fixture", holding="fixture", licence="fixture",
                   authority="third_party", decision_type="judgment", release="synthetic-fixture")
        out = {}
        common.emit(out, common.Minter(), "fixture", rec, data, mod)
        return out["node"]
    return build


def gazette(unit, act="acts/fixture/2026/1", family="gazette"):
    def build(data: bytes):
        import importlib
        from glcv import keys
        adapter = importlib.import_module("compiler.frontends.%s.adapter" % ("gazette" if family == "gazette" else "landact"))
        row = dict(unit=unit, act=act, path=act + ".md", work="w:" + unit + "/" + act, expression="current",
                   holding=unit, retrieved_from="file:/fixture/test.md", release="fixture")
        out = {}
        adapter.emit(out, row, data, keys, "test")
        return out["node"]
    return build


def p6courts(court):
    def build(data: bytes):
        from compiler.frontends.p6courts import run
        rec = run.record(court, dict(decision_id="fixture", file="fixture.txt", source="fixture"))
        out = {}
        run.adapter.emit(out, run.idkeys, "sample", rec, data)
        return out["node"]
    return build


def scripts(unit, gid, act="acts/fixture/2026/1", file="acts/fixture/2026/1.md"):
    def build(data: bytes):
        from compiler.frontends.scripts import b1
        rec = dict(unit=unit, file=file, act=act, gid=gid, root="/r", commit=None, licence="not_recorded",
                   print_derived=False, retrieved_at="2026-12-18T00:00:00Z")
        out = {}
        tid, A, th, work = b1.build_tree(out, rec, data)
        b1.nodes(out, tid, A, th, b1.read_marks(gid, A, rec["unit"]), rec, work)
        return out["node"]
    return build
