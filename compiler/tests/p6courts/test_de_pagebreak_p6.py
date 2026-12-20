"""B1.7 (de-bverwg): a printed page line is furniture; a paragraph broken by it keeps its continuation
as a second segment (V5 verdict on 3162e8fc, de-bverwg-35d59d31d5af60ce5822eb6a paragraph 71)."""
import json, pathlib, sys
import pytest
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "compiler" / "tests"))
sys.path.insert(0, str(ROOT / "compiler" / "frontends"))
from p6courts import adapter, run  # noqa: E402

HEAD = ("BUNDESVERWALTUNGSGERICHT\n\nBESCHLUSS\n\nIn dem Verfahren\n\n    wird die Beschwerde zurückgewiesen.\n\n"
        "                 Gründe:\n\n")
REAL = HEAD + ("71   Die Klägerin ist berechtigt, in Richtung\n\n - 38 -\n\n\n     tätig zu werden (vgl. Rn. 44).\n\n\n"
               "72   Diesen Anspruch hat sie.\n")


def lay(text, court="de-bverwg"):
    data, method, basis, units, groups, s = adapter.layout(court, text.encode(), "text/plain")
    kinds = [(units[i], k) for _, lst in groups for i, k in lst]
    return data, units, kinds


def furn(kinds):
    return [u for u, k in kinds if k == "furniture"]


def para(kinds, start):
    return [u for u, k in kinds if k == "paragraph" and u[2].startswith(start)]


def test_real_shape_merged_two_segments():
    data, units, kinds = lay(REAL)
    (p,) = para(kinds, "71")
    assert len(p) == 4 and len(p[3]) == 2
    (s1, e1), (s2, e2) = p[3]
    assert data[s1:e1].decode().endswith("in Richtung")
    assert data[s2:e2].decode() == "tätig zu werden (vgl. Rn. 44)."
    (f,) = furn(kinds)
    assert data[f[0]:f[1]] == b"- 38 -" and e1 <= f[0] and f[1] <= s2
    assert para(kinds, "72") and not para(kinds, "tätig")
    # the page line is not words of any paragraph
    assert all(b"- 38 -" not in data[a:b] for u, k in kinds if k == "paragraph" for a, b in (u[3] if len(u) > 3 else [u[:2]]))


@pytest.mark.parametrize("line", ["-7-", "Seite 3 von 6", "- 2 \u2013", "\u2013 12 \u2013", "Seite 4"])
def test_page_line_forms(line):
    assert adapter.PAGE_LINE.fullmatch(line)
    data, units, kinds = lay(HEAD + "1   Der Senat hat in der\n\n%s\n\nSache entschieden.\n\n2   Weiter.\n" % line)
    assert [data[f[0]:f[1]].decode() for f in furn(kinds)] == [line.strip()]
    (p,) = para(kinds, "1 ")
    assert len(p) == 4 and data[p[3][1][0]:p[3][1][1]] == b"Sache entschieden."


@pytest.mark.parametrize("words", ["Der Senat hat 38 Fälle entschieden", "Randnummer - 3", "-- 5 --x"])
def test_not_page_lines(words):
    assert not adapter.PAGE_LINE.fullmatch(words)


def test_page_line_inside_a_block():
    data, units, kinds = lay(HEAD + "1   Der Senat hat in der\n- 2 -\nSache entschieden.\n\n2   Weiter.\n")
    (f,) = furn(kinds)
    assert data[f[0]:f[1]] == b"- 2 -"
    (p,) = para(kinds, "1 ")
    assert len(p) == 4 and data[p[3][1][0]:p[3][1][1]] == b"Sache entschieden."


def test_no_merge_before_numbered_paragraph():
    data, units, kinds = lay(HEAD + "1   Der Senat hat entschieden, weil\n\n- 2 -\n\n2   Weiter geht es.\n")
    assert len(furn(kinds)) == 1
    (p,) = para(kinds, "1 ")
    assert len(p) == 3 and para(kinds, "2 ")


def test_no_merge_before_lettered_item():
    data, units, kinds = lay(HEAD + "1   Der Senat prüft, ob\n\n- 2 -\n\naa) die Frist gewahrt ist.\n")
    assert len(furn(kinds)) == 1
    (p,) = para(kinds, "1 ")
    assert len(p) == 3 and para(kinds, "aa)")


def test_merge_after_sentence_end_when_lower_case():
    data, units, kinds = lay(HEAD + "1   Der Senat folgt dem Gericht, vgl. Urteil v. 1.\n\n- 2 -\n\nund weiter so.\n")
    (p,) = para(kinds, "1 ")
    assert len(p) == 4


def test_no_merge_after_sentence_end_upper_case():
    data, units, kinds = lay(HEAD + "1   Der Senat hat entschieden.\n\n- 2 -\n\nDie Kosten trägt der Bund.\n")
    (p,) = para(kinds, "1 ")
    assert len(p) == 3 and para(kinds, "Die Kosten")


def test_no_merge_after_judges_columns():
    data, units, kinds = lay(HEAD + "1   Der Senat hat entschieden.\n\nDr. Bier            Dr. Möller          Hahn\n\n"
                             "- 9 -\n\nbeglaubigt durch die Geschäftsstelle\n")
    assert len(furn(kinds)) == 1
    assert not any(len(u) > 3 for u, k in kinds)


@pytest.mark.parametrize("before,after", [
    ("1   Der Senat folgt der Rechtsprechung (vgl.", "BVerfG, Urteil vom 1. Mai 2000 - 1 BvR 1/00 -)."),
    ("1   Die Klägerin ist zu laden (im Folgenden:", "Kenntnisüberprüfung) und vorzumerken."),
    ("1   Er verweist auf das Urteil vom", "13. Januar 1993 - 6 C 1.92 - und die Folgen."),
    ("1   Er verweist auf das Urteil (BVerwG, Urteil vom 4.", "13. Januar 1993 - 6 C 1.92 -)."),
    ("1   Der Zuschlag beträgt 5 v.H.", "(BTDrucks 12/1234) und mehr."),
])
def test_merge_mid_sentence_cases(before, after):
    data, units, kinds = lay(HEAD + before + "\n\n- 2 -\n\n" + after + "\n\n2   Weiter.\n")
    assert len(furn(kinds)) == 1
    (p,) = para(kinds, "1 ")
    assert len(p) == 4 and data[p[3][1][0]:p[3][1][1]].decode() == after
    assert para(kinds, "2 ")


def test_date_without_open_context_stays_numbered():
    data, units, kinds = lay(HEAD + "1   Der Senat hat entschieden.\n\n- 2 -\n\n13. Januar war der Termin.\n")
    (p,) = para(kinds, "1 ")
    assert len(p) == 3


def test_closed_paren_sentence_end_upper_case_no_merge():
    data, units, kinds = lay(HEAD + "1   Der Senat hat entschieden (§ 198 GVG).\n\n- 2 -\n\nDie Kosten trägt der Bund.\n")
    (p,) = para(kinds, "1 ")
    assert len(p) == 3 and para(kinds, "Die Kosten")


def test_merge_plain_unit_between_margin_numbers():
    # bd0b63a3 shape: Rn 16 ends a sentence, the page continues it with an upper-case word, Rn 17 follows
    body = "Bezugsrahmen des vom Kläger geltend gemachten Anspruchs ist das gesamte Verfahren."
    data, units, kinds = lay(HEAD + "16   Der Anspruch besteht (§ 198 Abs. 6 Nr. 1 GVG).\n\n- 8 -\n\n" + body
                             + "\n\n17   aa) Weiter.\n")
    (p,) = para(kinds, "16")
    assert len(p) == 4 and data[p[3][1][0]:p[3][1][1]].decode() == body
    assert para(kinds, "17")


@pytest.mark.parametrize("mark", ["II", "B.", "Rechtsmittelbelehrung"])
def test_no_merge_of_section_mark_between_margin_numbers(mark):
    data, units, kinds = lay(HEAD + "9   Der Senat hat entschieden.\n\n- 4 -\n\n" + mark + "\n\n10   Die Revision.\n")
    (p,) = para(kinds, "9 ")
    assert len(p) == 3


def test_no_merge_when_next_number_skips():
    body = "Die Kosten des Verfahrens trägt die Klägerin nach der Vorschrift."
    data, units, kinds = lay(HEAD + "9   Der Senat hat entschieden.\n\n- 4 -\n\n" + body + "\n\n12   Weiter.\n")
    (p,) = para(kinds, "9 ")
    assert len(p) == 3


def _row(i, f, typ, date):
    return dict(decision_id=i, file=f, decision_type=typ, date=date, official_identifier="",
                official_url="https://example.invalid/" + i, source="fixture", case_number="", court_id="",
                level="", language="")


def test_build_shard_with_page_break(tmp_path, monkeypatch):
    record = run.record
    def fixture_record(court, row):
        rec = record(court, row)
        if not (rec.get("commit") or rec.get("release")):
            rec["release"] = "synthetic-fixture-v1"
        return rec
    monkeypatch.setattr(run, "record", fixture_record)
    hd = tmp_path / "de-bverwg"
    hd.mkdir()
    (hd / "de-pg.txt").write_text(REAL, encoding="utf-8")
    d = tmp_path / "s00"
    outcome, checks = run.build_shard([("de-bverwg", str(hd), _row("de-pg", "de-pg.txt", "B", "2020-01-02"))], "test", str(d))
    att = [json.loads(l) for l in open(d / "attempts.jsonl")]
    assert [a["status"] for a in att] == ["emitted"], att
    assert all(ok for _, _, ok in checks.values()), {k: v for k, v in checks.items() if not v[2]}
    for k in ("C03_sibling_overlap", "C03_ord", "C03_replay", "C02_content_model"):
        assert any(c.startswith(k) for c in checks), (k, sorted(checks))
    st = [json.loads(l) for l in open(d / "stats.jsonl")]
    assert st[0]["sha_ok"] is True and st[0]["unparsed"] == 0
    assert st[0]["unit_kinds"].get("furniture") == 1


def test_other_courts_fixtures_no_furniture():
    # the held FR/PL/NL copies print no page lines (census on b1.5 sources): their trees stay as they were
    from test_p6 import CASES
    for court, text, _ in CASES:
        data, units, kinds = lay(text, court)
        assert not furn(kinds) and not any(len(u) > 3 for u, k in kinds), court


def test_page_line_is_furniture_in_any_court():
    data, units, kinds = lay("HOGE RAAD DER NEDERLANDEN\n\n3. Beoordeling\n\n- 2 -\n\n"
                             "5. Beslissing De Hoge Raad: verwerpt het beroep.\n", "nl-hr")
    assert [data[f[0]:f[1]] for f in furn(kinds)] == [b"- 2 -"]
