"""A council decision that prints its decree twice, word for word (the adopted decree, then the committee
report's copy; izmir buyuksehir 2022/11/1367 and 2024/11/1154). The articles are provisions once; the last
article holds its designation and its first paragraph, never the tables and the report after it; the second
printing is a note that names the span it repeats; no byte is lost."""
from _lp_util import build, text, kind
from test_tr_madde import TEXT, ART, LONG

BARE = ["MECLİS KARARI", "", "Komisyon raporu oybirliği ile kabul edildi.", "", "2025 YILI BÜTÇE KARARNAMESİ", ""]
BODY = ["Belediye birimleri için 100.000,00 TL ödenek verilmiştir.",
        "Bu kararname hükümleri 01 Ocak 2025 tarihinde yürürlüğe girer.",
        "Bu kararname hükümlerini üst yönetici yürütür."]
AFTER = ["2025 Mali Yılı Bütçe Denge Kararnamesi 3 (üç) madde üzerinden madde madde incelenmiş olup, "
         "Komisyonumuzca oybirliği ile uygun görülmüştür.", "", "2025 MALİ YILI GİDER BÜTÇESİ", "", "01", "",
         "40.000,00", ""]


def _series(body=BODY):
    out = []
    for i, t in enumerate(body, 1):
        out += ["Madde %d" % i, "", t, ""]
    return out


TWICE = "\n".join(BARE + _series() + AFTER + ["Plan ve Bütçe Komisyonu Raporu", "", "2025 YILI BÜTÇE KARARNAMESİ",
                                               ""] + _series() + AFTER + ["SONUÇ:", "", "Kabul edilmiştir."]) + "\n"


def _top(out):
    root = [n for n in out["node"] if n["kind"] == "instrument"][0]
    return [n for n in out["node"] if n["parent_key"] == root["node_key"]]


def _no_text_outside(out):
    top = sorted((n["segments"][0][1], n["segments"][0][2]) for n in _top(out))
    blob = out["_blobs"][_top(out)[0]["segments"][0][0]]
    gaps = b"".join(blob[a:b] for (_, a), (b, _) in zip(top, top[1:])) + blob[:top[0][0]] + blob[top[-1][1]:]
    assert not gaps.strip()
    assert all(a[1] <= b[0] for a, b in zip(top, top[1:]))


def test_articles_once_and_last_article_ends_at_its_paragraph():
    out = build({"text.txt": TWICE.encode()}, 3, single="text.txt", unit="l:test-tr")
    prov = kind(out, "provision")
    assert [text(out, p).split("\n")[0] for p in prov] == ["Madde 1", "Madde 2", "Madde 3"]
    assert text(out, prov[2]) == "Madde 3\n\n" + BODY[2]
    assert not any((p.get("ext") or {}).get("address_repeated") for p in prov)
    assert out["_stats"]["provisions"] == 3
    _no_text_outside(out)


def test_second_printing_is_a_note_naming_the_span_it_repeats():
    out = build({"text.txt": TWICE.encode()}, 3, single="text.txt", unit="l:test-tr")
    prov, rep = kind(out, "provision"), kind(out, "note", "repeated_printing")
    assert len(rep) == 1
    s, e = prov[0]["segments"][0][1], prov[-1]["segments"][0][2]
    blob = out["_blobs"][prov[0]["segments"][0][0]]
    assert text(out, rep[0]).encode() == blob[s:e]
    assert rep[0]["ext"]["repeats"] == [s, e] and rep[0]["ext"]["articles"] == 3
    after = kind(out, "note", "after_articles")
    assert len(after) == 2
    assert text(out, after[0]).startswith("2025 Mali Yılı Bütçe Denge Kararnamesi 3 (üç) madde üzerinden")
    assert text(out, after[0]).endswith("2025 YILI BÜTÇE KARARNAMESİ")
    assert text(out, after[1]).endswith("Kabul edilmiştir.")
    assert out["_stats"].get("repeated_printing") == 1


def test_article_text_on_the_designation_line():
    out = build({"text.txt": TEXT.encode()}, 4, single="text.txt", unit="l:test-tr")
    prov = kind(out, "provision")
    assert len(prov) == 10
    assert text(out, prov[9]) == "Madde 10- " + ART[9] + LONG
    assert len(kind(out, "note", "repeated_printing")) == 1
    assert "ibarettir" in text(out, kind(out, "note", "after_articles")[0])
    _no_text_outside(out)


def test_a_second_series_with_other_words_is_not_a_repeated_printing():
    other = list(BODY)
    other[1] = "Bu kararname hükümleri 01 Ocak 2026 tarihinde yürürlüğe girer."
    t = "\n".join(BARE + _series() + AFTER + ["Rapor", ""] + _series(other)) + "\n"
    out = build({"text.txt": t.encode()}, 3, single="text.txt", unit="l:test-tr")
    assert not kind(out, "note", "repeated_printing")
    assert out["_stats"].get("repeated_printing", 0) == 0


def test_bare_designation_line_is_a_label():
    """"Madde 1" alone on its line (the text follows after a blank line) is an article label; a designation
    inside a sentence, or with words before it, is not."""
    from compiler.frontends.landprov import labels
    assert labels.line_label("Madde 1")[0] == "art:1"
    assert labels.line_label("MADDE 11  ")[0] == "art:11"
    assert labels.line_label("Madde 1")[1] == "Madde 1"
    assert labels.line_label("Madde 11 üzerinden incelenmiştir") is None
    assert labels.line_label("Geçici Madde 1") is None
    assert labels.line_label("madde 3") is None


def test_index_rows_of_the_second_printing_are_explained_by_count():
    # the index cuts both printings (3 + 3 rows); the tree holds 3 provisions and one repeated_printing note
    out = build({"text.txt": TWICE.encode()}, 6, single="text.txt", unit="l:test-tr")
    ia = out["index_act"][0]
    assert out["_stats"]["provisions"] == 3 and ia["provisions"] == 6
    assert "repeated printing" in ia["explanation"] and "3 articles" in ia["explanation"]


def test_more_index_rows_than_both_printings_stay_unexplained():
    out = build({"text.txt": TWICE.encode()}, 7, single="text.txt", unit="l:test-tr")
    assert not out["index_act"][0].get("explanation")


def test_no_explanation_when_the_tree_has_the_stated_count():
    out = build({"text.txt": TWICE.encode()}, 3, single="text.txt", unit="l:test-tr")
    assert not out["index_act"][0].get("explanation")
