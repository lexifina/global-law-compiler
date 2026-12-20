"""Provisions are closed at a division heading or a bare annex or reservations caption inside their extent
(shared common/span_close), not at a right-column heading of a two-column page, a section unit inside an
article, a mixed-case title, an article title or an annex named inside a sentence; gaps become unparsed."""
EN = "The parties shall apply this agreement from the first day of the year and the other party.\n"
TAIL = "                          CHAPTER XVI.          FINAL PROVISIONS\n"


def _plan(pages):
    from compiler.frontends.un_pdf import adapter, extract
    ex = extract.split(("\f".join(pages) + "\f").encode())
    A = ex["text"]
    return A, [(k, s, e, d if k != "provision" else d[1]) for k, s, e, d, r in adapter.plan(A, ex["page_map"])]


def _at(A, parts, needle):
    k = A.index(needle.encode())
    return next(p for p in parts if p[1] <= k < p[2])


def test_indented_chapter_heading_closes_article():
    A, P = _plan(["Article 1\n" + EN + "Article 2\n" + EN + EN + "\n" + TAIL + "\n" + EN + EN])
    assert _at(A, P, "CHAPTER XVI")[0] == "heading"
    assert _at(A, P, "Article 2")[2] <= A.index(b"CHAPTER XVI")


def test_section_unit_inside_article_is_not_a_cut():
    A, P = _plan(["Article 1\n" + EN + "Article 2\n" + EN + "\n        Section 1.01   Scope\n\n" + EN])
    assert _at(A, P, "Section 1.01")[:1] + _at(A, P, "Section 1.01")[3:] == ("provision", 2)


def test_mixed_case_title_is_not_a_cut():
    A, P = _plan(["Article 1\n" + EN + "Article 2\n" + EN + "\n        CHAPTER VI.   DEFINITIONS of TERMS\n\n" + EN])
    assert _at(A, P, "DEFINITIONS of")[0] == "provision"


def test_right_column_heading_in_two_columns_is_not_a_cut():
    L = "left column text of the convention goes on here".ljust(52)
    R = "right column text continues on the page"
    body = "".join(L + R + "\n" for _ in range(7))
    page = "Article 1\n" + EN + "Article 2\n" + body + " " * 60 + "CHAPTER IV\n" + body
    A, P = _plan([page])
    assert _at(A, P, "CHAPTER IV")[0] == "provision"


def test_bare_annex_caption_after_sentence_is_annex():
    A, P = _plan(["Article 1\n" + EN + "Article 2\n" + EN + EN + "\n                    ANNEX\n\n" + EN + EN])
    assert _at(A, P, "ANNEX")[0] == "unparsed" and _at(A, P, "ANNEX")[3] == "annex"
    assert _at(A, P, "Article 2")[0] == "provision"


def test_annex_named_in_sentence_is_not_a_cut():
    A, P = _plan(["Article 1\n" + EN + "Article 2\n" + EN + "the goods referred to in\nAnnex F.\n" + EN])
    assert _at(A, P, "Annex F")[0] == "provision"


def test_annex_running_head_is_not_a_cut():
    A, P = _plan(["Article 1\n" + EN + "Article 2\n" + EN + EN + "Annexe\npage 2\n\n" + EN])
    assert _at(A, P, "page 2")[0] == "provision"


def test_reservations_title_of_article_is_not_a_cut():
    A, P = _plan(["Article 1\n" + EN + "Article 2\n\n          RESERVATIONS\n\n" + EN + EN])
    assert _at(A, P, "RESERVATIONS")[0] == "provision"


def test_every_byte_owned():
    from compiler.frontends.common import span_close as SC
    A, P = _plan(["Article 1\n" + EN + "Article 2\n" + EN + EN + "\n" + TAIL + "\n" + EN, "ANNEX\n" + EN])
    assert sorted((s, e) for _, s, e, _ in P)[0][0] == 0
    pos = 0
    for _, s, e, _ in sorted(P, key=lambda p: p[1]):
        assert s == pos
        pos = e
    assert pos == len(A)


# Real text: unts-i-12652 (International Cocoa Agreement 1972), extracted stream offsets 95882-97516.
R12652 = (
    "Article 62.      COMPLAINTS AND ACTION BY THE COUNCIL\n"
    "     (1) Any complaint that any member has failed to fulfil its obligations under\n"
    "this Agreement shall, at the request of the member making the complaint, be\n"
    "referred to the Council, which shall consider it and make a decision on the matter.\n"
    "     (4) A member whose voting rights are suspended under paragraph (3) shall\n"
    "remain liable for its financial and other obligations under this Agreement.\n"
    "                          CHAPTER XVI.          FINAL PROVISIONS\n\n"
    "                                   Article 63.       SIGNATURE\n"
    "     This Agreement shall be open for signature at United Nations Headquarters\n"
    "from 15 November 1962 until and including 15 January 1973 by any Government\n"
    "invited to the United Nations Cocoa Conference, 1972.\n")


def test_real_12652_chapter_after_last_paragraph_closes_article():
    A, P = _plan(["".join("Article %d.\n%s" % (i, EN) for i in range(1, 62)) + R12652 + EN])
    assert _at(A, P, "CHAPTER XVI.")[0] == "heading"
    assert _at(A, P, "remain liable")[0] == "provision"
    assert _at(A, P, "remain liable")[2] <= A.index(b"CHAPTER XVI.")


# Real layout: mtdsg-xi-a-1 offset 79281, a right-column chapter heading whose title lines run beside
# a left-column article label: the heading belongs to the other column.
RXIA1 = (
    "on behalf of or under instructions from the holder of the\n"
    "temporary importation document.\n"
    + " " * 98 + "CHAPTER V\n\n"
    + " " * 76 + "EXTENSION OF VALIDITY AND RENEWAL OF\n"
    "                          Article 13\n"
    + " " * 80 + "TEMPORARY IMPORTATION PAPERS\n"
    "  1. The weight to be declared on temporary importation\n"
    "papers is the net weight of the vehicles. It shall be expressed\n")


def test_real_xi_a_1_right_column_chapter_beside_left_article_is_not_a_cut():
    A, P = _plan(["".join("Article %d\n%s" % (i, EN) for i in range(1, 13)) + RXIA1 + EN])
    assert _at(A, P, "CHAPTER V")[0] == "provision"


def test_annex_caption_followed_by_letter_page_head_is_not_a_cut():
    # mtdsg-xii-5 offset 62561: "Annexe" then an OCR page head "page J" is running page furniture
    A, P = _plan(["Article 1\n" + EN + "Article 2\n" + EN + EN + "Annexe\npage J\n\n" + EN + EN])
    assert _at(A, P, "Annexe")[0] == "provision"
    assert _at(A, P, "page J")[0] == "provision"


def test_right_indented_title_before_indented_next_article_not_two_columns():
    A, P = _plan(['Article 1\n' + EN + ' ' * 44 + 'TITLE II\n\n     Article 2\n' + EN])
    assert _at(A, P, 'TITLE II')[0] == 'heading'
