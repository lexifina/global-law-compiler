"""Controls for the d93866d review findings (KR consecutive addenda, CZ unread scan page, HU chapters,
IT closing, history note, page lines, OCR section numerals, annex and closing headings)."""
from compiler.tests.repoact.test_repoact import rec, bundle, all_pass


def run(text, name, **kw):
    b, [(tid, st)] = bundle([(rec(name, **kw), text.encode("utf-8"))])
    all_pass(b)
    return st, [(n["kind"], (n.get("ext") or {}).get("step")) for n in b.rows("node")]


def kinds(ks, k):
    return [s for kk, s in ks if kk == k]


KR = ("## 제1조(목적)\n\n제1조(목적) 이 조례는 목적을 정한다.\n\n"
      "## 부 칙 <제1호, 2001ㆍ1ㆍ1>\n\n부 칙\n\n이 조례는 공포한 날부터 시행한다.\n\n"
      "## 부 칙 <제2호, 2005ㆍ1ㆍ1>\n\n부 칙\n\n이 조례는 2005년 1월 1일부터 시행한다.\n\n"
      "## 부 칙 <제3호, 2010ㆍ1ㆍ1>\n\n부 칙\n\n## 제1조(시행일)\n\n제1조(시행일) 이 조례는 공포한 날부터 시행한다.\n")


def test_kr_consecutive_addenda_stay_apart():
    st, ks = run(KR, "krc", line_reading="ko")
    assert kinds(ks, "division") == ["add:1", "add:2", "add:3"]
    assert st["provisions"] == 4


def test_kr_addendum_with_article_has_no_extra_provision():
    t = KR.split("## 부 칙 <제1호")[0] + "## 부 칙 <제3호" + KR.split("## 부 칙 <제3호")[1]
    st, ks = run(t, "krd", line_reading="ko")
    assert st["provisions"] == 2


CZ = ("Zákon č. 1/1990\n\n§ 1\n\nText prvního paragrafu.\n\n§ 2\n\nText druhého.\n\n"
      "[strana 3: text skenu nebyl rozpoznán]\n\nzbytek strany\n\n§ 3\n\nTento zákon nabývá účinnosti dnem vyhlášení.\n")


def test_cz_unread_scan_page_is_unparsed():
    st, ks = run(CZ, "cz")
    assert st["provisions"] == 3 and st["unparsed"] == 1


def test_cz_without_gap_marker_has_no_unparsed():
    st, ks = run(CZ.replace("[strana 3: text skenu nebyl rozpoznán]\n\n", ""), "czn")
    assert st["provisions"] == 3 and st["unparsed"] == 0


HU = "1990. évi I. törvény\n\nI. FEJEZET\n\n1. §\n\nElső szakasz.\n\nII. FEJEZET\n\n2. §\n\nMásodik szakasz.\n\n3. §\n\nHarmadik.\n"


def test_hu_fejezet_opens_chapters():
    st, ks = run(HU, "hu")
    assert kinds(ks, "division") == ["chap:1", "chap:2"] and st["provisions"] == 3


def test_hu_single_fejezet_opens_nothing():
    st, ks = run(HU.replace("II. FEJEZET\n\n", ""), "hun")
    assert kinds(ks, "division") == []


IT = ("Legge regionale 1/2007\n\nArt. 1\n\nPrimo articolo.\n\nArt. 2\n\nLa presente legge entra in vigore.\n\n"
      "Napoli, 15 giugno 2007\n\nBASSOLINO\n")


def test_it_place_date_closing_is_furniture():
    st, ks = run(IT, "it")
    assert st["provisions"] == 2 and len(kinds(ks, "furniture")) == 1


def test_it_place_date_mid_text_does_not_cut():
    t = IT.replace("BASSOLINO\n", "La legge si applica dal giorno seguente.\n\n" * 8)
    st, ks = run(t, "itn")
    assert st["provisions"] == 2 and kinds(ks, "furniture") == []


US = ("ORDINANCE\n\nSECTION I. Purpose.\n\nText one.\n\nSECTION II. Definitions.\n\n"
      "Text two refers to Section IV, below, and to Section 2-32-455(b).\n\nSECTION HI -- Scope.\n\nText three.\n\n"
      "SECTION IV. Effect.\n\nText four.\n\nEXHIBIT A\n\nMap of area.\n\n"
      "INTRODUCED AND READ by the Council this 1st day.\n")


def test_us_ocr_numeral_section_annex_and_closing():
    st, ks = run(US, "us")
    assert st["provisions"] == 4
    assert len(kinds(ks, "annex")) == 1
    assert len(kinds(ks, "furniture")) == 1


def test_us_section_reference_in_text_does_not_split():
    st, ks = run(US.replace("SECTION HI -- Scope.\n\nText three.\n\n", ""), "usn")
    assert st["provisions"] == 3


def test_us_ocr_numeral_out_of_sequence_does_not_split():
    st, ks = run(US.replace("SECTION HI -- Scope.", "SECTION VH -- Scope."), "uso")
    assert st["provisions"] == 3


def test_page_of_with_version_keeps_provision_count():
    t = US.replace("Text three.\n\n", "Text three.\n\nVer. 01-01-12 Page 1 of 13\n\ncontinued text.\n\n")
    st, ks = run(t, "usp")
    assert st["provisions"] == 4


def test_history_parenthesis_tail_is_note():
    t = "LEY 1\n\nArtículo 1\n\nTexto del artículo.\n\nArtículo 2\n\nTexto final.\n\n(G.O. 10, 2019, § 1)\n"
    st, ks = run(t, "go")
    assert st["provisions"] == 2 and len(kinds(ks, "note")) == 1


def test_history_parenthesis_mid_text_is_not_note():
    t = "LEY 1\n\nArtículo 1\n\n(G.O. 10, 2019, § 1)\n\nTexto del artículo.\n\nArtículo 2\n\nTexto final.\n"
    st, ks = run(t, "gon")
    assert kinds(ks, "note") == []
