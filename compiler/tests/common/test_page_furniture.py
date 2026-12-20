"""common/page_furniture.py: page numbers, running heads and gazette page heads, read on real documents.

The cases are excerpts of land-act sources whose provisions held page furniture at 8e037c0d (W2 census
reading, 18 Dec 2026: KP, YE, SD, CF, MA); page_furniture_cases/SOURCES.json names each source, its
sha256 and the byte slice.  Byte accounting: every span found is one whole line, made only of furniture,
and removing the spans leaves every other byte of the text in order.
"""
import json
import os
import re

import pytest

from compiler.frontends.common import page_furniture as PF

HERE = os.path.join(os.path.dirname(__file__), "page_furniture_cases")

# file -> the exact lines that are furniture, in order
EXPECTED = {
    "kp_unido_1999_19": ["41", "42"],
    "kp_doalos_1977": ["Page 1"],
    "ye_hocc_2025_68": ["1", "2", "3"],
    "sd_cbos_2010_6": ["1", "2", "3"],
    "cf_arrete_2026_0022": [
        "Ministére des Finances et du Budget, Avenue Abdel Gamal Nasser. BP : 912 Bangui (RCA)",
        "Tél : +236.21.61.38.28/+236.21.61.46.15/Fax :+236.21.61.41.87",
        "Site : www.finances.gouv.cf",
        "Ministére des Finances et du Budget, Avenue Abdel Gamal Nasser. BP : 912 a (RCA)",
        "Tél : +236.21.61.38.28/+236.21.61.46.15/Fax :+236.21.61.41.87",
        "Site : www.finances.gouv.cf",
        "Ministére des Finances et du Budget, Avenue Abdel Gamal Nasser. BP : 912 Bangui (RCA)",
        "Tél : +236.21.61.38.28/+236.21.61.46.15/Fax :+236.21.61.41.87",
        "Site : www.finances.gouv.cf",
    ],
    "ma_decree_2_23_245": ["2594 BULLETIN OFFICIEL Nº 7454 – 14 joumada I 1447 (6-11-2025)",
                           "Nº 7454 – 14 joumada I 1447 (6-11-2025) BULLETIN OFFICIEL 2595"],
}


def _read(name):
    with open(os.path.join(HERE, name + ".txt"), "rb") as f:
        return f.read()


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_real_documents(name):
    data = _read(name)
    found = PF.spans(data)
    assert [data[s:e].decode() for s, e, _ in found] == EXPECTED[name]


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_byte_accounting(name):
    """Each span is a whole line's non-blank bytes; what is left is the text minus those lines only."""
    data = _read(name)
    found = PF.spans(data)
    for s, e, role in found:
        a = data.rfind(b"\n", 0, s) + 1
        z = data.find(b"\n", e)
        z = len(data) if z < 0 else z
        assert not data[a:s].strip() and not data[e:z].strip(), "not a whole line"
        assert role in ("folio", "running_head")
    kept = bytearray()
    p = 0
    for s, e, _ in found:
        kept += data[p:s]
        p = e
    kept += data[p:]
    assert len(kept) + sum(e - s for s, e, _ in found) == len(data)
    # no word of the law text is lost: every non-furniture line is still there, in order
    lines = [ln for ln in data.decode().split("\n")]
    gone = {i for i, ln in enumerate(lines) if ln.strip() in EXPECTED[name]}
    assert [ln.strip() for i, ln in enumerate(lines) if i not in gone and ln.strip()] == \
        [ln.strip() for ln in kept.decode().split("\n") if ln.strip()]


def test_sources_listed():
    with open(os.path.join(HERE, "SOURCES.json"), encoding="utf-8") as f:
        meta = json.load(f)
    assert sorted(meta) == sorted(EXPECTED)
    assert all(re.fullmatch(r"[0-9a-f]{64}", m["source_sha256"]) for m in meta.values())


PAD = ("The competent authority shall keep the register up to date and shall publish it in the manner "
       "laid down by the Minister, after consulting the bodies concerned and the public at large. ") * 3


def _doc(*pieces):
    return "\n".join(pieces).encode()


def test_numbered_items_are_not_pages():
    # a bare item number on its own line, then a sentence that starts with a capital: no print layout
    data = _doc("1", "", PAD, "", "2", "", PAD, "", "3", "", PAD)
    assert PF.spans(data) == []


def test_wrapped_line_that_repeats_is_text():
    # YE: "... shall be published in the" / "official Gazette." is law text, however often it repeats
    data = _doc(PAD, "published in the", "official Gazette.", "", PAD, "published in the", "official Gazette.",
                "", PAD, "published in the", "official Gazette.")
    assert PF.spans(data) == []


def test_labels_headings_tables_and_form_lines_are_text():
    data = _doc("## Article 1", "", PAD, "", "## Article 1", "", PAD, "",
                "Article 7. A foreign-invested business shall", PAD,
                "Article 7. A foreign-invested business shall", PAD,
                "| Site : www.example.org |", PAD, "| Site : www.example.org |", PAD,
                "(If the answer is yes give the details)…………", PAD,
                "(If the answer is yes give the details)…………", PAD,
                "(If the answer is yes give the details)…………")
    assert PF.spans(data) == []


def test_cue_line_inside_a_paragraph_is_text():
    # a repeated address line that runs on into a sentence is not a footer
    data = _doc(PAD, "Site : www.example.org", "where the forms are published.", "", PAD,
                "Site : www.example.org", "where the forms are published.")
    assert PF.spans(data) == []


def test_lone_number_needs_cut_and_layout():
    plain = _doc(PAD, "", "7", "", PAD)
    assert PF.spans(plain) == []
    cut = _doc(PAD + " and the", "                    7", "", "", "procedure that follows.")
    found = PF.spans(cut)
    assert [cut[s:e] for s, e, _ in found] == [b"7"]


def test_footnote_numbers_are_not_pages():
    # IN/VN consolidated texts: a footnote's number on its own line, blank lines before, its words right after
    data = _doc(PAD, "", "", "1", "Vide Notification No. 5, dated 31st March, 2017.", PAD, "", "",
                "2", "Substituted by Act 12 of 2019.", PAD)
    assert PF.spans(data) == []


def test_sentence_naming_the_gazette_is_text():
    # pdffam b1v7 screen: law text and a footnote that name the gazette and carry a number
    data = _doc(PAD, "", "All such rules shall be published in the 2[Official Gazette] 12", "", PAD, "",
                "1 Subs by A.O. 1975, for ''local official Gazette''", "", PAD)
    assert PF.spans(data) == []
    head = _doc(PAD, "", "KHYBER PAKHTUNKHWA GOVERNMENT GAZETTE, EXTRAORDINARY, 4TH AUGUST, 2023 17", "", PAD)
    assert [head[s:e] for s, e, _ in PF.spans(head)] == [
        b"KHYBER PAKHTUNKHWA GOVERNMENT GAZETTE, EXTRAORDINARY, 4TH AUGUST, 2023 17"]


def test_gazette_head_copies_spaced_differently():
    # land-act sample l:pl-annopolu 351 (error at 7b8d1d07): one copy of the head has a double space
    data = _doc(PAD, "", "Dziennik Urzędowy Województwa Lubelskiego Nr 16 – 896 – Poz. 351", "", PAD, "",
                "Dziennik  Urzędowy Województwa Lubelskiego Nr 16 – 897 – Poz. 351", "", PAD)
    found = PF.spans(data)
    assert all(data[s:e].startswith(b"Dziennik") for s, e, _ in found)


def test_restarting_numbers_are_not_pages():
    # repoact b1 act-1874-bombay-03: footnote numbers 1, 2, 3 on every page, centred like page numbers
    lines = []
    for _page in range(3):
        for j in (1, 2, 3):
            lines += [PAD + " refers", "               %d" % j, "", "", "to it."]
    data = _doc(*lines)
    assert PF.spans(data) == []


def test_hyphenated_word_end_is_not_initials():
    # landact sample l:de-gemmingen, l:hr-zabok at e8f6021c: "Bürgermeis-" / "ter." is one word, not page-foot initials
    for a, b in (("Zuständig ist der Bürgermeis-", "ter."), ("II. ODREĐIVANJE KOMUNALNIH DJELATNO-", "STI")):
        data = _doc(PAD, a, b, "", "Der Rat beschließt. " + PAD)
        assert PF.spans(data) == []


def test_form_lines_notes_and_marks_are_not_running_heads():
    # repo_prov b17 "- Fax number: ()" (a form inside a provision), gazette b1r15 JO note, publisher "«" lines
    for line in ("- Fax number: ()", "Vous pouvez consulter le tableau dans le JOn° 123 du 05/03/2020 texte numéro 12", "«"):
        data = _doc(PAD, "", line, "", PAD, "", line, "", PAD, "", line, "", PAD)
        assert PF.spans(data) == [], line


def test_page_number_printed_twice_on_a_page():
    # land-act sample l:pl-rajgrodzie: "221" / "221" at a page break, then "222" / "222"
    data = _doc(PAD + " and", "                    221", "221", "", "", "the next. " + PAD + " with",
                "                    222", "222", "", "", "the rest. " + PAD)
    assert [data[s:e] for s, e, _ in PF.spans(data)] == [b"221", b"221", b"222", b"222"]


def test_short_clause_in_other_scripts_is_not_initials():
    # repoact tests/test_lines KO: "특례를 둔다." (two short Korean words, a whole clause) before a blank line
    data = _doc("## 제3조의2(특례)", "", "특례를 둔다.", "", "## 제4조(시행)", "", "공포한 날부터 시행한다.")
    assert PF.spans(data) == []


def test_letter_spaced_article_label_is_not_a_running_head():
    # un_pdf sample (UN treaty): "- 7 -" page numbers with "A r t i c l e  45" headings next to them
    lines = []
    for k in range(4):
        lines += [PAD + " and", "", "", "                 -   %d   -" % (k + 7), "                 A r t i c l e       %d" % (45 + k), "",
                  "The Parties agree. " + PAD]
    data = _doc(*lines)
    assert all(b"A r t" not in data[s:e] for s, e, _ in PF.spans(data))


def test_two_numbers_must_be_consecutive():
    # repoact PL (accepted country) uchwala-2026-liii-542: taxi tariffs "1" and "3" in a table cut a line each
    data = _doc("TARYFA    administracyjnych miasta Radomia      1 km - ........... zl", "1",
                "w dni powszednie od 22.00 do 6.00. " + PAD,
                "TARYFA         w dni powszednie od 6.00 do 22.00        1 km - ........... zl", "3",
                "w dni powszednie od 22.00 do 6.00. " + PAD)
    assert PF.spans(data) == []


def test_number_after_a_reference_word_is_text():
    # landprov l:de-beilstein erschliessungsbeitragssatzung: "nach Satz" / "1" / "die ..." is one sentence
    data = _doc(PAD + " nach Satz", "1", "die Gemeinde. " + PAD + " und der", "                2", "", "",
                "Rest. " + PAD + " der", "                3", "", "", "Ende. " + PAD)
    assert [data[s:e] for s, e, _ in PF.spans(data)] == [b"2", b"3"]


def test_inserted_article_suffix_is_not_initials():
    # publisher b1 (IT): "Art. 3" / "bis." printed on a line of its own
    data = _doc(PAD + ".", "bis.", "", "Il comune provvede. " + PAD)
    assert PF.spans(data) == []


def test_linked_source_line_is_not_a_running_head():
    # p9-lang BE: "(1)<DCFR [2019-05-05/12](https://www.ejustice...)>" repeats as an amendment note
    line = "(1)<DCFR [2019-05-05/12](https://www.ejustice.just.fgov.be/x)>"
    data = _doc(PAD, "", line, "", PAD, "", line, "", PAD)
    assert PF.spans(data) == []


def test_number_inside_a_table_is_text():
    # landprov-2 l:lv-local (RTU Kipsala rules): a table read one cell per line; the storey numbers 2, 3, 4
    # between "līdz 220" and "līdz 7 1" cut no sentence and are no page numbers
    rows = []
    for k in (2, 3, 4):
        rows += [PAD, "Nr.", "6%d." % k, "2", "līdz 220", str(k), "līdz 7 1", "30"]
    data = _doc(*rows, PAD)
    assert PF.spans(data) == []


def test_gazette_cited_with_its_page_is_not_a_running_head():
    # landprov-2 s:br-sp decreto-2025-70049 and lei-2018-16766: rectification notes; 2:eu: the OJ reference line
    for line in ("Retificação - Diário Oficial Executivo Seção 1 05/12/2025, p. 17",
                 "Journal officiel n° L 249 du 10/11/1971 p. 0048 - 0051"):
        data = _doc(PAD, line, "ARTIGO 1 - " + PAD, "", PAD, line.replace("1", "2"), "ARTIGO 2 - " + PAD)
        assert PF.spans(data) == []


def test_table_row_naming_the_gazette_is_not_a_running_head():
    # landprov-2 s:ar-b ley 12233: the budget item "10425 - PRODUCIDO BOLETIN OFICIAL" between figure cells
    rows = []
    for v in ("500.000", "0"):
        rows += [PAD, "0", "10425 - PRODUCIDO BOLETIN OFICIAL", v, PAD]
    assert PF.spans(_doc(*rows)) == []


def _carve(data, label, **kw):
    th = "t"
    trim = lambda A, s, e: (lambda a, b: (a, b) if a < b else None)(
        s + len(A[s:e]) - len(A[s:e].lstrip()), e - len(A[s:e]) + len(A[s:e].rstrip()))
    nodes = [dict(node_key="p", parent_key="r", kind="provision", label_raw=label, segments=[[th, 0, len(data), None]])]
    made = []
    PF.carve(nodes, data, th, lambda k, p, s, e, **x: made.append(data[s:e]), trim, labelled=True, **kw)
    return made, nodes[0]["segments"]


def test_unnumbered_provision_gives_up_explicit_page_lines_only():
    # landprov-2 l:tr: a council decision held whole as one unnumbered provision keeps "Karar No" heads and
    # bare numbers, and gives up "-2-" / "Sayfa 1 / 2" when unlabelled_explicit is set
    head = "Karar No: 1078 14.08.2026"
    data = _doc(head, "", PAD + " and the", "-2-", "council decided. " + PAD, "", head, "", PAD + " and", "Sayfa 2 / 2",
                "the end. " + PAD)
    assert _carve(data, None)[0] == []
    made, segs = _carve(data, None, unlabelled_explicit=True)
    assert made == [b"-2-", b"Sayfa 2 / 2"]
    assert [g[3] for g in segs] == ["lead_in", "between", "closing"]
    assert _carve(data, "1.", unlabelled_explicit=True)[0] == []      # numbered provisions: the labelled pass


def test_front_matter_is_never_read():
    data = _doc("---", "title: Page 1", "pages: 2", "---", "", PAD)
    assert PF.spans(data) == []


def test_inside():
    found = [(10, 12, "folio"), (50, 60, "running_head"), (90, 95, "folio")]
    assert PF.inside(found, 11, 96) == [(50, 60, "running_head"), (90, 95, "folio")]
    assert PF.inside(found, 0, 59) == [(10, 12, "folio")]
