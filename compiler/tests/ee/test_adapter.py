"""Adapter: one tree per provision file; rows pass the harness on a small synthetic set.
The full-PIN build is a self-test run by run_bundle.py --check; it is never a verdict."""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from glcv import keys                                   # noqa: E402
from glcv.bundle import Bundle                          # noqa: E402
from glcv.checks import run_all                         # noqa: E402
from ee_git import adapter                              # noqa: E402
from ee_git import run_bundle as RB                     # noqa: E402

FILES = [
    ("seadused/abc/para-001.md", "# § 1. Reguleerimisala\n\nKäesolev seadus sätestab korra.\n".encode()),
    ("seadused/abc/para-002.md", "# § 2.\n\n[Kehtetu - RT I, 01.02.2020, 3 - jõust. 01.03.2020]\n".encode()),
    ("seadused/abc/para-003.md", b"# .\n"),
    ("seadused/abc/para-004.md", b"# .\n"),
    ("seadused/abc/para-006b1.md", "# § 6¹. Mõisted\n\n(1) Esimene.\n\n(2) Teine.\n".encode()),
    ("seadused/abc/preambul.md", "# Preambul\n\nRahvas on vastu võtnud.\n".encode()),
    ("seadused/xyz/para-001.md", "# § 1. Reguleerimisala\n\nKäesolev seadus sätestab korra.\n".encode()),
    ("seadused/abc/para-007.md", "# § 7.\n\n–\n".encode()),
]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    b, stats = RB.build(FILES, "run-test", commit="0" * 40)
    d = tmp_path_factory.mktemp("ee_bundle")
    b.save(str(d))
    return b, stats, str(d)


def test_harness_clean(built):
    b, _, d = built
    res = run_all(Bundle.load(d))
    res = res[0] if isinstance(res, tuple) else res
    bad = {r["check"]: r["examples"][:3] for r in res if not r["ok"]}
    assert not bad, bad


def test_round_trip(built):
    b, _, d = built
    again = Bundle.load(d)
    assert again.digest() == b.digest()
    assert {t: len(r) for t, r in again.tables.items()} == {t: len(r) for t, r in b.tables.items()}


def test_counts_and_ids(built):
    b, _, _ = built
    n = len(FILES)
    assert len(b.rows("tree")) == n and len(b.rows("acquisition")) == n
    assert len(b.rows("source")) == n - 2          # "# ." twice, same file in two acts
    assert len({t["tree_id"] for t in b.rows("tree")}) == n
    nodes = b.rows("node")
    assert len({x["node_key"] for x in nodes}) == len(nodes)
    assert len({a["acquisition_id"] for a in b.rows("acquisition")}) == n
    pks = [x["provision_key"] for x in nodes if x["kind"] == "provision"]
    assert len(set(pks)) == n                       # equal headings in one act are numbered apart


def test_states_and_labels(built):
    b, _, _ = built
    prov = {x["ext"]["file"]: x for x in b.rows("node") if x["kind"] == "instrument"}
    by_tree = {x["tree_id"]: x for x in b.rows("node") if x["kind"] == "provision"}
    p = {f: by_tree[r["tree_id"]] for f, r in prov.items()}
    assert p["seadused/abc/para-001.md"]["label_raw"] == "§ 1"
    assert p["seadused/abc/para-002.md"]["state_printed"] == "repealed_marker"
    assert p["seadused/abc/para-003.md"]["label_source"] == "counted"
    assert "label_raw" not in p["seadused/abc/para-003.md"]
    assert p["seadused/abc/para-006b1.md"]["ext"]["label_key"] == "6_1"
    assert p["seadused/abc/preambul.md"]["ext"].get("preamble") is True
    assert p["seadused/abc/para-007.md"]["state_printed"] == "reserved"
    # the same bytes in two acts: one source, two works, two provision keys
    assert p["seadused/abc/para-001.md"]["provision_key"] != p["seadused/xyz/para-001.md"]["provision_key"]


def test_heading_only_tree(built):
    b, _, _ = built
    kids = {}
    for x in b.rows("node"):
        kids.setdefault(x["parent_key"], []).append(x["kind"])
    heads = [x for x in b.rows("node") if x["kind"] == "provision"]
    assert all(kids.get(h["node_key"]) == ["heading"] for h in heads)


def test_keys_exact_profile(built):
    b, _, _ = built
    assert b.manifest["key_spec"] == keys.REF_SPEC and b.manifest["releasable"] is False
    assert adapter.PARSER == "ee_git-1"
