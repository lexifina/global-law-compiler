"""Regression cases from the B1 verdict at 74ca578 (checks .3 nothing lost silently / no text in two nodes,
and .7 spot check), each the shape of a sampled tree that failed, reduced to its lines."""
from _lp_util import build, text, kind


def roles(out, k):
    return [(n.get("ext") or {}).get("role") for n in kind(out, k)]


def test_markdown_schedule_heading_is_its_first_line_only():
    t = "# 2 New Authority is continuation of former Authority\nThe new Authority is a continuation.\n"
    out = build({"sch-003-sec-002.md": t.encode()}, 1, unit="s:au-nsw")
    h = kind(out, "heading", "title")
    assert len(h) == 1 and text(out, h[0]) == "# 2 New Authority is continuation of former Authority"
    assert [text(out, n) for n in kind(out, "note")] == ["The new Authority is a continuation."]


def test_cn_title_continued_after_enumeration_comma_is_two_headings():
    t = ("\n国务院关于推进养老服务体系建设、\n\n加强和改进失能老年人照护工作情况的报告\n\n"
         "———2024年9月10日在第十四届全国人民代表大会常务委员会第十一次会议上\n")
    out = build({"preamble.md": t.encode(), "art-001.md": "第一条 内容。\n".encode()}, 1, unit="s:cn-test")
    assert [text(out, h) for h in kind(out, "heading", "title")] == \
        ["国务院关于推进养老服务体系建设、", "加强和改进失能老年人照护工作情况的报告"]
    assert len(kind(out, "provision")) == 1


def test_cr_leading_dashed_section_heading_is_not_the_article():
    t = "- SECCIÓN SEXTA -\n- ÁMBITO DE COMPETENCIA\nArtículo 34. Sujetos fiscalizados.\nLe corresponde fiscalizar.\n"
    out = build({"articulo-34.md": t.encode()}, 1, unit="s:cr-curridabat")
    h = kind(out, "heading", "structural_heading")
    assert len(h) == 1 and text(out, h[0]).startswith("- SECCIÓN SEXTA -")
    p = kind(out, "provision")
    assert len(p) == 1 and text(out, p[0]).startswith("Artículo 34.")


def test_es_closing_formula_is_a_signature():
    t = "Artículo 1. Texto del artículo.\nPublíquese.\nComuníquese.\n"
    out = build({"articulo-1.md": t.encode()}, 1, unit="s:cr-gaceta")
    p = kind(out, "provision")
    assert len(p) == 1 and text(out, p[0]) == "Artículo 1. Texto del artículo."
    s = kind(out, "signature", "closing_formula")
    assert len(s) == 1 and text(out, s[0]) == "Publíquese.\nComuníquese."


def test_br_final_articles_after_amended_article():
    t = ("Artigo 133 - O artigo passa a ter a seguinte redação.\nParágrafo único - Texto.\n"
         "Artigo 4.º - Esta lei entra em vigor.\nArtigo 5.º - Vetado.\n"
         "Palácio do Govêrno do Estado de São Paulo, aos 13 de agosto de 1964.\nADHEMAR DE BARROS\n")
    out = build({"art-0001.md": "Artigo 1.º - Texto.\n".encode(), "art-0133.md": t.encode()}, 2, unit="s:br-sp")
    p = [text(out, n) for n in kind(out, "provision")]
    assert [x.split(" -")[0] for x in p] == ["Artigo 1.º", "Artigo 133", "Artigo 4.º", "Artigo 5.º"]
    assert "Parágrafo único - Texto." in p[1]
    s = kind(out, "signature", "closing_formula")
    assert len(s) == 1 and text(out, s[0]).endswith("ADHEMAR DE BARROS")


def test_br_enacting_tail_then_final_articles():
    t = ("Artigo 26 da Constituição do Estado, promulgo a seguinte lei:\nArtigo 1.º - Fica criado o órgão.\n"
         "Artigo 2.° - Esta lei entra em vigor.\nAssembléia Legislativa do Estado de São Paulo, aos 10 de abril de 1986.\nNOME\n")
    out = build({"art-0026.md": t.encode()}, 2, unit="s:br-sp")
    e = kind(out, "enacting_words", "enacting_formula_tail")
    assert len(e) == 1 and text(out, e[0]).endswith("a seguinte lei:")
    assert [text(out, n).split(" -")[0] for n in kind(out, "provision")] == ["Artigo 1.º", "Artigo 2.°"]
    assert len(kind(out, "signature", "closing_formula")) == 1
    assert out["index_act"][0]["provisions"] == 2


def test_cn_gazette_following_instrument_and_issue_tail():
    t = ("第四条 本规定自发布之日起施行。\n\n国务院关于某事项的通知\n\n一九八五年三月一日\n\n"
         "第一条 为了加强管理，制定本规定。\n\n第二条 本规定由海关负责解释。\n\n补正\n本刊第七号第三页有误。\n")
    out = build({"art-001.md": "第一条 内容。\n".encode(), "art-004.md": t.encode()}, 4, unit="s:cn-gongbao-split")
    own = [n for n in kind(out, "provision") if text(out, n).startswith("第四条")]
    assert len(own) == 1 and text(out, own[0]) == "第四条 本规定自发布之日起施行。"
    car = kind(out, "carried", "following_instrument")
    assert len(car) == 1
    inner = [n for n in out["node"] if n["parent_key"] == car[0]["node_key"] and n["kind"] == "provision"]
    assert [text(out, n)[:3] for n in inner if text(out, n).startswith("第")] == ["第一条", "第二条"]
    tail = kind(out, "note", "issue_tail")
    assert len(tail) == 1 and text(out, tail[0]).startswith("补正")
    # no byte of the file in two leaf nodes
    segs = sorted((s[0], s[1], s[2]) for n in out["node"] if n["kind"] in ("provision", "note", "heading", "signature")
                  for s in n["segments"] if s[3] is None)
    assert all(a[0] != b[0] or a[2] <= b[1] for a, b in zip(segs, segs[1:]))
