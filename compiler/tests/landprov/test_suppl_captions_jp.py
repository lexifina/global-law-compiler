"""Japanese reiki layouts from B1 (verify4, b533fe4): parallel supplementary provisions printed
"附 則(昭和31年教委規則第7号)抄" each open their own carried container (rank 719, Fukui); an article caption
wholly in brackets, with nested brackets and separated from its article by blank Markdown lines, belongs to
that article and not to the one before (rank 1637, Osaka); an amendment note in brackets is never a caption."""
import pytest
from compiler.frontends.landprov import adapter

UNIT = {"unit": "l:test-jp", "part": "l", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
ROW = {"act_id": "acts", "corpus_path": "acts", "title": "t", "official_url": None, "stated": 2, "stated_pre": 0}


@pytest.mark.parametrize("line", ["附 則(昭和31年教委規則第7号)抄", "附則(平成3年規則第2号)抄", "附則(平成3年規則第2号)　抄",
                                  "付　則（昭和40年規則第1号）抄", "附　則", "附則(令和2年規則第5号)"])
def test_suppl_yes(line):
    assert adapter.SUPPL.match(line), line


@pytest.mark.parametrize("line", ["附則第2項の規定にかかわらず", "附則別表", "附則(昭和31年)の規定抄録による"])
def test_suppl_no(line):
    assert not adapter.SUPPL.match(line), line


@pytest.mark.parametrize("line", ["(目的)", "（趣旨）", "(指定自立訓練(機能訓練)を行う場合の従業者の配置の基準)",
                                  "(南伊勢町税条例等の一部を改正する条例の一部改正)", "(教育・保育給付認定の申請等)"])
def test_caption_yes(line):
    assert adapter.is_caption(line), line


@pytest.mark.parametrize("line", ["(一部改正〔平成12年教委規則17号〕)", "(平19規則78・平22規則16・一部改正)",
                                  "(令4訓令3・一部改正)", "(全部改正〔昭和44年人委規則13号〕、一部改正〔昭和60年人委規則16号〕)",
                                  "(目的)(趣旨)", "(目的", "第1条(目的)"])
def test_caption_no(line):
    assert not adapter.is_caption(line), line


def _provs(data):
    out = adapter.build_act(UNIT, ROW, {"a.md": data})
    A = data.decode()
    return out, [n for n in out["node"] if n["kind"] == "provision"]


def _text(data, n):
    return data[n["segments"][0][1]:n["segments"][0][2]].decode()


def test_caption_across_blank_lines_and_nested_brackets():
    F = ("(趣旨)\n\n## 第九条\n\n市長は、定める。\n\n(重度障害者等包括支援計画)\n\n## 第十条\n\n責任者は、交付しなければならない。\n\n"
         "(指定自立訓練(機能訓練)を行う場合の従業者の配置の基準)\n\n## 第十一条\n\n条例に定める。\n").encode()
    out, ps = _provs(F)
    t = {(p.get("label_raw") or ""): _text(F, p) for p in ps}
    k10 = next(k for k in t if "十条" in k)
    k11 = next(k for k in t if "十一条" in k)
    assert t[k10].startswith("(重度障害者等包括支援計画)"), t[k10]
    assert "指定自立訓練" not in t[k10]
    assert t[k11].startswith("(指定自立訓練(機能訓練)"), t[k11]
    k9 = next(k for k in t if "九条" in k)
    assert "重度障害者" not in t[k9]


def test_amendment_note_stays_with_article_before():
    F = ("第1条　この規則は、定める。\n(平19規則78・一部改正)\n第2条　市長は、定める。\n").encode()
    out, ps = _provs(F)
    t = [_text(F, p) for p in ps if p.get("label_raw")]
    assert "一部改正" in t[0] and not t[1].startswith("(平19"), t


def test_parallel_carried_suppl_with_sho():
    F = ("---\ntitle: 規則\n---\n第1条　この規則は、定める。\n第2条　市長は、定める。\n(一部改正〔平成12年教委規則17号〕)\n附 則\n"
         "この規則は、公布の日から施行する。\n(一部改正〔平成12年教委規則17号〕)\n附 則(昭和31年教委規則第7号)抄\n"
         "1 この規則は、公布の日から施行する。\n附 則(昭和35年教委規則第2号)抄\n1 この規則は、施行する。\n"
         "附 則(昭和36年教委規則第3号)\nこの規則は、施行する。\n").encode()
    out, ps = _provs(F)
    car = [n for n in out["node"] if n["kind"] == "carried"]
    div = [n for n in out["node"] if n["kind"] == "division"]
    assert len(car) == 3 and len(div) == 1, (len(car), len(div))
    assert out["_stats"]["supplementary"] == 4
    d = div[0]
    assert "昭和31年" not in _text(F, d)
    for c in car:
        assert _text(F, c).count("附 則") == 1


def test_bracket_body_of_bare_designation_is_not_next_caption():
    # Mexican state codes (SCJN): an article printed as a bare designation whose only text is a bracketed
    # repeal note; the note is that article's body, not the caption of the next article
    F = ("# LEY\n\n###### Artículo 1.\n\nEsta ley es de orden público.\n\n###### Artículo 2.\n\n"
         "(DEROGADO, D.O. 1 DE ENERO DE 2013)\n\n###### Artículo 3.\n\n(DEROGADO, D.O. 1 DE ENERO DE 2013)\n\n"
         "###### Artículo 4.\n\nTexto.\n").encode()
    out, ps = _provs(F)
    t = {(p.get("label_raw") or ""): _text(F, p) for p in ps}
    a2 = next(k for k in t if k.endswith(" 2"))
    a3 = next(k for k in t if k.endswith(" 3"))
    a4 = next(k for k in t if k.endswith(" 4"))
    assert "DEROGADO" in t[a2] and t[a3].lstrip("# ").startswith("Artículo 3"), t
    assert t[a4].lstrip("# ").startswith("Artículo 4") and "DEROGADO" in t[a3], t


def test_latin_caption_keeps_one_line_rule():
    F = ("Artículo 1. Texto uno.\n\n(Objeto)\n\nArtículo 2. Texto dos.\n").encode()
    out, ps = _provs(F)
    t = [_text(F, p) for p in ps if p.get("label_raw")]
    assert "(Objeto)" in t[0] and t[1].startswith("Artículo 2"), t


def test_long_amendment_history_stays_with_article_before():
    # Wakayama: a history line of many amending ordinances is the note of the article above it
    F = ("第1条　定数は、定める。\n(昭34条例45・昭36条例1・平31条例48・令2条例34・一部改正)\n第2条　定数は、91人とする。\n"
         "(平17条例48・全改、平18条例48・一部改正)\n第3条　市町村立の学校。\n").encode()
    out, ps = _provs(F)
    t = [_text(F, p) for p in ps if p.get("label_raw")]
    assert "昭34条例45" in t[0] and t[1].startswith("第2条") and "平17条例48" in t[1] and t[2].startswith("第3条"), t
