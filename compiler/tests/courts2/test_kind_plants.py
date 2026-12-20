"""Kind changes on a node (leaf or with children) must fail the key check C04_keys."""
from compiler.tests.courts2.test_plant_controls import probe
from compiler.frontends.courts2 import b1


def _faults(*names):
    return [f for f in b1.COURT_FAULTS if f[0] in names]


def test_kind_plants_named_on_keys():
    names = {f[0]: f[1] for f in b1.COURT_FAULTS}
    assert names["node_kind_changed"] == "C04_keys"
    assert names["parent_kind_changed"] == "C04_keys"
    assert len(b1.COURT_FAULTS) == 16
    assert names["root_trim_ws_tail"] == "C03_replay_exact"


def test_kind_plants_rejected(tmp_path, monkeypatch):
    r = probe(tmp_path, monkeypatch, _faults("node_kind_changed", "parent_kind_changed"))
    assert all(not x["clean_fails"] for x in r["court"])
    assert [x["rejected"] for x in r["court"]] == [True, True], r["court"]
