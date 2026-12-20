"""Fixes from verify5 at 6aa3512: Chinese article marks "第N条" in a text the splitter left whole
(regulation with chapters, a treaty with bare mark lines, a convention with Arabic numerals and
run-on text), and a whole gazette issue held as one page reading."""
from compiler.frontends.repoact import passes
from compiler.tests.repoact.test_verify3_fixes import nodes, kind

FM = "---\ntitle: \"示例\"\n---\n\n"


def _reg(n=6):
    t = FM + "# 示例暂行办法\n\n示例总署令\n\n第\u300081\u3000号\n\n现予发布，自发布之日起施行。\n\n"
    for i in range(1, n + 1):
        if i in (1, 4):
            t += "第%s章\u3000总\u3000\u3000则\n\n" % ("一" if i == 1 else "二")
        t += "第%s条\u3000为加强与完善管理，规范监管，促进区内的健康发展，制定本办法。本办法适用于区内的货物和运输工具。\n\n" % "一二三四五六七八九十"[i - 1]
    return t


def test_cn_regulation_articles_and_chapters():
    out, st = nodes(_reg())
    p = kind(out, "provision")
    assert st["provisions"] == 6, st
    assert p[0].startswith("第一条") and p[3].startswith("第四条") and "第二章" not in p[2]
    ctx = [n["path"] if "path" in n else None for k, _, n in out if k == "provision"]
    assert len(ctx) == 6


def test_cn_regulation_context():
    lines = _reg().split("\n")
    ch = passes.cjk_articles(lines, [dict(path=["text"], label_raw=None, context=[], a=6, b=len(lines))], 6)
    arts = [c for c in ch if c["path"][0].startswith("art:")]
    assert [c["context"] for c in arts] == [["chap:1"]] * 3 + [["chap:2"]] * 3
    assert arts[0]["label_raw"] == "第一条" and arts[-1]["path"] == ["art:六"]


def test_cn_pass_off_leaves_whole():
    lines = _reg().split("\n")
    one = [dict(path=["text"], label_raw=None, context=[], a=6, b=len(lines))]
    keep = passes.PASSES
    try:
        passes.PASSES = tuple(f for f in keep if f is not passes.cjk_articles)
        assert len(passes.run(lines, one, 6)) == 1
    finally:
        passes.PASSES = keep


TREATY = (FM + "# 中华人民共和国政府和某国政府文化合作协定\n\n中华人民共和国政府和某国政府为发展两国的文化关系和文化事业上的合作，"
          "从而促进两国人民的相互了解和友好，特签订本协定。\n"
          + "".join("第%s条\n缔约双方互派文化代表团、艺术代表团和教育工作者代表团至对方国家访问或演出，并相互举办展览。\n" % c
                    for c in "一二三四")
          + "本协定第一条所述代表团的费用由派遣一方负担，双方另有协议的除外。\n")


def test_cn_treaty_bare_marks():
    out, st = nodes(TREATY)
    p = kind(out, "provision")
    assert st["provisions"] == 4, st
    assert p[0].startswith("第一条") and p[-1].startswith("第四条")


def test_cn_reference_lines_negative():
    # adjacent negative: lines opening with a reference to an article are never marks
    lines = ["序言" * 120, "第一条\u3000本法的目的。", "第二条\u3000适用范围。", "第三条所述人员依照规定办理。",
             "第三条和第四条的规定同样适用。", "第三条\u3000其他事项。"]
    ch = passes.cjk_articles(lines, [dict(path=["text"], label_raw=None, context=[], a=0, b=6)], 0)
    assert [c["a"] for c in ch if c["path"][0] not in ("pre", "text")] == [1, 2, 5]


def test_cn_quoted_amendment_negative():
    # adjacent negative: a quoted article inside an amending text is not a mark of the outer text
    lines = ["修改决定" * 60, "第一条\u3000将第五条修改为：", "“第五条\u3000国家保护专利权。”",
             "第二条\u3000增加一条，作为第六条：“", "第六条\u3000申请人应当提交请求书。", "”", "第三条\u3000本决定自公布之日起施行。"]
    ch = passes.cjk_articles(lines, [dict(path=["text"], label_raw=None, context=[], a=0, b=7)], 0)
    assert [c["path"] for c in ch if c["path"][0] not in ("pre", "text")] == [["art:一"], ["art:二"], ["art:三"]]


def test_cn_arabic_runon_and_misread_number():
    body = "".join("第%d条%s本公约缔约国均承认保证第1条和第2条中提及的遗产的确定和保护是本国的责任。\n" % (n, "1." if n == 3 else "")
                   for n in (1, 2, 3))
    lines = (["本公约" * 80] + body.rstrip("\n").split("\n") + ["第153条1.委员会应接收并研究清单。", "第4条本公约生效。"])
    ch = passes.cjk_articles(lines, [dict(path=["text"], label_raw=None, context=[], a=0, b=len(lines))], 0)
    assert [c["path"][0] for c in ch] == ["text", "art:1", "art:2", "art:3", "art:4"]
    assert ch[3]["b"] == 5                        # the misread 第153条 line stays inside article 3


def test_cn_one_mark_or_not_chinese_unchanged():
    one = [dict(path=["text"], label_raw=None, context=[], a=0, b=3)]
    assert passes.cjk_articles(["前言" * 150, "第一条\u3000内容。", "其他内容。"], one, 0) == one
    assert passes.cjk_articles(["Article text " * 30, "第一条 a", "第二条 b"], one, 0) == one


ISSUE = ("---\ntitle: \"国务院公报1983年第24号全文（OCR）\"\nocr: \"page reading\"\n---\n\n# 国务院公报1983年第24号全文（OCR）\n\n"
         "目录\n国务院关于某事项的通知(1090)\n" + "第一条\u3000%s\n第二条\u3000%s\n" % ("国务院决定发布本通知各地区各部门遵照执行" * 6, "国务院决定发布本通知各地区各部门遵照执行" * 6) + "国务院关于另一事项的通知\n" * 3)


def test_ocr_issue_is_one_unparsed_span():
    out, st = nodes(ISSUE)
    assert kind(out, "provision") == []
    u = [n for k, _, n in out if k == "unparsed"]
    assert len(u) == 1


def test_ocr_issue_needs_ocr_front_matter_negative():
    out, st = nodes(ISSUE.replace("ocr: \"page reading\"\n", ""))
    assert kind(out, "unparsed") == [] and st["provisions"] == 2


def test_cn_arabic_mark_glued_to_paragraph_number():
    # convention article printed as "第29条1本公约..." (paragraph 1 run on, no stop after it)
    body = ["第%d条%s本公约缔约国均承认保证遗产的确定和保护是本国的责任。" % (n, "1" if n == 2 else "") for n in (1, 2, 3)]
    lines = ["本公约" * 80] + body
    ch = passes.cjk_articles(lines, [dict(path=["text"], label_raw=None, context=[], a=0, b=len(lines))], 0)
    assert [c["path"][0] for c in ch] == ["text", "art:1", "art:2", "art:3"]


def test_cn_digit_then_kuan_reference_negative():
    # "第2条1款..." / "第2条3项..." are references to a paragraph or item, not a mark
    for tail in ("1款规定的义务适用于本条。", "3项所列情形除外。", "2段所述的遗产。"):
        lines = ["本公约" * 80, "第1条本公约缔约国均承认保证遗产的确定和保护是本国的责任。",
                 "第2条" + tail, "第2条本公约缔约国应采取措施。"]
        ch = passes.cjk_articles(lines, [dict(path=["text"], label_raw=None, context=[], a=0, b=len(lines))], 0)
        assert [c["path"][0] for c in ch] == ["text", "art:1", "art:2"], tail
        assert ch[2]["a"] == 3, tail
