"""A file whose article headings are "#" lines may print its division headings as plain body lines
("ГЛАВА II" over a title line; Greek "ΚΕΦΑΛΑΙΟ Β’" or "ΚΕΦΑΛΑΙΟ Γ: ..."; Arabic "الفصل الثاني"). Such
a line opens a division, so the article before it does not take in the heading (forms of held files
l:ba-banja-luka, l:gr-local-diavgeia, s:iq-kr, l:bg-ardino). A designation running on into lowercase
text stays body text. Bulgarian "§ N." lines are provisions of the additional and final parts."""
from compiler.frontends.scripts import b1

TID, TH = "t:" + "1" * 64, "2" * 64


def build(gid, text):
    """(kind, label, text) of each node after the root. A division is written as a "heading"
    node; its label here is the first line of its text (the title heading at offset 0 is left out)."""
    A = text.encode("utf-8")
    m = b1.read_marks(gid, A, None, "x.md")
    out = {"tree": []}
    b1.nodes(out, TID, A, TH, m, dict(unit="n:xx", act="A", file="x.md", gid=gid), "w:a")
    rows = []
    for n in out["node"][1:]:
        if not n["segments"]:
            continue
        a, b = n["segments"][0][1], n["segments"][0][2]
        t = A[a:b].decode()
        if n["kind"] == "heading":
            if a == 0:
                continue
            rows.append(("division", t.split("\n")[0].lstrip("# ").strip(), t))
        else:
            rows.append((n["kind"], n.get("label_raw"), t))
    return rows


def kinds(rows):
    return [(k, r) for k, r, _ in rows if k in ("division", "provision", "annex")]


SR = ("ПРАВИЛНИК\n\n## Члан 1.\nОвим правилником уређује се поступак.\n"
      "ГЛАВА II\nУСЛОВИ ЗА РЈЕШАВАЊЕ\n## Члан 2.\nУслови су следећи.\n")
EL = ("ΚΑΝΟΝΙΣΜΟΣ\n\n## Άρθρο 1\nΟ κανονισμός ισχύει για το δήμο.\n\n"
      "ΚΕΦΑΛΑΙΟ Β’\n«ΥΠΟΧΡΕΩΣΕΙΣ»\n## Άρθρο 2\nΟι δημότες οφείλουν.\n\n"
      "ΚΕΦΑΛΑΙΟ Γ: ΥΠΟΧΡΕΩΣΕΙΣ ΔΗΜΟΤΩΝ\n## Άρθρο 3\nΤέλος.\n")
AR = ("قانون\n\n## المادة 1\nيهدف هذا القانون إلى حماية البيئة.\n\n"
      "الفصل الثاني\nالمبادئ العامة\n## المادة 2\nتلتزم الجهات.\n")
RU_REF = ("ПОЛОЖЕНИЕ\n\n## Статья 1.\nНастоящее положение применяется в соответствии с\n"
          "главой 2 настоящего Кодекса.\n## Статья 2.\nТекст.\n")
BG = ("НАРЕДБА\n\n## Чл. 1. Тази наредба урежда реда.\n## Чл. 2. Кметът издава заповед.\n"
      "ГЛАВА IX\nДОПЪЛНИТЕЛНИ РАЗПОРЕДБИ\n§ 1. По смисъла на тази Наредба: текст.\n"
      "§ 2. Наредбата влиза в сила от 01.01.2021 г.\n")


def test_serbian_body_chapter():
    rows = build("sr-Cyrl/1", SR)
    assert kinds(rows) == [("provision", "Члан 1"), ("division", "ГЛАВА II"), ("provision", "Члан 2")]
    assert "ГЛАВА" not in [t for k, r, t in rows if r == "Члан 1"][0]


def test_greek_body_chapters_with_mark_and_colon():
    rows = build("el-Grek/1", EL)
    divs = [r for k, r in kinds(rows) if k == "division"]
    assert len(divs) == 2 and divs[0].startswith("ΚΕΦΑΛΑΙΟ Β") and divs[1].startswith("ΚΕΦΑΛΑΙΟ Γ")
    assert "ΚΕΦΑΛΑΙΟ" not in [t for k, r, t in rows if k == "provision" and r and r.endswith("1")][0]


def test_arabic_body_chapter():
    rows = build("ar-Arab/1", AR)
    assert [k for k, r in kinds(rows)] == ["provision", "division", "provision"]


def test_reference_in_running_text_is_not_a_division():
    rows = build("ru-Cyrl/1", RU_REF)
    assert [k for k, r in kinds(rows)] == ["provision", "provision"]


def test_bulgarian_paragraphs_in_body_division_are_provisions():
    rows = build("bg-Cyrl/1", BG)
    ks = kinds(rows)
    assert ("division", "ГЛАВА IX") in ks
    assert [r for k, r in ks if k == "provision"][-2:] == ["§ 1", "§ 2"]
    rejoined = "".join(t for _, _, t in rows)
    assert "§ 1. По смисъла" in rejoined
