"""Cases from the f-gazette B1.3 verdict (16 Dec): markdown heading markers, letter subparts,
spaced ANNEXE under a bare label line, Thai countersignature; hu final-provisions lines."""
from compiler.frontends.common.furniture import trailing_for
from compiler.frontends.common.heading_sets import headings_for
from compiler.frontends.common.span_close import DEFAULT_TRAILING, close_span

US = ("1. The authority citation for part 52 continues to read as follows:\n\n## Authority:\n\n"
      "42 U.S.C. 7401 et seq.\n\n## Subpart SS\u2014Texas\n\n2. Section 52.2270 is amended\n").encode()


def test_md_subpart_letters_cut():
    cut, why = close_span(US, 0, len(US), headings=headings_for("us_cfr"), strip_md=True)
    assert why == "heading"
    assert US[cut:].lstrip(b"\n").startswith("## Subpart SS".encode())


def test_md_default_off_keeps_old_span():
    cut, why = close_span(US, 0, len(US), headings=headings_for("us_cfr"))
    assert (cut, why) == (len(US), None)


def test_md_part_after_amended_as_follows():
    d = ("Intro text.\n\nFor reasons set forth above, 45 CFR 1611 is amended as follows:\n\n"
         "## PART 1611\u2014ELIGIBILITY\n\n1. The authority citation\n").encode()
    cut, why = close_span(d, 0, len(d), strip_md=True)
    assert why == "heading" and d[cut:].lstrip(b"\n").startswith(b"## PART 1611")


def test_md_authority_colon_not_cut():
    d = b"1. The authority citation reads:\n\n## Authority:\n\n42 U.S.C. 7401\n"
    assert close_span(d, 0, len(d), headings=headings_for("us_cfr"), strip_md=True) == (len(d), None)


def test_subpart_running_text_not_cut():
    d = "(a) as provided in\nSubpart B of this part, the operator shall\n".encode()
    assert close_span(d, 0, len(d), headings=headings_for("us_cfr"))[1] is None


def test_fr_spaced_annexe_takes_bare_label_line():
    d = ("### Article 22\n\nLe directeur ... au Journal officiel de la R\u00e9publique fran\u00e7aise.\n\n"
         "### Article\n\nA N N E X E A\n\n### LISTE DES EMPLOIS\n").encode()
    cut, why = close_span(d, 0, len(d), trailing=DEFAULT_TRAILING + trailing_for("fr"),
                          bind_forward=[r"#{1,6}\s+Article\s*$"])
    assert why == "trailing" and d[cut:].lstrip(b"\n").startswith(b"### Article\n\nA N N E X E")
    cut2, _ = close_span(d, 0, len(d), trailing=DEFAULT_TRAILING + trailing_for("fr"))
    assert d[cut2:].lstrip(b"\n").startswith(b"A N N E X E")


def test_th_countersignature():
    d = ("\u0e21\u0e32\u0e15\u0e23\u0e32 \u0e54 \u0e43\u0e2b\u0e49\u0e23\u0e31\u0e10\u0e21\u0e19\u0e15\u0e23\u0e35\n"
         "\u0e1c\u0e39\u0e49\u0e23\u0e31\u0e1a\u0e2a\u0e19\u0e2d\u0e07\u0e1e\u0e23\u0e30\u0e23\u0e32\u0e0a\u0e42\u0e2d\u0e07\u0e01\u0e32\u0e23\n"
         "\u0e1e\u0e25\u0e40\u0e2d\u0e01 \u0e1b\u0e23\u0e30\u0e22\u0e38\u0e17\u0e18\u0e4c\n").encode()
    cut, why = close_span(d, 0, len(d), trailing=trailing_for("th"))
    assert why == "trailing" and d[:cut].decode().count("\n") == 1


def test_hu_final_heading_and_clause():
    d = "24. \u00a7 E rendelet a kihirdet\u00e9s\u00e9t k\u00f6vet\u0151 napon l\u00e9p hat\u00e1lyba.\n\nZ\u00e1r\u00f3 rendelkez\u00e9sek\n\n25. \u00a7\n".encode()
    cut, why = close_span(d, 0, len(d), headings=headings_for("hu", "hu_final"))
    assert why == "heading" and d[cut:].lstrip(b"\n").startswith("Z\u00e1r\u00f3".encode())
    d2 = "5. \u00a7 Hat\u00e1lyba l\u00e9p.\nZ\u00c1RAD\u00c9K\nEzt a rendeletet ...\n".encode()
    assert close_span(d2, 0, len(d2), trailing=trailing_for("hu"))[1] == "trailing"
