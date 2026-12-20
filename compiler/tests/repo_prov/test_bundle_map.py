"""The source map of a sample build has one row per sampled act, held acts included."""
import json
import os
import sys
import types

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))

from compiler.frontends.repo_prov import bundle_map as bm   # noqa: E402
from glcv import baseline                                   # noqa: E402

C = "a" * 40
SHARD = "sample/s00"


def _write(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def _build(tmp_path, change=None):
    """Two emitted acts and one held act whose second and third files repeat earlier bytes."""
    acts = {"u:x/a1": ("emit", "t:1", [("one.md", "h1")]),
            "u:x/a2": ("emit", "t:2", [("art-1.md", "h2"), ("art-2.md", "h3")]),
            "u:x/a3": ("held", "t:3", [("art-1.md", "h4"), ("art-2.md", "h4"), ("art-3.md", "h5"), ("art-4.md", "h5")])}
    stats, members, acq, trees = [], [], {"emit": [], "held": []}, {"emit": [], "held": []}
    for i, (route, tid, files) in acts.items():
        stats.append(dict(id=i, unit="u:x", route=route, tree_id=tid, stated=len(files)))
        trees[route].append(dict(tree_id=tid))
        seen = {}
        for pos, (name, h) in enumerate(files, 1):
            a = "acq:%s-%d" % (tid, pos)
            acq[route].append(dict(acquisition_id=a, source_sha256=h, retrieved_from="file:/held/%s/%s" % (i, name)))
            members.append(dict(id=i, route=route, tree_id=tid, position=pos, file=name, source_sha256=h,
                                acquisition=a, duplicate_index=seen.get(h, 0)))
            seen[h] = seen.get(h, 0) + 1
    if change:
        change(stats, members, acq, trees)
    top = os.path.join(str(tmp_path), SHARD)
    _write(os.path.join(top, "stats.jsonl"), stats)
    _write(os.path.join(top, "member_map.jsonl"), members)
    for route, sub in (("emit", ""), ("held", "held")):
        _write(os.path.join(top, sub, "tables", "acquisition.jsonl"), acq[route])
        _write(os.path.join(top, sub, "tables", "tree.jsonl"), trees[route])
    return str(tmp_path)


def _map(build):
    stats, members, stores = bm.read_build(build, SHARD)
    return bm.map_rows(stats, members, stores, "test basis"), members


def test_one_row_per_act_whatever_the_route(tmp_path):
    rows, members = _map(_build(tmp_path))
    assert [r["id"] for r in rows] == ["u:x/a1", "u:x/a2", "u:x/a3"]
    held = rows[2]
    assert (held["route"], held["shard"], held["tree_id"]) == ("held", SHARD + "/held", "t:3")
    assert (held["position"], held["duplicate_index"], held["file"], held["members"]) == (1, 0, "art-1.md", 4)
    assert held["path"] == "/held/u:x/a3/art-1.md" and held["source_sha256"] == "h4"
    assert rows[1]["shard"] == SHARD and rows[1]["members"] == 2
    assert all(r[k] is not None for r in rows for k in bm.FIELDS)
    assert len({r["tree_id"] for r in rows}) == 3


def test_held_entry_names_each_repeated_file(tmp_path):
    rows, members = _map(_build(tmp_path))
    (h,) = bm.held_entries(rows, members)
    assert h["id"] == "u:x/a3" and h["shard"] == SHARD + "/held"
    assert h["held"] == dict(members=4, distinct_bytes=2, files=["art-2.md=art-1.md", "art-4.md=art-3.md"])


def test_bundle_entries_list_both_stores_and_both_member_maps(tmp_path):
    build = _build(tmp_path)
    rows, members = _map(build)
    out = os.path.join(build, "sources.jsonl")
    _write(out, rows)
    rerun = os.path.join(build, "rerun")
    _write(os.path.join(rerun, SHARD, "member_map.jsonl"), [m for ms in members.values() for m in ms])
    e = bm.bundle_entries(build, SHARD, rows, members, out, rerun)
    assert e["store"] == [SHARD, SHARD + "/held"] and e["routes"] == {"emit": 2, "held": 1}
    assert e["source_map"] == "sources.jsonl" and e["source_map_info"]["rows"] == 3
    assert [m["file"] for m in e["member_map"]] == [SHARD + "/member_map.jsonl", "rerun/" + SHARD + "/member_map.jsonl"]
    assert [m["rows"] for m in e["member_map"]] == [7, 7] and len(e["held"]) == 1


def _drop_held_tree(stats, members, acq, trees):
    trees["held"].clear()
    trees["held"].append(dict(tree_id="t:other"))


def _same_tree_twice(stats, members, acq, trees):
    stats[1]["tree_id"] = "t:1"
    for m in members:
        if m["id"] == "u:x/a2":
            m["tree_id"] = "t:1"


def _position_gap(stats, members, acq, trees):
    for m in members:
        if m["id"] == "u:x/a3" and m["position"] == 4:
            m["position"] = 5


def _unknown_route(stats, members, acq, trees):
    stats[0]["route"] = "skip"


def _member_of_other_tree(stats, members, acq, trees):
    members[-1]["tree_id"] = "t:1"


def _first_member_hash_differs(stats, members, acq, trees):
    acq["held"][0]["source_sha256"] = "zz"


@pytest.mark.parametrize("change, words", [
    (_drop_held_tree, "u:x/a3: tree t:3 is not in store sample/s00/held"),
    (_same_tree_twice, "tree t:1 is mapped 2 times"),
    (_position_gap, "u:x/a3: member positions are not 1..n"),
    (_unknown_route, "u:x/a1: route 'skip' has no store"),
    (_member_of_other_tree, "u:x/a3: a member names another tree or route"),
    (_first_member_hash_differs, "u:x/a3: first member has no acquisition row"),
])
def test_an_act_that_cannot_be_bound_stops_the_map(tmp_path, change, words):
    with pytest.raises(ValueError) as e:
        _map(_build(tmp_path, change))
    assert words in str(e.value)


def test_no_member_rows_for_an_act_stops_the_map(tmp_path):
    def drop(stats, members, acq, trees):
        members[:] = [m for m in members if m["id"] != "u:x/a3"]
    with pytest.raises(ValueError, match="u:x/a3: member positions"):
        _map(_build(tmp_path, drop))


def test_harness_bundle_row_needs_the_held_rows(tmp_path):
    """glcv.baseline.bundle_row on the full map against the map of emitted acts only."""
    rows, _ = _map(_build(tmp_path))
    ids = [r["id"] for r in rows]
    man = dict(commit=C, harness=C, identity=C, eligible=ids, sample=ids, seed=1, branch="glc-f-repo-prov")
    stores = {s: types.SimpleNamespace(manifest={"commit": C}) for s in sorted({r["shard"] for r in rows})}
    full = baseline.bundle_row(man, rows, stores, None)
    assert full["status"] == "pass" and full["value"] == full["den"]
    part = baseline.bundle_row(man, [r for r in rows if r["route"] == "emit"], stores, None)
    assert part["status"] == "fail" and part["value"] == part["den"] - 1
    assert part["exceptions"] == ["every sampled id has a source-map row"]


def test_counts_bound_to_stats_evidence(tmp_path):
    def source(stats, *args):
        stats[0].update(stated=1, stated_basis='source', stated_legacy=3)
        stats[1].update(stated=None, stated_basis='legacy_index_incl_preamble_annex', stated_legacy=2)

    rows, _ = _map(_build(tmp_path, source))
    assert (rows[0]['stated_provisions'], rows[0]['count_basis']) == (1, 'source')
    assert rows[1]['stated_provisions'] is None
    assert rows[2]['count_basis'] == 'test basis'  # prior-build explicit basis preserved
