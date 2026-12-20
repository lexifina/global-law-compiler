"""Member map (review ruling 16 Dec 03:26Z): equal bytes at two reading positions are two members, each
bound once; reuse, a missing or foreign member, overlap within a member and a changed rerun binding fail."""
import copy

import pytest

from compiler.frontends.landprov import adapter, members
from test_layouts import FIX, UNIT, _write


def _built(tmp_path, name="lv_dup_same_bytes"):
    files, _, _ = FIX[name]
    data = _write(tmp_path, files)
    unit = dict(UNIT, root=str(tmp_path.parent))
    out = adapter.build_act(unit, {"act_id": tmp_path.name, "corpus_path": tmp_path.name, "title": "t",
                                   "official_url": "https://example.invalid/1", "stated": 4}, data)
    names, _ = adapter.reading_order(data)
    inv = [(i, tmp_path.name + "/" + n, (tmp_path / n).read_bytes()) for i, n in enumerate(names, 1)]
    return out, inv


def _replay(out, inv):
    return members.replay(out["_member_map"], inv, out["node"], out["_blobs"])


def test_equal_bytes_are_two_members(tmp_path):
    out, inv = _built(tmp_path)
    mm = out["_member_map"]
    assert [m["position"] for m in mm] == [1, 2, 3, 4]
    assert mm[1]["text_sha256"] == mm[3]["text_sha256"]
    assert [m["duplicate_index"] for m in mm] == [0, 0, 0, 1]
    assert mm[1]["acquisition"] != mm[3]["acquisition"]
    assert all(len(m["node_keys"]) == 1 for m in mm)
    assert len({k for m in mm for k in m["node_keys"]}) == 4
    assert out["_held"]["reason"] == "repeated_occurrence_same_bytes"   # still held for the shared checks
    assert _replay(out, inv) == []


def test_rerun_binds_the_same_way(tmp_path):
    a, _ = _built(tmp_path)
    b, _ = _built(tmp_path)
    assert members.same_binding(a["_member_map"], b["_member_map"])


@pytest.mark.parametrize("case,code", [
    ("reuse", "node_keys_differ"), ("foreign", "foreign_member"), ("missing", "missing"),
    ("overlap", "overlap"), ("collapsed", "members_differ"), ("map_reuse", "path_reused"),
    ("bad_dup_index", "duplicate_index"), ("gap", "gap")])
def test_negatives_fail(tmp_path, case, code):
    out, inv = _built(tmp_path)
    o = copy.deepcopy(out)
    prov = [n for n in o["node"] if n["kind"] == "provision"]
    if case == "reuse":
        prov[3]["ext"]["member"] = 2
    elif case == "foreign":
        prov[3]["ext"]["member"] = 9
    elif case == "missing":
        o["node"].remove(prov[3])
        o["_member_map"][3]["node_keys"] = []
    elif case == "overlap":
        x = copy.deepcopy(prov[3])
        x["node_key"] = "n:" + "0" * 64
        o["node"].append(x)
        o["_member_map"][3]["node_keys"].append(x["node_key"])
    elif case == "collapsed":
        o["_member_map"].pop()
    elif case == "map_reuse":
        o["_member_map"][3]["path"] = o["_member_map"][1]["path"]
    elif case == "bad_dup_index":
        o["_member_map"][3]["duplicate_index"] = 0
    elif case == "gap":
        prov[2]["segments"][0][2] = 3
    bad = members.replay(o["_member_map"], inv, o["node"], o["_blobs"])
    assert code in {b[0] for b in bad}, bad


def test_rerun_changing_binding_fails(tmp_path):
    a, _ = _built(tmp_path)
    b = copy.deepcopy(a["_member_map"])
    b[1]["node_keys"], b[3]["node_keys"] = b[3]["node_keys"], b[1]["node_keys"]
    assert not members.same_binding(a["_member_map"], b)


def test_distinct_files_bind_without_hold(tmp_path):
    out, inv = _built(tmp_path, "lv_dup")
    assert "_held" not in out
    assert [m["duplicate_index"] for m in out["_member_map"]] == [0] * len(inv)
    assert _replay(out, inv) == []
