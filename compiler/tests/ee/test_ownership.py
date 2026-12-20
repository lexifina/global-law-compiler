"""Pre-emit ownership routing (FLAG-10148): invented rows plus one read-only check on the pinned P7 map."""
import hashlib, json, os
import pytest
from ee_git import adapter, ownership as O, run_bundle as RB, versions as V

PIN = {"tums": "121112026044", "kms": "130062026129", "kops": "121112026035", "phs": "111072026059",
       "atkeas": "103072026013", "msms": "114112025027", "rpks": "111072026061", "sms": "121112026038"}


def ex(act, para, rel="same_version", akt=None, v=""):
    return {"act": "ee_%s_para-%s%s_gl_20261212" % (act, para, v), "index_act_id": "seadused/" + act,
            "index_unit": "ee", "tree_kind": "excerpt", "version_relation": rel,
            "official_url": "https://www.riigiteataja.ee/akt/" + (akt or PIN[act]),
            "upstream_file": "ee/ee_%s_para-%s%s_gl_20261212.json" % (act, para, v), "versions": []}


def whole(act, rel, vid):
    return {"act": act.upper(), "index_act_id": "seadused/" + act, "index_unit": "ee", "tree_kind": "whole_act",
            "version_relation": rel, "upstream_file": "ee/%s_%s.xml" % (act, vid), "versions": [{"version_id": vid}]}


ROWS = [ex("tums", "004"), ex("tums", "023", rel="upstream_version_unknown", v="_v2021"),
        ex("phs", "019"), ex("phs", "019", v="_v2024"), ex("rpks", "007", akt="111072026000"),
        whole("tums", "other_version:120122024005(index 121112026044)", "120122024005"),
        whole("kops", "other_version:103122024015(index 121112026035)", "103122024015"),
        whole("kms", "same_version", "130062026129"), whole("sms", "same_version", "121112026000"),
        whole("atkeas", None, "x")]
FILES = [(p, ("# § 1. T %s\n" % p).encode()) for p in (
    "seadused/demo/para-001.md", "seadused/tums/para-004.md", "seadused/tums/para-023.md",
    "seadused/tums/para-005.md", "seadused/phs/para-019.md", "seadused/rpks/para-007.md",
    "seadused/kops/para-002.md", "seadused/kms/para-001.md", "seadused/sms/para-001.md",
    "seadused/atkeas/para-001.md", "seadused/msms/para-001.md")]
WANT = {"seadused/demo/para-001.md": "emit", "seadused/tums/para-004.md": "profile",
        "seadused/tums/para-023.md": "quarantine", "seadused/tums/para-005.md": "emit",
        "seadused/phs/para-019.md": "quarantine", "seadused/rpks/para-007.md": "quarantine",
        "seadused/kops/para-002.md": "emit", "seadused/kms/para-001.md": "profile",
        "seadused/sms/para-001.md": "quarantine", "seadused/atkeas/para-001.md": "quarantine",
        "seadused/msms/para-001.md": "quarantine"}


def part():
    return O.Partition(ROWS, PIN, "0" * 64, "test-signoff")


def test_routes_per_rule():
    g = part()
    assert {p: g(p, d)[0] for p, d in FILES} == WANT


def test_default_holds_every_tax_folder_and_emits_the_rest():
    for p, d in FILES:
        assert O.default_guard(p, d)[0] == ("held" if V.act_of(p) in V.TAX else "emit")


def test_no_emit_for_routed_files(monkeypatch):
    calls, real = [], adapter.emit
    monkeypatch.setattr(adapter, "emit", lambda out, path, *a, **k: (calls.append(path), real(out, path, *a, **k))[1])
    b, stats = RB.build(FILES, "test", guard=part())
    assert sorted(calls) == sorted(p for p, r in WANT.items() if r == "emit")
    routed = {r["path"]: r["route"] for r in b.manifest["routing"]}
    assert set(routed).isdisjoint(calls) and len(routed) + len(calls) == len(FILES)
    assert all(WANT[p] == r for p, r in routed.items())
    assert {n["ext"]["act"] for n in b.rows("node") if n["kind"] == "instrument"} == {"demo", "tums", "kops"}


def test_distinct_history_is_built_and_labelled():
    b, stats = RB.build(FILES, "test", guard=part())
    st = {s["path"]: s for s in stats}
    assert st["seadused/tums/para-005.md"]["ownership"]["upstream_other"] == ["ee/tums_120122024005.xml"]
    assert "distinct history" in st["seadused/kops/para-002.md"]["ownership"]["reason"]


def test_partition_needs_signoff_and_pinned_hash(tmp_path):
    with pytest.raises(ValueError):
        O.Partition(ROWS, PIN, "0" * 64, None)
    f = tmp_path / "m.jsonl"
    f.write_text("".join(json.dumps(r) + "\n" for r in ROWS))
    with pytest.raises(ValueError):
        O.Partition.load(str(f), "1" * 64, PIN, "x")
    assert O.Partition.load(str(f), hashlib.sha256(f.read_bytes()).hexdigest(), PIN, "x")("seadused/tums/para-004.md")[0] == "profile"


MAP = "/data/lint/ast-store/_scratch/p7/ownership/ownership_map.v2.jsonl"
MAP_SHA = "0be79a1e1b217ac9728c06210e1311201f202b5e042459afe61bb006478ca209"


@pytest.mark.skipif(not os.path.exists(MAP), reason="P7 map not present")
def test_p7_map_v2_excerpt_routes():
    with open(MAP, "rb") as fh:
        raw = fh.read()
    if hashlib.sha256(raw).hexdigest() != MAP_SHA:
        pytest.skip("P7 map changed; re-pin")
    g = O.Partition.load(MAP, MAP_SHA, PIN, "test-read-only")
    r = {p: g(p)[0] for p in ("seadused/tums/para-004.md", "seadused/tums/para-028b2.md", "seadused/tums/para-023.md",
                              "seadused/tums/para-023b1.md", "seadused/phs/para-019.md", "seadused/phs/para-017.md",
                              "seadused/kms/para-001.md", "seadused/kops/para-001.md", "seadused/tums/para-001.md")}
    assert r == {"seadused/tums/para-004.md": "profile", "seadused/tums/para-028b2.md": "profile",
                 "seadused/tums/para-023.md": "quarantine", "seadused/tums/para-023b1.md": "quarantine",
                 "seadused/phs/para-019.md": "quarantine", "seadused/phs/para-017.md": "profile",
                 "seadused/kms/para-001.md": "profile", "seadused/kops/para-001.md": "emit",
                 "seadused/tums/para-001.md": "quarantine"}
    # tums: map row ee/TuMS_2026.json lists version id "rt_tums_118122025017.html" (not an akt id): held
    assert "unreal version id" in g("seadused/tums/para-001.md")[1]["reason"] or \
        "version unknown" in g("seadused/tums/para-001.md")[1]["reason"]


def test_excerpt_bytes_decide_when_every_upstream_sha_is_known():
    """Byte-equal upstream excerpt -> profile; differing bytes alone never prove another version."""
    d19 = b"# \xc2\xa7 19. PIN text\n"
    d23 = b"# \xc2\xa7 23. PIN text\n"
    sha = {"ee/ee_phs_para-019_gl_20261212.json": hashlib.sha256(d19).hexdigest(),
           "ee/ee_phs_para-019_v2024_gl_20261212.json": "f" * 64,
           "ee/ee_tums_para-023_v2021_gl_20261212.json": "e" * 64}
    g = O.Partition(ROWS, PIN, "0" * 64, "test-signoff", upstream_sha=sha)
    r19, i19 = g("seadused/phs/para-019.md", d19)
    assert r19 == "profile" and i19["upstream_file"] == ["ee/ee_phs_para-019_gl_20261212.json"]
    assert i19["upstream_other"] == ["ee/ee_phs_para-019_v2024_gl_20261212.json"]
    assert g("seadused/tums/para-023.md", d23)[0] == "quarantine"
    assert g("seadused/phs/para-019.md", d19 + b"x")[0] == "quarantine"
    rows = [ex("tums", "024", rel="other_version:120122024005", akt="120122024005")] + ROWS[5:]
    g3 = O.Partition(rows, PIN, "0" * 64, "test-signoff", upstream_sha={rows[0]["upstream_file"]: "e" * 64})
    r, i = g3("seadused/tums/para-024.md", b"x")
    assert r == "emit" and "distinct history" in i["reason"]


def test_whole_same_version_wins_over_excerpt_format():
    """FLAG-10149: an excerpt whose bytes differ only by line ends cannot override whole-act coverage."""
    rows = [ex("kms", "001"), whole("kms", "same_version", "130062026129")]
    g = O.Partition(rows, PIN, "0" * 64, "t", upstream_sha={rows[0]["upstream_file"]:
                                                           hashlib.sha256(b"a\n").hexdigest()})
    assert g("seadused/kms/para-001.md", b"a\r\n")[0] == "profile"


@pytest.mark.parametrize("rel,vid,pin,want", [
    ("same_version", None, None, "quarantine"),            # FLAG-10150: null == null is no match
    ("same_version", "", "130062026129", "quarantine"),
    ("same_version", "rt_kms_1.html", "130062026129", "quarantine"),
    ("same_version", "130062026000", "130062026129", "quarantine"),
    ("other_version", "130062026129", "130062026129", "quarantine"),
    ("other_version:130062026129", "130062026129", "130062026129", "quarantine"),
    ("other_version:120122024005(index 130062026000)", "120122024005", "130062026129", "quarantine"),
    ("other_version:120122024005", "120122024006", "130062026129", "quarantine"),
    (None, "130062026129", "130062026129", "quarantine"),
    ("other_version:120122024005(index 130062026129)", "120122024005", "130062026129", "emit"),
    ("same_version", "130062026129", "130062026129", "profile")])
def test_whole_version_evidence(rel, vid, pin, want):
    g = O.Partition([whole("kms", rel, vid)], {"kms": pin}, "0" * 64, "t")
    assert g("seadused/kms/para-001.md", b"x")[0] == want


def test_excerpt_bytes_ignored_without_data():
    sha = {"ee/ee_tums_para-004_gl_20261212.json": "a" * 64}
    g = O.Partition(ROWS, PIN, "0" * 64, "test-signoff", upstream_sha=sha)
    assert g("seadused/tums/para-004.md")[0] == "profile"


def test_upstream_sha_reader(tmp_path):
    (tmp_path / "ee").mkdir()
    (tmp_path / "ee" / "ee_x_para-001_gl_1.json").write_text(json.dumps({"source": {"sha256": "ab" * 32}}))
    (tmp_path / "ee" / "y.json").write_text(json.dumps({"source": {}}))
    assert O.upstream_sha(str(tmp_path / "ee")) == {"ee/ee_x_para-001_gl_1.json": "ab" * 32}


def test_authority_split_tax_map_nontax_dispatcher():
    rows = ROWS + [dict(ex("tums", "004"), index_act_id="seadused/demo", act="ee_demo_para-001_gl_20261212"),
                   dict(whole("kms", "same_version", "130062026129"), index_act_id="seadused/demo")]
    g = O.Partition(rows, PIN, "0" * 64, "test-signoff")
    r, info = g("seadused/demo/para-001.md", b"# x\n")
    assert r == "emit" and info["authority"] == "central_dispatcher"
    assert sum(1 for x in g.gaps if x["reason"].startswith("non-tax act")) == 2
    r, info = g("seadused/kms/para-001.md", b"# x\n")
    assert r == "profile" and info["authority"] == "p7_map"
    assert {p: g(p, d)[0] for p, d in FILES} == WANT


def test_excerpt_act_index_matches_scan_and_routes_only_excerpt_and_missing_acts():
    """Coach 21:49Z: the acts with excerpt rows are indexed once; the index equals the old scan over
    by_file, an act with excerpt rows only keeps routing by its rows (a file without a row is not
    'without map row'), and a tax act without any row is held."""
    g = part()
    assert g.excerpt_acts == {f.split("/")[1] for f in g.by_file} == {"tums", "phs", "rpks"}
    r, info = g("seadused/rpks/para-008.md", b"# x\n")
    assert info.get("reason") != "tax folder without map row"
    assert g("seadused/msms/para-001.md", b"# x\n") == ("quarantine", {"act": "msms", "reason": "tax folder without map row"})
    assert g("seadused/demo/para-009.md", b"# x\n")[0] == "emit"
