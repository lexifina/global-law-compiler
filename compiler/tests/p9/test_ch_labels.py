"""P9 CH keys from Fedlex file names and README tables (cases modelled on held acts)."""
from compiler.frontends.multilang import ch_labels as CL

README = """# Verordnung

| Artikel | Sachüberschrift | Änderungen seit dem ersten Stand | Zuletzt geändert |
| --- | --- | --- | --- |
| [Präambel](praeambel.md) |  | 0 |  |
| Art. 1 (aufgehoben) | Alt | 1 | 2020-01-01 |
| [Art. 1a](art-001a.md) | Investmentclub | 0 |  |
| [Art. 80dduodecies](art-80-d-duodecies.md) | X | 0 |  |
| [Art. 126z](art-126z.md) | Anlage | 0 |  |
| [Art. 126z](126z-art_126_z.md) | tredeciesMängel | 0 |  |
| [Art. 1](1-art_1.md) | Behörden | 0 |  |
| [Art. 16.03a](art-16-03-a.md) | Y | 0 |  |
| [4.](lvl-4.md) | Verwaltung | 0 |  |
| [a.](lvl-4-lvl-a.md) | Auswahl | 0 |  |
| [b.](lvl-4-lvl-b.md) | Vereinbarungen | 0 |  |
"""


def run(files, first=None):
    return {r["file"]: r for r in CL.act_keys("951.311", files, README, first or {})}


def test_stems():
    assert CL.stem_key("art-001a") == ("art:1a", None)
    assert CL.stem_key("art-80-d-duodecies") == ("art:80dduodecies", None)
    assert CL.stem_key("art-027bbis") == ("art:27bbis", None)
    assert CL.stem_key("art-16-03-a") == ("art:16.03a", None)
    assert CL.stem_key("lvl-4-lvl-b") == ("lvl:4/lvl:b", None)
    assert CL.stem_key("part-b-lvl-u1") == ("part:b/lvl:u1", None)
    assert CL.stem_key("praeambel") == ("preamble", None)
    assert CL.stem_key("7-art_7") == ("art:7", "app")


def test_nested_levels_are_not_suffixes():
    r = run(["lvl-4.md", "lvl-4-lvl-a.md", "lvl-4-lvl-b.md"])
    assert [r[f]["key"] for f in ("lvl-4.md", "lvl-4-lvl-a.md", "lvl-4-lvl-b.md")] == \
        ["lvl:4", "lvl:4/lvl:a", "lvl:4/lvl:b"]
    assert all(x["suffix"] is None for x in r.values())


def test_second_sequence_scoped_and_heading_number():
    first = {"126z-art_126_z.md": "# Art. 126z tredeciesWesentliche Mängel", "1-art_1.md": "# Art. 1 Behörden",
             "art-126z.md": "# Art. 126z Anlage"}
    r = run(["art-001a.md", "art-126z.md", "126z-art_126_z.md", "1-art_1.md"], first)
    assert r["126z-art_126_z.md"]["key"] == "art:126ztredecies"       # free in main sequence
    assert r["126z-art_126_z.md"]["label"] == "Art. 126z tredecies"
    assert r["1-art_1.md"]["key"] == "art:1"                          # art 1 is repealed (no file)
    r2 = {x["file"]: x for x in CL.act_keys("0.142", ["art-001.md", "1-art_1.md"], "", {})}
    assert r2["1-art_1.md"]["key"] == "app/art:1" and r2["1-art_1.md"]["suffix"] is None


def test_language_folders_share_key_not_suffix():
    files = ["art-001.md", "fr/art-001.md", "it/art-001.md", "rm/art-001.md"]
    r = {x["file"]: x for x in CL.act_keys("101", files, "", {})}
    assert {x["key"] for x in r.values()} == {"art:1"}
    assert [r[f]["lang"] for f in files] == ["de", "fr", "it", "rm"]
    assert all(x["suffix"] is None for x in r.values())


def test_true_duplicate_gets_counted_suffix():
    r = CL.act_keys("x", ["art-001.md", "art-1.md"], "", {})
    assert sorted(x["key"] for x in r) == ["art:1", "art:1~2"]


def test_missing_translation_does_not_alias_other_sequence():
    # FLAG-10175 / regression glc-tloga test_chscope_a: FR lacks art-001.md, DE has it
    files = ["art-001.md", "1-art_1.md", "fr/1-art_1.md"]
    rows = run(files, {f: "# Art. 1" for f in files})
    assert rows["1-art_1.md"]["key"] == rows["fr/1-art_1.md"]["key"] == "app/art:1"
    assert rows["art-001.md"]["key"] == "art:1"


def test_missing_main_in_default_language_still_scoped():
    files = ["fr/art-001.md", "1-art_1.md", "fr/1-art_1.md"]
    rows = run(files, {f: "# Art. 1" for f in files})
    assert rows["1-art_1.md"]["key"] == rows["fr/1-art_1.md"]["key"] == "app/art:1"


def test_language_versions_disagreeing_on_number_are_not_matched():
    files = ["art-013.md", "7-art_7.md", "fr/7-art_7.md"]
    rows = run(files, {"art-013.md": "# Art. 13", "7-art_7.md": "# Art. 13", "fr/7-art_7.md": "# Art. 14"})
    a, b = rows["7-art_7.md"], rows["fr/7-art_7.md"]
    assert a["key"] == b["key"] == "app/art:7" and a["ambiguous"] == ["art:13", "art:14"]
    assert all(r["suffix"] is None for r in rows.values())


def test_pinned_second_sequence_survives_repeal_of_main():
    # TLfix FLAG-10175 longitudinal case: the main Art. 1 that put 1-art_1 in the second sequence
    # is repealed and its file withdrawn in a later expression; the pin keeps the scope and the
    # changed evidence is quarantined, never silently re-matched to main Art. 1
    files = ["1-art_1.md", "fr/1-art_1.md"]
    r = {x["file"]: x for x in CL.act_keys("x", files, "", {f: "# Art. 1" for f in files},
                                           pinned={"1-art_1.md": "app"})}
    assert r["1-art_1.md"]["key"] == r["fr/1-art_1.md"]["key"] == "app/art:1"
    assert r["1-art_1.md"]["identity_pending"] == "scope_changed"


def test_pin_agreeing_with_evidence_is_not_quarantined():
    files = ["art-001.md", "1-art_1.md"]
    r = {x["file"]: x for x in CL.act_keys("x", files, "", {f: "# Art. 1" for f in files},
                                           pinned={"1-art_1.md": "app"})}
    assert r["1-art_1.md"]["key"] == "app/art:1" and "identity_pending" not in r["1-art_1.md"]


def test_unpinned_free_number_joins_main_sequence():
    files = ["1-art_1.md", "fr/1-art_1.md"]
    rows = run(files, {f: "# Art. 1" for f in files})
    assert rows["1-art_1.md"]["key"] == rows["fr/1-art_1.md"]["key"] == "art:1"


def test_equal_numerals_under_different_parents_do_not_join():
    # coach: DE and FR second-sequence files under different parents with the same Art. 1
    files = ["art-001.md", "1-art_1.md", "fr/2-art_1.md"]
    rows = run(files, {f: "# Art. 1" for f in files})
    assert rows["1-art_1.md"]["key"] != rows["fr/2-art_1.md"]["key"]
    assert rows["1-art_1.md"]["key"].startswith("app/1/") and rows["fr/2-art_1.md"]["key"].startswith("app/2/")


def test_same_parent_positive_joins_across_languages():
    files = ["art-001.md", "1-art_1.md", "fr/1-art_1.md", "it/1-art_1.md"]
    rows = run(files, {f: "# Art. 1" for f in files})
    assert len({rows[f]["key"] for f in files[1:]}) == 1 and "ambiguous" not in rows["it/1-art_1.md"]
