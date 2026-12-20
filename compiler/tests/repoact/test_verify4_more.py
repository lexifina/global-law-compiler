"""Fixes from verify4 at d475ec4 (second set): an Isle of Man order whose section number 3 was lost
in print (the heading line still opens the section), an explanatory note after the last section, and
a Turkish heading under a division title printed over two lines."""
from compiler.frontends.repoact import passes
from compiler.tests.repoact.test_verify3_fixes import nodes, kind

IM = ("# Example (Appointed Day) Order 2008\n\n"
      "In exercise of the powers conferred by section 53 of the Example Act 2008, the following Order is hereby\n"
      "made:-\n"
      "1. Citation and interpretation\n(1) This Order may be cited as the Example Order 2008.\n"
      "2. Commencement\nThe Act shall come into operation on 1st August 2008.\n"
      "Saving for activities previously unregulated\n(1) This article applies where a person carries on an activity.\n"
      "(2) Section 4 shall not apply until 1st January 2009.\n"
      "4. Saving for certain activities carried on before November 2005\n(1) This article applies to trust services.\n"
      "5. Existing licences\n(1) An existing licence has effect as a licence.\n")


def test_im_lost_number_heading_opens_section():
    out, st = nodes(IM)
    p = kind(out, "provision")
    assert st["provisions"] == 5, (st["provisions"], [x[:30] for x in p])
    assert p[2].startswith("Saving for activities previously unregulated")
    assert "4. Saving" not in p[2] and p[3].startswith("4. Saving")
    assert "Saving for activities" not in p[1]


def test_im_gap_needs_one_candidate_negative():
    # adjacent negative: two unnumbered capitalised heading lines, each followed by "(1)", in the gap:
    # no line opens section 3
    lines = ["1. Citation", "(1) Text.", "2. Commencement", "Text.", "Saving for activities",
             "(1) Text.", "Other transitional matters", "(1) Text.", "4. Saving for others", "(1) Text."]
    found = [(0, "1"), (2, "2"), (8, "4")]
    assert passes._gap_heads(lines, found) == found
    lines1 = lines[:6] + ["(2) More text.", "(3) More text."] + lines[8:]
    assert passes._gap_heads(lines1, found) == [(0, "1"), (2, "2"), (4, "3"), (8, "4")]


def test_im_gap_heading_needs_paragraph_one_negative():
    lines = ["1. Citation", "(1) Text.", "2. Commencement", "Text.", "Saving for activities",
             "This line is prose.", "4. Saving for others", "(1) Text."]
    found = [(0, "1"), (2, "2"), (6, "4")]
    assert passes._gap_heads(lines, found) == found


NOTE = ("4\nTreasury\n\nEXPLANATORY NOTE\n(This note is not part of the Order.)\n"
        "This Order brings the Example Act 2008 into force on 1st August 2008 (article 2).\n")


def test_explanatory_note_after_last_section_is_furniture():
    out, st = nodes(IM + NOTE)
    p = kind(out, "provision")
    assert st["provisions"] == 5
    assert "EXPLANATORY NOTE" not in p[-1] and p[-1].startswith("5. Existing licences")
    assert any(t.startswith("EXPLANATORY NOTE") for t in kind(out, "furniture"))


def test_explanatory_heading_without_disclaimer_stays_negative():
    # adjacent negative: without "(This note is not part of the ...)" the lines stay in the provision
    out, st = nodes(IM + NOTE.replace("(This note is not part of the Order.)\n", ""))
    p = kind(out, "provision")
    assert "EXPLANATORY NOTE" in p[-1]


TR = ("YÖNETMELİK\nÖrnek Yönetmeliği\nBİRİNCİ BÖLÜM\nAmaç ve Kapsam\nAmaç\n"
      "MADDE 1 – (1) Amaç örnektir.\nKapsam\nMADDE 2 – (1) Kapsam örnektir.\n"
      "İKİNCİ BÖLÜM\nAraç Kriterleri, Servis Hizmeti ve\nDenetim Esasları\nServis\nkriterleri\n"
      "MADDE 3 – (1) Servis araçları kriterlere uyar.\n"
      "Yürürlük\nMADDE 4 – (1) Bu Yönetmelik yayımı tarihinde yürürlüğe girer.\n")


def test_tr_heading_under_two_line_division_title():
    out, st = nodes(TR)
    p = kind(out, "provision")
    assert st["provisions"] == 4, st["provisions"]
    assert p[2].startswith("Servis\nkriterleri\nMADDE 3"), p[2][:40]
    assert "Servis" not in p[1]
    lines = TR.split("\n")
    top = lines.index("MADDE 3 – (1) Servis araçları kriterlere uyar.")
    assert passes._tr_after_div_title(lines, lines.index("İKİNCİ BÖLÜM"), top) == top - 2


def test_tr_one_line_division_title_negative():
    # adjacent negative: a one-line title is read by the ordinary rule; the helper returns None
    lines = ["İKİNCİ BÖLÜM", "Denetim Esasları", "Servis", "kriterleri", "MADDE 3 – (1) Metin."]
    assert passes._tr_after_div_title(lines, 0, 4) is None
    out, st = nodes(TR.replace("Araç Kriterleri, Servis Hizmeti ve\nDenetim Esasları\n", "Denetim Esasları\n"))
    p = kind(out, "provision")
    assert st["provisions"] == 4 and p[2].startswith("Servis\nkriterleri\nMADDE 3")


# verify4 follow-up (sample rerun at b17442c): IM SD 319/2008, section 3 printed without its number under
# a cross-heading, its body opening "Subject to ..." with no "(1)"; section 5 cites "Article 3(a)".
GAP = ["1. Citation", "(1) Text.", "2. Authorisation of use of Course", "(1) Text.",
       "or section of the cycle trials.", "Regulation of traffic etc.", "Suspension of right of way etc.",
       "Subject to Article 4, during any closure period -", "(a) the right of way is suspended.",
       "4. Regulation of traffic on side roads", "Subject to Articles 5 and 6, text.",
       "5. Exemptions from Article 3", "(1) Article 3(a) does not apply to vehicles."]
GAP_FOUND = [(0, "1"), (2, "2"), (9, "4"), (11, "5")]


def test_im_gap_heading_run_opens_cited_section():
    assert passes._gap_heads(GAP, GAP_FOUND) == [(0, "1"), (2, "2"), (5, "3"), (9, "4"), (11, "5")]


def test_im_gap_heading_run_needs_citation_negative():
    # adjacent negative: nothing outside the gap cites Article 3: no line opens section 3
    lines = GAP[:11] + ["5. Exemptions from Article 6", "(1) Article 6(a) does not apply to vehicles."]
    assert passes._gap_heads(lines, GAP_FOUND) == GAP_FOUND


def test_im_gap_heading_run_needs_sentence_end_before_negative():
    # adjacent negative: the line above the run continues a sentence: the run is body text
    lines = GAP[:4] + ["or section of the cycle trials under the"] + GAP[5:]
    assert passes._gap_heads(lines, GAP_FOUND) == GAP_FOUND
