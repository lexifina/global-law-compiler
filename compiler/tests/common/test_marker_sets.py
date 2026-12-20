import pytest
from compiler.frontends.common.marker_screen import screen, collapsed, DEFAULT_MARKERS
from compiler.frontends.common.marker_sets import markers_for, SETS


def one_leaf(d):
    return [(0, len(d), "leaf")]


@pytest.mark.parametrize("name,text", [
    ("cs", "Zákon\nčl. 1\nText\nčl. 3\nText\nčl. 6\nText\n"),
    ("pl", "Ustawa\n§ 9. Tekst\n§ 10. Tekst\nRozdział 7\nTekst\n"),
    ("us", "AN ORDINANCE\nSECTION 1. Text\nSEC. 2. Text\nSection 3. Text\n"),
    ("de", "Gesetz\n§ 4 Text\n§ 5 Text\n"),
    ("nl", "Wet\nArtikel 1\nTekst\nArtikel 2\nTekst\n"),
    ("it", "Lege\nArticolul 1\nText\nArticolul 2\nText\n"),
    ("hu", "Törvény\n1. §\nSzöveg\n2. §\nSzöveg\n"),
    ("tr", "Kanun\nMADDE 1 - Metin\nMADDE 2 - Metin\n"),
    ("num", "Matn\n1. Text\n2. Text\n"),
])
def test_set_finds_collapse_default_misses(name, text):
    d = text.encode()
    assert screen(d, one_leaf(d)) == []  # DEFAULT_MARKERS miss this style
    f = screen(d, one_leaf(d), markers_for(name))
    assert len(f) >= 2


def test_us_default_misses():
    d = "AN ORDINANCE\nSECTION 1. Text\nSEC. 2. Text\n".encode()
    assert screen(d, one_leaf(d)) == []


def test_owned_markers_not_reported():
    d = "čl. 1\nText\nčl. 2\nText\n".encode()
    a = d.index(b"\xc4\x8dl. 2")
    nodes = [(0, a, "1"), (a, len(d), "2")]
    assert screen(d, nodes, markers_for("cs")) == []


def test_collapsed_on_found_markers():
    d = "Zákon\nčl. 3\nText\nčl. 6\nText\n".encode()
    f = screen(d, one_leaf(d), markers_for("cs"))
    assert collapsed([x.marker for x in f])


def test_inline_reference_not_line_initial():
    d = "Text podle čl. 3 a čl. 6 zákona.\n".encode()
    assert screen(d, one_leaf(d), markers_for("cs")) == []


def test_markers_for_order_and_dedupe():
    m = markers_for("pl", "pl", "de")
    assert m[:len(DEFAULT_MARKERS)] == DEFAULT_MARKERS
    assert len(m) == len(set(m))
    assert markers_for("cs", default=False) == SETS["cs"]
    with pytest.raises(KeyError):
        markers_for("xx")


# 16 Dec 10:5xZ: sets from the B1 verdicts 07523ae4 (CN), b11e9cfb (KR), be4b3751 (PL, ES), 108de04f (BE)
@pytest.mark.parametrize("name,text", [
    ("zh", "第十三条 内容\n第十四条国家实行\n第十五条国家鼓励\n"),
    ("zh", "第十八条 内容\n第四章\n法律责任\n第五章 附则\n"),
    ("ko_annex", "부칙\n이 영은 공포한 날부터 시행한다.\n[별표 1] 수수료\n[별표 2] 과태료\n"),
    ("pl_res", "§ 3. Wykonanie powierza się Wójtowi.\nUCHWAŁA NR 12/2019\nRADY GMINY\nUCHWAŁA NR 13/2019\n"),
    ("fr_div", "Art. 5. Texte.\nCHAPITRE II\nTexte\nANNEXE 1\nTexte\n"),
])
def test_new_set_finds_collapse_default_misses(name, text):
    d = text.encode()
    base = [f for f in screen(d, one_leaf(d)) if not f.marker.startswith("第")]
    f = screen(d, one_leaf(d), markers_for(name, default=False))
    assert len(f) >= 2
    assert len(f) > len(base)


def test_es_disp_counts_without_numbers():
    d = "Artículo único.\nTexto.\nDisposición adicional primera.\nTexto.\nDISPOSICIÓN FINAL ÚNICA\nTexto.\n".encode()
    f = screen(d, one_leaf(d), markers_for("es_disp", default=False))
    assert [x.marker.split()[1].lower() for x in f] == ["adicional", "final"]


def test_new_sets_skip_running_text():
    d = ("Según el artículo 3 y la disposición adicional primera.\n"
         "zgodnie z uchwałą nr 12/2019\nvoir chapitre II du titre IV\n"
         "본문에서 별표 1을 참조한다\n依照本法第十五条的规定\n").encode()
    for n in ("zh", "ko_annex", "pl_res", "es_disp", "fr_div"):
        assert screen(d, one_leaf(d), markers_for(n, default=False)) == [], n


def test_owned_zh_article_not_reported():
    d = "第十四条国家实行\n第十五条国家鼓励\n".encode()
    a = d.index("第十五条".encode())
    assert screen(d, [(0, a, "14"), (a, len(d), "15")], markers_for("zh", default=False)) == []
