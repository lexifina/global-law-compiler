"""A Turkish council decision held as one text file (izmir buyuksehir 2022/11/1367): committee paragraphs, the
decree's title, Madde 1 to 10 in the form "Madde N- text", budget tables, then the committee report that prints
the ten articles again. Every article is a provision bound to its own text; articles 1 to 6 are never preamble
and article 8 is never inside article 7."""
from _lp_util import build, text, kind

HEAD = ["MECLİS KARARI", "", "Belediye Meclisimizin 14/11/2022 tarihli toplantısında Plan ve Bütçe Komisyonuna "
        "havale edilen 2023 Mali Yılı Bütçesi görüşüldü.", "", "Komisyon raporu oybirliği ile kabul edildi.", "",
        "2023 YILI BÜTÇE KARARNAMESİ", ""]
ART = ["Belediyenin 2023 mali yılı giderleri için 100.000,00 TL ödenek verilmiştir.",
       "Belediyenin 2023 mali yılı gelirleri 100.000,00 TL olarak tahmin edilmiştir.",
       "Gider ve gelir bütçesi denktir.",
       "Ödenekler bütçe cetvellerinde gösterilmiştir.",
       "Gelirlerin dayanağı olan hükümler (B) cetvelinde gösterilmiştir.",
       "Aktarmalar 5393 sayılı Kanunun 18. maddesine göre yapılır.",
       "Aşağıdaki cetveller bu kararnameye eklidir:\n(A) Ödenek cetveli\n(B) Gelir cetveli\n(C) Dayanak cetveli",
       "Bu kararname 01/01/2023 tarihinde yürürlüğe girer.",
       "Görevlendirmelerde 6245 sayılı Kanun hükümleri uygulanır.",
       "Bu kararname hükümlerini Belediye Başkanı yürütür."]


LONG = (" Bu hüküm, ilgili kanun ve yönetmeliklerde belirtilen usul ve esaslara uygun olarak, üst yönetici ve "
        "harcama yetkililerince bütçe yılı içinde uygulanır ve sonuçları meclise bildirilir.")


def _articles():
    # as in the source: the lines of articles 7 and 9 are short, the others are long paragraphs (the
    # engine's splitter reads only the short ones as article lines)
    out = []
    for i, t in enumerate(ART, 1):
        out += ["Madde %d- %s%s" % (i, t, "" if i in (7, 9) else LONG), ""]
    return out


def test_fixture_is_split_by_the_engine_as_the_source_is():
    from compiler.frontends.landprov import adapter
    ch = adapter.split_text(TEXT.split("\n"), first_line=1, md_only=False)
    assert [c["path"][0] for c in ch][:3] == ["pre", "art:7", "art:9"]


TEXT = "\n".join(HEAD + _articles() + ["İşbu kararname 10 maddeden ibarettir.", "", "2023 MALİ YILI GİDER BÜTÇESİ",
                 "01 | Personel giderleri | 40.000,00", "02 | Sosyal güvenlik | 10.000,00", "",
                 "Plan ve Bütçe Komisyonu Raporu", "", "2023 YILI BÜTÇE KARARNAMESİ", ""] + _articles()) + "\n"


def test_madde_label():
    from compiler.frontends.landprov import labels
    assert labels.line_label("Madde 7- Aşağıdaki cetveller")[0] == "art:7"
    assert labels.line_label("MADDE 12 – Bu Kanun")[0] == "art:12"
    assert labels.line_label("Geçici Madde 1- Bu") is None
    assert labels.line_label("5393 sayılı Kanunun 18. maddesine göre") is None


def test_every_article_is_a_provision_with_its_own_text():
    out = build({"text.txt": TEXT.encode()}, 4, single="text.txt", unit="l:test-tr")
    prov = kind(out, "provision")
    assert [p.get("label_raw") for p in prov] == ["Madde %d-" % i for i in range(1, 11)]
    for i, p in enumerate(prov, 1):
        t = text(out, p)
        assert t.startswith("Madde %d- " % i) and ART[i - 1].split("\n")[0] in t
        if i < 10:
            assert "Madde %d-" % (i + 1) not in t
    pre = kind(out, "preamble")
    assert len(pre) == 1 and "Madde" not in text(out, pre[0]) and "MECLİS KARARI" in text(out, pre[0])
    # nothing lost: the spans of the top-level nodes cover every non-blank byte of the file
    blob = out["_blobs"][prov[0]["segments"][0][0]]
    root = [n for n in out["node"] if n["kind"] == "instrument"][0]
    top = sorted((n["segments"][0][1], n["segments"][0][2]) for n in out["node"] if n["parent_key"] == root["node_key"])
    gaps = b"".join(blob[a:b] for (_, a), (b, _) in zip(top, top[1:])) + blob[:top[0][0]] + blob[top[-1][1]:]
    assert not gaps.strip()
