"""The store's B1 bundle builder: fixtures and the draw are fixed by rule, a sample is stored
once however often it is written, the figures are measured through the read-only reader, and
the builder's own check fails on a fixture that changes between two writes or loses text."""
import json

import pytest

from compiler.store import Store, b1

C, H, I = "c" * 40, "d" * 40, "e" * 40
ALL = {"examined": 50, "source_hash_equal": 50, "nodes_tile_the_source": 50,
       "stated_count_equal": 50}


@pytest.fixture
def small(monkeypatch):
    monkeypatch.setattr(b1, "ELIGIBLE", 60)
    monkeypatch.setattr(b1, "SAMPLE", 50)
    monkeypatch.setattr(b1, "MIN_FREE", 0)


def args(out):
    return [str(out), "--commit", C, "--harness", H, "--identity", I]


def bundle_of(out):
    return json.loads((out / "bundle.json").read_text(encoding="utf-8"))


def test_fixtures_are_fixed_by_rule():
    ids = b1.fixture_ids(48)
    assert len(set(ids)) == 48 and ids[0] == "fx-00001"
    for fid in ids:
        source, tables = b1.fixture(fid)
        assert (source, tables) == b1.fixture(fid) and tables["source"] == source
        nodes = [json.loads(x) for x in tables["nodes"].splitlines()]
        assert "".join(n["text"] for n in nodes).encode("utf-8") == source
    assert b1.fixture("fx-00012") == b1.fixture("fx-00011")
    assert b1.fixture("fx-00013")[0] != b1.fixture("fx-00011")[0]


def test_the_draw_is_seeded_and_takes_all_when_fewer():
    ids = b1.fixture_ids(300)
    a = b1.draw(ids, 200, "s1")
    assert a == b1.draw(list(reversed(ids)), 200, "s1")
    assert len(set(a)) == 200 and set(a) <= set(ids) and a != b1.draw(ids, 200, "s2")
    assert b1.draw(ids, 500, "s1") == sorted(ids)


def test_a_sample_written_twice_is_stored_once(tmp_path):
    sample = b1.draw(b1.fixture_ids(60), 50)
    f = b1.build(tmp_path / "store", C, sample, eligible=60, min_free_bytes=0)
    distinct = {b1.fixture(x)[0] for x in sample}
    assert f["trees_put"] == 100 and f["second_put_same_key"] == 50
    assert f["distinct_trees"] == len(distinct) < 50        # equal sources share one tree
    # counted here, not by the store: source, nodes, record, tree and source list of each
    # distinct source, and the registry snapshot
    assert f["objects_after_first_pass"]["objects"] == 5 * len(distinct) + 1
    assert f["objects_after_second_pass"] == f["objects_after_first_pass"]
    assert f["read_back"] == ALL and f["objects_not_matching_their_key"] == 0
    assert f["staging"] and not f["promoted"]
    assert Store(tmp_path / "store", read_only=True).pointer()["current"] is None


def test_main_writes_a_bundle_and_never_writes_over_it(tmp_path, small):
    out = tmp_path / "b1"
    assert b1.main(args(out)) == 0
    b = bundle_of(out)
    assert b["builder_self_check"] is True and b["stage"] == "B1"
    assert (b["commit"], b["harness_commit"], b["identity_commit"]) == (C, H, I)
    assert len(b["eligible_inputs"]) == 60
    assert b["sample"] == b1.draw(b["eligible_inputs"], 50, b["seed"])
    assert [r["input"] for r in b["source_map"]] == b["sample"]
    assert b["rerun"] == {"examined": 50, "same_tree_key": 50, "same_manifest_sha256": True}
    assert sorted(p.name for p in out.iterdir()) == ["bundle.json", "rerun", "store"]
    assert (b["store_path"], b["rerun_store_path"]) == ("store", "rerun/store")
    rel = Store(out / b["store_path"], read_only=True).release(b["release"])
    again = Store(out / b["rerun_store_path"], read_only=True).release(b["release"])
    for row in b["source_map"]:
        assert rel.tree_key(row["unit"]) == row["tree"] == again.tree_key(row["unit"])
        assert b1._sha(rel.read(row["unit"], "source", check=True)) == row["source_sha256"]
    before = (out / "bundle.json").read_bytes()
    with pytest.raises(SystemExit):
        b1.main(args(out))
    assert (out / "bundle.json").read_bytes() == before


def test_a_short_commit_id_is_refused(tmp_path, small):
    with pytest.raises(SystemExit):
        b1.main([str(tmp_path / "b1"), "--commit", "81e3d1f", "--harness", H, "--identity", I])
    assert not (tmp_path / "b1").exists()


def test_a_kept_second_run_is_never_written_over(tmp_path, small):
    (tmp_path / "b1" / "rerun").mkdir(parents=True)
    with pytest.raises(SystemExit):
        b1.main(args(tmp_path / "b1"))
    assert [p.name for p in (tmp_path / "b1").iterdir()] == ["rerun"]


def changed(monkeypatch, change):
    real, victim, calls = b1.fixture, b1.draw(b1.fixture_ids(60), 50)[0], []

    def fixture(fid):
        source, tables = real(fid)
        calls.append(fid)
        return source, (change(tables, calls.count(fid)) if fid == victim else tables)
    monkeypatch.setattr(b1, "fixture", fixture)


def test_the_self_check_fails_when_a_fixture_changes_between_writes(tmp_path, small, monkeypatch):
    changed(monkeypatch, lambda t, n: dict(t, nodes=t["nodes"] + b"\n") if n == 2 else t)
    assert b1.main(args(tmp_path / "b1")) == 1
    b = bundle_of(tmp_path / "b1")
    assert b["builder_self_check"] is False and b["figures"]["second_put_same_key"] == 49
    assert b["figures"]["objects_after_second_pass"] != b["figures"]["objects_after_first_pass"]


def test_the_self_check_fails_when_a_tree_loses_text(tmp_path, small, monkeypatch):
    changed(monkeypatch, lambda t, n: dict(t, nodes=t["nodes"].rsplit(b"\n", 2)[0] + b"\n"))
    assert b1.main(args(tmp_path / "b1")) == 1
    b = bundle_of(tmp_path / "b1")
    assert b["builder_self_check"] is False
    assert b["figures"]["read_back"] == dict(ALL, source_hash_equal=49, nodes_tile_the_source=49,
                                             stated_count_equal=49)
