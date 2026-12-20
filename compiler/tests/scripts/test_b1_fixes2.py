"""Recall tests for the verifier cases on 4a07e79 (B1.3, B1.4, B1.7), one per script handled. Each
input copies the printed form of a held sample file (rank in the 4a07e79 sample in brackets)."""
from compiler.frontends.scripts import b1, hook

TID, TH = "t:" + "1" * 64, "2" * 64


def build(gid, text, fname=None):
    A = text.encode("utf-8")
    m = b1.read_marks(gid, A, None, fname)
    out = {"tree": []}
    st = b1.nodes(out, TID, A, TH, m, dict(unit="n:xx", act="A", file=fname or "x.md", gid=gid), "w:a")
    rows = [(n["kind"], (n.get("ext") or {}).get("label"), A[n["segments"][0][1]:n["segments"][0][2]].decode())
            for n in out["node"][1:]]
    return m, st, rows


def owner(rows, words):
    return {k for k, _, t in rows if words in t}


def test_ja_dated_suppl_full_width_space():  # [934]
    d = hook.designation(b1.JA, "# 附\u3000則\u3000（令和二年一二月二五日条例第一二七号）")
    assert d is not None and d.step == "suppl" and d.label == "r2-127"


def test_sr_latin_clan():  # [1277]
    d = hook.designation("sr-Cyrl/1", "# \u010clan 77")
    assert d is not None and d.kind == "provision" and d.step == "art" and d.label == "77"


def test_ar_latin_art():  # [289]
    m, st, rows = build("ar-Arab/1", "# Arr\u00eat\u00e9\n\n## Art. 1\n\nTexte un.\n\n## Art. 2\n\nTexte deux.\n")
    assert st["provisions"] == 2 and [l for k, l, _ in rows if k == "provision"] == ["1", "2"]


def test_zh_hant_portuguese_artigo_and_quoted_insert():  # [1378]
    t = ("# Lei\n\n## CAP\u00cdTULO I\n\n## Artigo 1.\u00ba\n\nTexto.\n\n## Artigo 2.\u00ba\n\n"
         "O artigo 7.\u00ba passa a ter a seguinte reda\u00e7\u00e3o:\n\n## \u00abArtigo 7.\u00ba\n\nTexto.\n\n"
         "## Artigo 8.\u00ba\n\nTexto inserido.\u00bb\n\n## Artigo 3.\u00ba\n\nFim.\n")
    m, st, rows = build("zh-Hant/1", t)
    assert [l for k, l, _ in rows if k == "provision"] == ["1", "2", "3"]
    assert "Texto inserido" in [x for k, l, x in rows if l == "2"][0]
    assert any(k == "heading" and l == "i" for k, l, _ in rows)


def test_fa_sole_article_only():  # [685]
    t = ("# \u0642\u0627\u0646\u0648\u0646 \u0627\u0635\u0644\u0627\u062d \u0645\u0627\u062f\u0647 43\n\n"
         "\u0645\u0627\u062f\u0647 \u0648\u0627\u062d\u062f\u0647 - \u0645\u062a\u0646\n\n"
         "\u0645\u0627\u062f\u0647 43 - \u0645\u062a\u0646 \u062c\u062f\u06cc\u062f\n")
    m = b1.read_marks(b1.FA, t.encode())
    assert len(m) == 1 and m[0][2].label == "1"


def test_ja_toc_and_plain_division():  # [256]
    t = ("# \u8c4a\u5ca1\u5e02\u6761\u4f8b\n\n\u76ee\u6b21\n\u7b2c1\u7ae0\u3000\u7dcf\u5247\n"
         "\u7b2c2\u7ae0\u3000\u96d1\u5247\n\u9644\u5247\n\n\u7b2c1\u7ae0\u3000\u7dcf\u5247\n\n"
         "## \u7b2c1\u6761\u3000\u76ee\u7684\u3002\n\n\u7b2c2\u7ae0\u3000\u96d1\u5247\n\n"
         "## \u7b2c2\u6761\u3000\u59d4\u4efb\u3002\n")
    A = t.encode()
    m = b1.read_marks(b1.JA, A)
    divs = [A[a:b].decode() for a, b, l in m if l.kind == "division"]
    assert divs == ["\u7b2c1\u7ae0\u3000\u7dcf\u5247", "\u7b2c2\u7ae0\u3000\u96d1\u5247"]
    assert sum(l.kind == "provision" for _, _, l in m) == 2


def test_cyrillic_caption_starts_article():  # [1434]
    m, st, rows = build("sr-Cyrl/1", "\u0417\u0430\u043a\u043e\u043d\n\n\u0421\u0435\u043a\u0442\u043e\u0440 "
                        "\u043c\u043b\u0435\u043a\u0430\n\u0427\u043b\u0430\u043d 27.\n\u0422\u0435\u043a\u0441\u0442.\n"
                        "\u0421\u0435\u043a\u0442\u043e\u0440 \u043c\u0435\u0441\u0430\n\u0427\u043b\u0430\u043d 28.\n\u0422.\n")
    provs = [x for k, _, x in rows if k == "provision"]
    assert provs[0].startswith("\u0421\u0435\u043a\u0442\u043e\u0440 \u043c\u043b\u0435\u043a\u0430")
    assert provs[1].startswith("\u0421\u0435\u043a\u0442\u043e\u0440 \u043c\u0435\u0441\u0430")


def test_cyrillic_amending_reference_is_not_an_article():  # [1204]
    m, st, rows = build("sr-Cyrl/1", "Odluka\n\u010clan 2\n\u010clan 13 mijenja se i glasi:\nTekst.\n\u010clan 3\nKraj.\n")
    assert [l for k, l, _ in rows if k == "provision"] == ["2", "3"]


def test_per_article_file_keeps_its_article():  # [1532]
    t = ("\u0421\u0442\u0430\u0442\u044c\u044f 22. \u041f\u0440\u0430\u0432\u0430\n1) \u043f\u043e "
         "\u0441\u0442\u0430\u0442\u044c\u0435 5;\n\u0421\u0442\u0430\u0442\u044c\u044f 5. \u0442\u0435\u043a\u0441\u0442\n")
    m, st, rows = build("ru-Cyrl/1", t, "act/x/art-022.md")
    assert st["provisions"] == 1
    assert [k for k, _, _ in rows] == ["provision", "paragraph"]


def test_per_article_without_its_number_is_unchanged():
    t = "\u0421\u0442\u0430\u0442\u044c\u044f 1. \u0410\n\u0421\u0442\u0430\u0442\u044c\u044f 2. \u0411\n"
    m, st, rows = build("ru-Cyrl/1", t, "act/x/art-009.md")
    assert st["provisions"] == 2


def test_numbered_items_without_designations():  # [1539]
    t = "\u0411\u043e \u049b\u0430\u0440\u043e\u0440\u0438\n\u041d\u043e\u043c\n1. \u042f\u043a.\n2. \u0414\u0443.\n10.\u0414\u0430\u04b3.\n"
    m, st, rows = build("tg-Cyrl/1", t)
    assert st["provisions"] == 0 and "whole_file" not in str(rows)
    assert [k for k, _, _ in rows] == ["heading", "paragraph", "paragraph", "paragraph"]
    assert rows[3][2].startswith("10.")


def test_title_only_file_is_a_heading():  # [RU 536-zs]
    m, st, rows = build("ru-Cyrl/1", "# \u0417\u0430\u043a\u043e\u043d \u043e\u0442 1 \u044f\u043d\u0432\u0430\u0440\u044f\n")
    assert st["provisions"] == 0 and [k for k, _, _ in rows] == ["heading"]


def test_ja_suppl_body_is_paragraphs():  # [201]
    t = ("## \u7b2c1\u6761\u3000\u76ee\u7684\n\n\u9644\u5247(\u4ee4\u548c4\u5e742\u670822\u65e5\u898f\u5247\u7b2c3\u53f7)\n"
         "(\u65bd\u884c\u671f\u65e5)\n1\u3000\u3053\u306e\u898f\u5247\u306f\u3001\u65bd\u884c\u3059\u308b\u3002\n"
         "(\u7d4c\u904e\u63aa\u7f6e)\n2\u3000\u7d4c\u904e\u3002\n")
    m, st, rows = build(b1.JA, t)
    h = [x for k, l, x in rows if k == "heading"]
    assert h == ["\u9644\u5247(\u4ee4\u548c4\u5e742\u670822\u65e5\u898f\u5247\u7b2c3\u53f7)"]
    paras = [x for k, _, x in rows if k == "paragraph"]
    assert len(paras) == 2 and paras[0].startswith("(\u65bd\u884c\u671f\u65e5)") and paras[1].startswith("(\u7d4c\u904e")


def test_ja_suppl_body_unnumbered_is_one_paragraph():  # glc-tloga test_supp_body_a
    for cap, pre in [("\u9644\u5247", ""), ("\u9644\u5247", "\u7b2c\u4e00\u6761 ")]:
        s = "\u3053\u306e\u6761\u4f8b\u306f\u3001\u516c\u5e03\u306e\u65e5\u304b\u3089\u65bd\u884c\u3059\u308b\u3002"
        m, st, rows = build(b1.JA, cap + "\n" + pre + s)
        assert "heading" not in owner(rows, s) and owner(rows, s) & {"provision", "paragraph"}
