"""FX10c (18 Dec 2026): R-TR triage of 7d1cf548 and the FX10c seeded TR sample: every printed party role label opens a
party (capitals or mixed case, numbered, two-line labels), the numbered names under a label are parties (counsel lines
between them keep the list open), a label whose name is blanked stays a note (a party needs a name, K03), and a
quotation printed over several lines stays in the sentence that frames it."""
from compiler.frontends.courts2 import common, rules_tr as tr

HEAD = ["Danıştay 6. Daire 2021/1 E. , 2022/2 K.", "", '"İçtihat Metni" T.C.', "D A N I Ş T A Y", "ALTINCI DAİRE",
        "Esas No : 2021/1", "Karar No : 2022/2", ""]
TAIL = ["", "İSTEMİN KONUSU : … İdare Mahkemesi kararının bozulması istenilmektedir.", "", "TÜRK MİLLETİ ADINA",
        "Karar veren Danıştay Altıncı Dairesince gereği görüşüldü:"]


def seg(header, body=()):
    data = "\n".join(HEAD + header + TAIL + list(body) + ["Açıklanan nedenlerle oybirliğiyle karar verildi."]).encode()
    us, res = common.segment(data, tr, {"court_id": "tr-danistay"})
    return us, res


def kinds(us, res, prefix):
    return [lab[1] for u, lab in zip(us, res["labels"]) if u[2].startswith(prefix)]


def test_role_labels_are_parties():
    us, res = seg(["TEMYİZ EDENLER : … Belediye Başkanlığı", "Karşı Taraf (Davacı) : … Ltd. Şti.",
                   "DAVALI YANINDA MÜDAHİL : … A.Ş.", "Diğer Davalı : … Kaymakamlığı", "VEKİLİ : Av. …"])
    for p in ("TEMYİZ EDENLER", "Karşı Taraf", "DAVALI YANINDA", "Diğer Davalı"):
        assert kinds(us, res, p) == ["party"], p
    assert kinds(us, res, "VEKİLİ") == ["note"]
    roles = sorted(r[3] or "" for r in res["parties"])
    assert roles == ["appellant", "claimant", "defendant", "intervener"]


def test_numbered_names_under_a_label_are_parties_and_counsel_stays_a_note():
    us, res = seg(["TEMYİZ EDEN (DAVALILAR) : 1- … Büyükşehir Belediye Başkanlığı", "VEKİLİ : Av. …",
                   "2- … Belediye Başkanlığı", "VEKİLİ : Av. …", "KARŞI TARAF (DAVACI) : … Kaymakamlığı"])
    assert kinds(us, res, "2- …") == ["party"]
    assert kinds(us, res, "VEKİLİ") == ["note", "note"]
    assert len(res["parties"]) == 3


def test_blanked_name_label_stays_a_note():
    us, res = seg(["Temyiz İsteminde Bulunan (Davacı) :", "Vekili :", "Karşı Taraf (Davalı) : - ANKARA"])
    assert kinds(us, res, "Temyiz İsteminde") == ["note"]
    assert kinds(us, res, "Karşı Taraf") == ["party"]


def test_quotation_over_several_lines_stays_in_its_sentence():
    body = ['2577 sayılı Kanunun 49. maddesinde, "a) Görev ve yetki dışında bir işe bakılmış olması,',
            "b) Hukuka aykırı karar verilmesi,",
            'c) Usul hükümlerine uyulmamış olması" sebeplerinden birinin varlığı hâlinde kararın bozulacağı kurala '
            "bağlanmıştır."]
    us, res = seg([], body)
    (u,) = [u for u in us if u[2].startswith("2577 sayılı")]
    assert u[2].rstrip().endswith("kurala bağlanmıştır.")
