"""Verifier findings on pin 1211bea (B1 FAIL, 16 Dec): one positive and one negative control per
finding, plus the Turkish range-citation cases (FLAG-10253)."""
import pytest

from compiler.frontends.repoact import adapter
from compiler.tests.repoact.test_passes import texts
from compiler.tests.repoact.test_repoact import rec, bundle, all_pass

CZ = ("OBEC X\n\nObecně závazná vyhláška obce X č. 2/2019\n\nZastupitelstvo obce se usneslo:\n\n"
      ": čil. 1 Úvodní ustanovení\n\nObec zavádí místní poplatek ze psů.\n\n"
      "či. 2 Poplatník Poplatek platí držitel psa.\n\n"
      "čl. 3 Ohlašovací povinnost Poplatník je povinen ohlásit vznik povinnosti, jak stanoví čl. 3 odst. 2.\n\n"
      "čl. 6 Osvobození\n\nOd poplatku je osvobozen držitel psa nevidomý.\n\n"
      "p či. 8 Účinnost\n\nTato vyhláška nabývá účinnosti dnem 1. 1. 2020.\n\n"
      "..............................................\n\nJan Novák starosta\n")


def provs(text, name="t"):
    """Like test_passes.provs, but also collects note and preamble nodes."""
    data = text.encode("utf-8")
    b, [(tid, st)] = bundle([(rec(name), data)])
    all_pass(b)
    A = adapter.as_text(data)
    out = []
    for n in b.rows("node"):
        if n["kind"] in ("provision", "furniture", "note", "preamble"):
            s0, e0 = n["segments"][0][1], n["segments"][0][2]
            out.append((n["kind"], A[s0:e0].decode("utf-8")))
    return out, st


def test_cz_ocr_article_marks_split_a_whole_text():
    out, st = provs(CZ, "cz")
    p = texts(out)
    assert st["provisions"] == 5
    assert p[0].startswith(": čil. 1 Úvodní") and p[2].startswith("čl. 3 Ohlašovací")
    assert p[-1].startswith("p či. 8") and p[-1].endswith("2020.")
    assert any(t.startswith("....") and "starosta" in t for t in texts(out, "furniture"))


def test_cz_reference_lines_do_not_split():
    t = ("Obec X\n\nčl. 3 odst. 2 se použije.\n\nčl. 4 odst. 1 platí.\n\n"
         "Text čl. 5 Přechodné ustanovení uprostřed.\n\nčl. 6 odst. 1 také.\n")
    out, st = provs(t, "czn")
    assert st["provisions"] == 1


CHI = ("SECTION 1. The Commissioner is authorized to grant the permit.\n\n"
       "SECTION 2. This ordinance shall take effect upon its passage.\n\n"
       "CHICAGO, JANUARY 18, 2023\n\nTo the President and Members of the City Council:\n\n"
       "Your Committee recommends passage.\n\nRespectfully submitted.\n\nJ. DOE, Chairman\n")


def test_committee_report_after_last_section_is_a_note():
    out, st = provs(CHI, "chi")
    p = texts(out)
    assert st["provisions"] == 2 and p[1].endswith("upon its passage.")
    assert any(t.startswith("CHICAGO, JANUARY 18, 2023") and "Chairman" in t for t in texts(out, "note"))


def test_date_line_without_address_stays_in_section():
    t = CHI.replace("To the President and Members of the City Council:", "The permit is valid.")
    out, st = provs(t, "chin")
    assert st["provisions"] == 2 and "Chairman" in texts(out)[1] and not texts(out, "note")


CA = ("The board may require, and establish the amount of, a bond.\n\n"
      "Source: Added by Stats. 2002, Ch. 844, Sec. 1. Effective January 1, 2003.\n")


def test_closing_source_line_is_a_note_and_head_stays_provision():
    out, st = provs(CA, "ca")
    assert st["provisions"] == 1 and texts(out)[0].endswith("a bond.")
    assert texts(out, "note") == ["Source: Added by Stats. 2002, Ch. 844, Sec. 1. Effective January 1, 2003."]
    assert not [k for k, _ in out if k == "preamble"]


def test_source_line_mid_body_stays():
    t = CA.replace("\n\nSource:", "\n\nSource: Added by the board.\n\nThe bond is kept.\n\nSource:")
    t = t.replace("Source: Added by the board.", "Source: Added by the board to its rules")
    out, st = provs(t + "\nThe bond is returned at the end.\n", "can")
    assert st["provisions"] == 1 and not texts(out, "note")


P36 = ("SECTION I - GENERAL\n\nThe applicant shall state its name.\n\n"
       "SECTION II -- DISCLOSURE\n\nThe applicant shall disclose owners.\n\nPage 2 of 13\n\n"
       "and all their interests.\n\nSECTION III - RELATIONSHIPS\n\nThe applicant shall list relations.\n")


def test_page_line_inside_section_is_furniture():
    out, st = provs(P36, "p36")
    assert "Page 2 of 13" in texts(out, "furniture")
    assert not any("Page 2 of 13" in t for t in texts(out))
    assert not any(t == "and all their interests." for t in texts(out))   # not a provision of its own
    assert st["provisions"] == 3
    b, _ = bundle([(rec("p36s"), P36.encode("utf-8"))])
    A = adapter.as_text(P36.encode("utf-8"))
    two = [n for n in b.rows("node") if n["kind"] == "provision" and len(n["segments"]) == 2]
    assert len(two) == 1
    assert A[two[0]["segments"][1][1]:two[0]["segments"][1][2]].decode() == "and all their interests."


def test_page_words_in_text_stay():
    out, st = provs(P36.replace("Page 2 of 13", "See Page 2 of 13 of the form."), "p36n")
    assert not any("Page 2" in t for t in texts(out, "furniture"))


def ko(text, name):
    data = text.encode("utf-8")
    b, [(tid, st)] = bundle([(rec(name, line_reading="ko"), data)])
    all_pass(b)
    A = adapter.as_text(data)
    divs = [n for n in b.rows("node") if n["kind"] == "division"]
    return st, divs, None, b


KR = ("## 제1조(목적)\n\n제1조(목적) 이 조례는 체육 진흥을 목적으로 한다.\n\n"
      "## 제2조(정의)\n\n제2조(정의) 이 조례에서 사용하는 용어는 다음과 같다.\n\n"
      "## 부 칙\n\n부 칙\n\n## 제1조(시행일)\n\n제1조(시행일) 이 조례는 공포한 날부터 시행한다.\n\n"
      "## 부 칙 (행정기구 설치 조례) <개정 2018ㆍ12ㆍ27>\n\n부 칙 (행정기구 설치 조례)\n\n"
      "## 제1조(시행일)\n\n제1조(시행일) 이 조례는 2019년 1월 1일부터 시행한다.\n")


def test_ko_addenda_headings_open_divisions():
    st, divs, heads, b = ko(KR, "kr")
    assert st["provisions"] == 4 and st["divisions"] == 2
    assert [d["ext"]["step"] for d in divs] == ["add:1", "add:2"]


def test_ko_addenda_word_mid_sentence_does_not_cut():
    st, divs, heads, b = ko(KR.replace("## 부 칙\n\n부 칙\n\n", "").replace(
        "## 부 칙 (행정기구 설치 조례) <개정 2018ㆍ12ㆍ27>\n\n부 칙 (행정기구 설치 조례)\n\n", "이 조례 부칙 참조.\n\n"), "krn")
    assert st["divisions"] == 0


GR = ("ΝΟΜΟΣ ΥΠ’ ΑΡΙΘΜ. 1\n\nΠΙΝΑΚΑΣ ΠΕΡΙΕΧΟΜΕΝΩΝ\n\nΜΕΡΟΣ Α’: ΓΕΝΙΚΑ\n\nΚΕΦΑΛΑΙΟ Α’: ΣΚΟΠΟΣ\n\n"
      "Άρθρο 1 Σκοπός\n\nΚΕΦΑΛΑΙΟ Β’: ΟΡΙΣΜΟΙ\n\nΆρθρο 2 Ορισμοί\n\nΜΕΡΟΣ Β’: ΤΕΛΙΚΕΣ\n\nΆρθρο 3 Έναρξη ισχύος\n\n"
      "ΜΕΡΟΣ Α’\n\nΓΕΝΙΚΑ\n\nΚΕΦΑΛΑΙΟ Α’\n\nΣΚΟΠΟΣ\n\nΆρθρο 1\n\nΣκοπός\n\nΣκοπός του νόμου είναι η ρύθμιση.\n\n"
      "ΚΕΦΑΛΑΙΟ Β’\n\nΟΡΙΣΜΟΙ\n\nΆρθρο 2\n\nΟρισμοί\n\nΓια τον νόμο ισχύουν οι ορισμοί, όπως στο ΚΕΦΑΛΑΙΟ Β του νόμου.\n\n"
      "ΜΕΡΟΣ Β’\n\nΤΕΛΙΚΕΣ\n\nΆρθρο 3\n\nΈναρξη ισχύος\n\nΗ ισχύς αρχίζει από τη δημοσίευση.\n")


def _gr(text, name):
    data = text.encode("utf-8")
    b, [(tid, st)] = bundle([(rec(name), data)])
    all_pass(b)
    return st, [n["ext"]["step"] for n in b.rows("node") if n["kind"] == "division"]


def test_gr_body_divisions_after_contents():
    st, steps = _gr(GR, "gr")
    assert st["provisions"] == 3
    assert steps == ["part:1", "chap:1", "chap:2", "part:2"]


def test_gr_division_word_mid_line_does_not_cut():
    st, steps = _gr(GR.replace("ΜΕΡΟΣ Α’\n\nΓΕΝΙΚΑ\n\nΚΕΦΑΛΑΙΟ Α’\n\nΣΚΟΠΟΣ\n\n", "").replace(
        "ΚΕΦΑΛΑΙΟ Β’\n\nΟΡΙΣΜΟΙ\n\n", "").replace("ΜΕΡΟΣ Β’\n\nΤΕΛΙΚΕΣ\n\n", ""), "grn")
    assert st["provisions"] == 3 and steps == []


FI = ("326/1987 Päätös\n\n### 1 §\n\nTätä päätöstä sovelletaan vankeinhoitoon.\n\n### 2 §\n\n"
      "Tämä päätös tulee voimaan 1 päivänä huhtikuuta 1987.\n\nHelsingissä 17 päivänä maaliskuuta 1987\n\n"
      "Oikeusministeri Matti Meikäläinen\n")


def test_fi_place_date_line_ends_last_section():
    out, st = provs(FI, "fi")
    assert st["provisions"] == 2 and texts(out)[1].endswith("huhtikuuta 1987.")
    assert any(t.startswith("Helsingissä 17") and "Oikeusministeri" in t for t in texts(out, "furniture"))


def test_fi_place_word_mid_sentence_stays():
    out, st = provs(FI.replace("Helsingissä 17 päivänä maaliskuuta 1987", "Päätös annettiin Helsingissä 17 päivänä."), "fin")
    assert "Oikeusministeri" in texts(out)[1]


def tr_paths(mark):
    act = "gazette/2003/04/08/example/text"
    r = rec("x", unit="n:tr", act=act, path=act + ".txt", work="w:n:tr/" + act)
    doc = "Merkez Yönetmeliği\nMadde 1 – Bu Yönetmeliğin\n%s uygulanır.\nMadde 2 – Son.\n" % mark
    out = {}
    adapter.emit(out, r, doc.encode(), __import__("glcv").keys, "test")
    return ["/".join(n["ext"]["path"]) for n in out["node"] if n["kind"] == "provision"]


@pytest.mark.parametrize("gap", [" ", "\n"])
@pytest.mark.parametrize("tail", ["uyarınca", "UYARINCA", "MADDELERİ"])
def test_tr_range_citation_is_not_a_mark(gap, tail):
    assert tr_paths("MADDE%s4-6 %s" % (gap, tail)) == ["art:1", "art:2"]


def test_tr_numeric_body_after_madde_still_a_mark():
    assert tr_paths("MADDE 4 – 6 ay sonra") == ["art:1", "art:4", "art:2"]
