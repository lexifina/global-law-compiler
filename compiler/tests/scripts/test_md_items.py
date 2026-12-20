"""Numbered items printed as markdown heading lines ("## 1.", "## 1. Утвердить ...") are items: the
title block ends before the first of them, and a bare "## N." line followed by the body line
"N. ..." with the same number is one item starting at the heading line. Georgian body lines
"თავი I" open a chapter (the article before them ends there). Inputs copy the printed form of held
files (ru-aktyubinsky-selsovet decision/2024/13.md; kg-bishkek 2009-12-02-102.md;
ru-abinsk-district postanovlenie/2016/1039_16.md; ge-adjara law/2018/68.md)."""
from compiler.frontends.scripts import b1

TID, TH = "t:" + "1" * 64, "2" * 64


def build(gid, text, fname=None):
    A = text.encode("utf-8")
    m = b1.read_marks(gid, A, None, fname)
    out = {"tree": []}
    b1.nodes(out, TID, A, TH, m, dict(unit="n:xx", act="A", file=fname or "x.md", gid=gid), "w:a")
    return [(n["kind"], n.get("label_raw"), (n.get("ext") or {}).get("label"),
             A[n["segments"][0][1]:n["segments"][0][2]].decode()) for n in out["node"][1:]]


BARE = ("# РЕШЕНИЕ\n\nО правилах содержания животных\n\nСовет муниципального образования\n\nРЕШИЛ:\n\n\n"
        "## 1.\n\n1. Утвердить Правила содержания животных.\n\n\n"
        "## 2.\n\n2. Решение вступает в силу со дня опубликования.\n\n"
        "Глава сельсовета\n")

INLINE = ("# ПОСТАНОВЛЕНИЕ\n\nО ходе исполнения постановления\n\nгородской кенеш постановляет:\n\n"
          "## 1. Информацию первого вице-мэра принять к сведению.\n\n"
          "## 2. Мэрии города:\n\n2.1. создать комиссию;\n\n2.2. представить отчет.\n\n"
          "## 3. Контроль возложить на комиссию.\n")


def test_bare_md_item_joins_body_item():
    rows = build("ru-Cyrl/1", BARE)
    heads = [r for r in rows if r[0] == "heading"]
    paras = [r for r in rows if r[0] == "paragraph"]
    assert len(heads) == 1 and "## 1." not in heads[0][3] and heads[0][3].endswith("РЕШИЛ:")
    assert [r[2] for r in paras] == ["1", "2"]
    assert paras[0][3].startswith("## 1.\n\n1. Утвердить")
    assert paras[1][3].startswith("## 2.\n\n2. Решение")


def test_inline_md_items_split():
    rows = build("ru-Cyrl/1", INLINE)
    heads = [r for r in rows if r[0] == "heading"]
    paras = [r for r in rows if r[0] == "paragraph"]
    assert "## 1." not in heads[0][3]
    assert [r[2] for r in paras] == ["1", "2", "2.1", "2.2", "3"]
    assert paras[0][3].startswith("## 1. Информацию") and paras[0][1] == "1."
    assert paras[1][3].strip() == "## 2. Мэрии города:"


def test_md_date_is_not_an_item():
    rows = build("ru-Cyrl/1", "# ПОСТАНОВЛЕНИЕ\n\n## 04.01.2024\n\n1. Утвердить.\n\n2. Опубликовать.\n")
    paras = [r for r in rows if r[0] == "paragraph"]
    assert [r[2] for r in paras] == ["1", "2"]


GE = ("აჭარის ავტონომიური რესპუბლიკის კანონი\n\nპრეამბულა ადგენს კონსტიტუციას.\n"
      "## მუხლი 1. სტატუსი\n1. ტექსტი პირველი.\n## მუხლი 2. ტერიტორია\n2. ტექსტი მეორე.\n"
      "თავი II\nუმაღლესი საბჭო\n## მუხლი 3. საბჭო\nტექსტი მესამე.\n")


def test_georgian_body_chapter_closes_article():
    rows = build("ka-Geor/1", GE)
    provs = [r for r in rows if r[0] == "provision"]
    divs = [r for r in rows if r[0] == "heading" and r[2]]
    art2 = [r for r in provs if r[3].startswith("## მუხლი 2")][0]
    assert "თავი II" not in art2[3]
    assert len(divs) == 1 and divs[0][3].startswith("თავი II")


def test_only_heading_lines_still_hold_items():
    rows = build("uk-Cyrl/1", "# Рішення\n\n## 1. Затвердити.\n## 2. Оголосити.\n")
    assert [r[2] for r in rows if r[0] == "paragraph"] == ["1", "2"]


def test_mixed_enactment_and_chapters():
    text = (INLINE + "Председатель\nг. Бишкек\nПриложение\nГлава I\nОбщие положения\n"
            "## Статья 1. Действие\nТекст.\n")
    rows = build("ru-Cyrl/1", text)
    assert rows[0][0] == "heading" and "## 1." not in rows[0][3]
    assert [x[2] for x in rows if x[0] == "paragraph"] == ["1", "2", "2.1", "2.2", "3"]
    assert [x[3] for x in rows if x[0] == "signature"] == ["Председатель\nг. Бишкек"]
    assert rows[-1][0] == "provision"


def test_signers_close_before_approval_or_attachments():
    rows = build("ru-Cyrl/1", BARE + "Утверждена\nпостановлением Совета\nРаздел 1. ПРАВИЛА\n")
    assert [x[3] for x in rows if x[0] == "signature"] == ["Глава сельсовета"]
    assert any(x[0] == "annex" and x[3].startswith("Утверждена") for x in rows)
    rows = build("ru-Cyrl/1", INLINE + "Глава поселка принимает решение.\n")
    assert not any(x[0] == "signature" for x in rows)


def test_armenian_office_and_date():
    for end in ("ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ\nՓՈԽՎԱՐՉԱՊԵՏ\nԵրևան\n02.01.2025",
                "ԵՐԵՎԱՆԻ ՔԱՂԱՔԱՊԵՏ՝\nԵրևան"):
        rows = build("hy-Armn/1", "# ՈՐՈՇՈՒՄ\n1․ Սույն որոշումն\n2․ Սույն որոշումն\n" + end)
        assert rows[-1][0] == "signature" and rows[-1][3] == end
        assert [r[2] for r in rows if r[0] == "paragraph"] == ["1", "2"]


def test_georgian_paragraphs_chair_and_attachment():
    tail = ("## 1. ტექსტი პირველი.\n## 2. ტექსტი მეორე.\n"
            "ქალაქის საკრებულოს თავმჯდომარე\nდანართი №1\nწესები\n")
    rows = build("ka-Geor/1", GE + tail)
    assert [r[0] for r in rows[-4:]] == ["paragraph", "paragraph", "signature", "annex"]
    assert [r[2] for r in rows[-4:-2]] == ["1", "2"]
    assert rows[-1][3].startswith("დანართი №1")


def test_regional_and_deputy_titles():
    text = GE + "აჭარის ავტონომიური რესპუბლიკის\nუმაღლესი საბჭოს თავმჯდომარე\nბათუმი,\n"
    assert build('ka-Geor/1', text)[-1][0] == 'signature'
    text = GE + "საკრებულოს თავმჯდომარის პირველი მოადგილე\n,,დანართი №1\nწესები\n"
    assert [x[0] for x in build('ka-Geor/1', text)[-2:]] == ['signature', 'annex']
    text = "## 1. Որոշումն\nԵՐԵՎԱՆԻ ՔԱՂԱՔԱՊԵՏ՝\nԵրևան\nՀավելված\nԿենտրոն\n"
    assert [x[0] for x in build('hy-Armn/1', text)[-2:]] == ['signature', 'annex']


def test_georgian_regional_title_variations():
    for signer in ("აჭარის ავტონომიური რესპუბლიკის მთავრობის თავმჯდომარე",
                   "აჭარის ავტო\u00adნო\u00adმიური რესპუბლიკის\nმთავრობის თავმჯდომარე"):
        assert build('ka-Geor/1', GE + signer + '\nბათუმი,\n')[-1][0] == 'signature'


MORE = "\n\n## 1. Принять к сведению.\n\n## 2.\n\n2. Опубликовать решение.\n"


def test_items_after_chapter():
    for gid in ("ky-Cyrl/1", "ru-Cyrl/1"):
        rows = build(gid, "# Положение\n\n## Глава I. Общие положения" + MORE)
        assert [(r[0], r[2]) for r in rows[-2:]] == [("paragraph", "1"), ("paragraph", "2")]
        assert not any("## 1." in r[3] for r in rows if r[0] == "heading")


def test_items_in_annex():
    rows = build("ru-Cyrl/1", "# Решение\n\nПриложение № 2\n\nСписок" + MORE)
    assert any(r[0] == "annex" for r in rows)
    assert [r[1] for r in rows if r[0] == "paragraph"] == ["1.", "2."]


def test_items_in_article():
    rows = build("ru-Cyrl/1", "# Закон\n\n## Статья 1. Порядок" + MORE)
    assert any(r[0] == "provision" for r in rows)
    assert [r[1] for r in rows if r[0] == "paragraph"] == ["1.", "2."]
