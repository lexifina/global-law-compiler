"""FLAG-70138: the parser never mints provision keys (IDENTITY.md: only the store's resolver does).

A parser-local candidate stays in ext with an explicit pending status; collided addresses keep
their candidate but are marked address_collision; nothing outside ext uses the p: namespace.
"""
from test_adapter import A, README, RB, bundle, files


def _prov(b):
    return [n for n in b.rows("node") if n["kind"] == "provision"]


def test_no_provision_key_anywhere(tmp_path):
    b, _ = bundle(tmp_path)
    for n in b.rows("node"):
        assert "provision_key" not in n, n["node_key"]
        assert not any(isinstance(v, str) and v.startswith("p:") for k, v in n.items() if k != "ext")


def test_candidate_in_ext_with_pending_status(tmp_path):
    b, stats = bundle(tmp_path)
    by = {s["path"]: s["tree_id"] for s in stats}
    pv = {n["tree_id"]: n for n in _prov(b)}
    n = pv[by[A + "/art-007.md"]]
    assert n["ext"]["provision_candidate"].startswith("p:pl-")
    assert n["ext"]["identity_pending"] == "no_resolver"
    for p in (A + "/art-003.md", A + "/art-003a.md"):
        c = pv[by[p]]
        assert c["ext"]["identity_pending"] == "address_collision"
        assert c["ext"]["provision_candidate"].startswith("p:pl-")
    assert pv[by[A + "/art-003.md"]]["ext"]["provision_candidate"] == pv[by[A + "/art-003a.md"]]["ext"]["provision_candidate"]
    for c in pv.values():
        assert c["ext"]["identity_pending"] in ("no_resolver", "address_collision")


def test_candidate_is_stable_and_address_derived(tmp_path):
    b1, s1 = RB.build(files(), "run-a", {A: README})
    b2, s2 = RB.build(list(reversed(files())), "run-b", {A: README})
    c1 = {n["ext"]["file"] if "file" in n["ext"] else n["tree_id"]: n["ext"]["provision_candidate"] for n in _prov(b1)}
    c2 = {n["ext"]["file"] if "file" in n["ext"] else n["tree_id"]: n["ext"]["provision_candidate"] for n in _prov(b2)}
    assert sorted(c1.values()) == sorted(c2.values())


def test_withhold_only_collisions_cross_shard(tmp_path):
    b, _ = RB.build(files()[:1], "run-test", {A: README})
    pv = _prov(b)[0]
    assert pv["ext"]["identity_pending"] == "no_resolver"
    b, _ = RB.build(files()[:1], "run-test", {A: README}, withhold={A + "/par-018.md"})
    pv = _prov(b)[0]
    assert pv["ext"]["identity_pending"] == "address_collision" and "provision_key" not in pv
