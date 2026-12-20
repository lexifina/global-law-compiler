"""Persisted content and subtree keys equal the binder's recompute when role-marked pieces nest:
a Japanese article whose lead-in is followed by a numbered paragraph that is itself a lead-in to
items (the extent of the inner lead-in holds its items, as the harness reads it)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, ".."))
sys.path.insert(0, os.path.join(ROOT, "tests"))

from compiler.frontends.scripts import b1, idkeys, ids_bind  # noqa: E402
from glcv import checks  # noqa: E402
from glcv.bundle import Bundle  # noqa: E402

TXT = ("第一条　連合会を設立しようとするときは、会則を定め、大臣の認可を受けなければならない。\n\n"
       "２　会則には、次に掲げる事項を記載しなければならない。\n\n"
       "一　目的\n\n二　名称\n\n三　事務所の所在地\n\n"
       "第二条　この法律は、公布の日から施行する。\n")


def _bundle():
    out = {}
    rec = dict(unit="n:test", file="ja/n.md", act="ja/n.md", gid="ja-Jpan/1", root="/nonexistent", commit=None,
               licence="not_recorded", print_derived=False, retrieved_at="2026-12-16T00:00:00Z")
    data = TXT.encode("utf-8")
    tid, A, th, work = b1.build_tree(out, rec, data)
    b1.nodes(out, tid, A, th, b1.read_marks(rec["gid"], A, rec["unit"]), rec, work)
    blobs = out.pop("_blobs"); out.pop("_texts", None)
    b = Bundle(manifest={"key_spec": b1.KEY_SPEC, "releasable": False, "run": "t",
                         "inventory": sorted(r["source_sha256"] for r in out["source"])}, tables=out, blobs=blobs)
    return b1.finish(b)


def test_nested_lead_in_present():
    b = _bundle()
    roles = [s[3] for n in b.rows("node") for s in n["segments"] if len(s) > 3]
    assert roles.count("lead_in") >= 2, roles


def test_nested_lead_in_keys_equal_recompute():
    if not getattr(idkeys, "ids", None):
        return
    b = _bundle()
    res = b1.bind_keys(b, idkeys.ids)
    assert "persisted_mismatch" not in res.errors, res.errors
    assert res.counts.get("persisted_differs", 0) == 0, res.counts


def test_extent_matches_harness():
    b = _bundle()
    ix = checks.Index(b)
    kids = {}
    for n in b.rows("node"):
        kids.setdefault(n["parent_key"], []).append(n)
    for n in b.rows("node"):
        assert [tuple(x) for x in ids_bind._extent(n, kids)] == ix.extent(n), n["kind"]
