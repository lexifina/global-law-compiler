from compiler.frontends.common.marker_screen import screen, is_sole_article, markers_in, collapsed, marker_number


def spans(data, *pieces):
    out = []
    for p in pieces:
        s = data.index(p.encode())
        out.append((s, s + len(p.encode())))
    return out


def test_vn_dieu_collapsed_into_heading_is_found():
    d = "Nghị định\n## Điều 1. Phạm vi\nnội dung\n## Điều 2. Đối tượng\nnội dung\n".encode()
    whole = [(0, len(d), "heading")]
    f = screen(d, whole)
    assert [x.marker for x in f] == ["Điều 1.", "Điều 2."]


def test_vn_each_dieu_own_node_is_clean():
    t = "Nghị định\n## Điều 1. Phạm vi\nnội dung\n## Điều 2. Đối tượng\nnội dung\n"
    d = t.encode()
    a = d.index("## Điều 1".encode()); b = d.index("## Điều 2".encode())
    assert screen(d, [(0, len(d)), (a, b), (b, len(d))]) == []


def test_br_sp_articles_trapped_in_heading():
    d = "DECRETO Nº 61.460\nArt. 1º - Fica\nArt. 2º - Este decreto\n".encode()
    f = screen(d, [(0, len(d), "heading")])
    assert len(f) == 2 and f[0].label == "heading"


def test_ko_jo_and_jp_jo():
    d = "부 칙\n제1조(시행일) 이 법은\n제2조 경과\n".encode()
    assert len(screen(d, [(0, len(d))])) == 2
    j = "附　則\n第一条　この法律は\n第二条　経過\n".encode()
    assert len(screen(j, [(0, len(j))])) == 2


def test_article_in_signature_block():
    d = b"Article 1. Scope\ntext\nIN WITNESS WHEREOF\nArticle 2. Entry\n"
    a = d.index(b"Article 1"); w = d.index(b"IN WITNESS")
    f = screen(d, [(a, w, "art-1"), (w, len(d), "signature")])
    assert [x.label for x in f] == ["signature"]


def test_cross_reference_mid_line_is_not_a_marker():
    d = b"Article 1. Scope\nas set out in Article 2. of this act\n"
    assert screen(d, [(0, len(d))]) == []


def test_bg_ru_ar_fa_markers():
    d = "Чл. 1. Текст\nЧл. 2. Текст\nماده 1 - متن\nالمادة 2 - نص\n".encode()
    assert len(list(markers_in(d))) == 4


def test_unowned_marker_is_left_to_own_gaps():
    d = b"Article 1. A\nArticle 2. B\n"
    assert screen(d, []) == []


def test_sole_article_phrases_with_zwnj():
    assert is_sole_article("ماده\u200cواحده - متن")
    assert is_sole_article("ماده واحده - متن")
    assert is_sole_article("Член единствен. Текст")
    assert is_sole_article("Article unique. Le présent")
    assert is_sole_article("Single article")
    assert not is_sole_article("Article 1. Scope")


def test_collapsed_same_number_twice_is_clean():
    assert not collapsed(["Art. 3", "Art. 3º"])
    assert not collapsed(["제4조", "제4조"])


def test_collapsed_descending_crossref_is_clean():
    assert not collapsed(["Article 30.", "Article 25."])


def test_collapsed_jp_ascending_is_flagged():
    assert collapsed(["第1条", "第2条", "第3条", "第4条"])
    assert collapsed(["第一条", "第二条"])
    assert collapsed(["第１条", "第３条"])


def test_collapsed_gap_and_sub_numbers():
    assert collapsed(["Điều 1.", "Điều 4."])
    assert not collapsed(["Article 1.", "Article 90."])
    assert collapsed(["第三条", "第三条の二"])
    assert marker_number("第二十五条") == (25, 0)
    assert marker_number("제10조의2") == (10, 2)
    assert marker_number("المادة ٣ -") == (3, 0)


def test_collapsed_single_or_empty_is_clean():
    assert not collapsed([])
    assert not collapsed(["Article 1."])
