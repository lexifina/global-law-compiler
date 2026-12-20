"""b1r3 regression cases from the verifier's b1r2 findings (synthetic copies shaped like held items):
Thai 'มาตรา ๑' designations with page banners between them; Mexican transitional series after a sole article
that is the last article, and ordinal article words; a US section reference that wraps onto a new line; French
bare '## Article' marker lines that belong to the next article."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass   # noqa: F401


def prov(b):
    return [n for n in b.rows("node") if n["kind"] == "provision"]


def text_of(b, n):
    blob = next(iter(b.blobs.values())) if len(b.blobs) == 1 else None
    s = n["segments"][0]
    data = b.blobs[s[0]] if s[0] in b.blobs else blob
    return data[s[1]:s[2]].decode("utf-8")


TH = ("---\ntitle: พระราชบัญญัติ ทดสอบ พ.ศ. ๒๕๕๑\nlanguage: th\n---\n"
      "พระราชบัญญัติ\nทดสอบ\nพ.ศ. ๒๕๕๑\n\nโดยที่เป็นการสมควรมีกฎหมายว่าด้วยการทดสอบ\n\n"
      "มาตรา ๑ พระราชบัญญัตินี้เรียกว่า \"พระราชบัญญัติทดสอบ พ.ศ. ๒๕๕๑\"\n\n"
      "มาตรา ๒ พระราชบัญญัตินี้ให้ใช้บังคับตั้งแต่วันถัดจากวันประกาศในราชกิจจานุเบกษาเป็นต้นไป\n\n"
      "หน้า ๒\nเล่ม ๑๒๕ ตอนที่ ๑๐๙ ก ราชกิจจานุเบกษา ๑๔ ตุลาคม ๒๕๕๑\n\n"
      "มาตรา ๓ ในพระราชบัญญัตินี้ ให้ใช้บังคับตามมาตรา ๒\nและตามมาตรา ๑ ด้วย\n\n"
      "มาตรา ๔ ให้รัฐมนตรีรักษาการตามพระราชบัญญัตินี้\n\nผู้รับสนองพระราชโองการ\n")


def test_thai_designations_split_and_banners_do_not():
    b, [(tid, st)] = bundle([(rec("th1", unit="2:th-gazette"), TH.encode())])
    p = prov(b)
    assert not st["whole_text"]
    assert [x["ext"]["path"][-1] for x in p] == ["art:1", "art:2", "art:3", "art:4"]
    assert "ตามมาตรา ๑" in text_of(b, p[2])
    all_pass(b)


def test_thai_mid_line_reference_does_not_split():
    t = ("---\ntitle: ประกาศ\nlanguage: th\n---\nประกาศ\n\nให้ใช้บังคับตามมาตรา ๓\nแห่งพระราชบัญญัติ และตามมาตรา ๔ ด้วย\n")
    b, [(tid, st)] = bundle([(rec("th2", unit="2:th-gazette"), t.encode())])
    assert st["whole_text"] and len(prov(b)) == 1
    all_pass(b)


MXL = ("---\ntitle: Decreto por el que se reforma la Ley.\nkind: decree\nlanguage: es\n---\n"
       "DECRETO por el que se reforma el artículo 5 de la Ley.\n\nEL CONGRESO GENERAL DECRETA:\n\n"
       "ARTÍCULO ÚNICO.- Se reforma el artículo 5 de la Ley, en los términos siguientes.\n\n"
       "TRANSITORIO\n\nÚNICO. El presente Decreto entrará en vigor al día siguiente de su publicación.\n\n"
       "Ciudad de México, a 1 de marzo de 2020.- Dip. A, Presidenta.\n")


def test_mx_transitional_after_last_sole_article():
    b, [(tid, st)] = bundle([(rec("mx3", unit="2:mx-dof"), MXL.encode())])
    p = prov(b)
    trans = [x for x in p if x["ext"]["path"][:1] == ["trans"]]
    oper = [x for x in p if x["ext"]["path"][:1] != ["trans"]]
    assert len(oper) == 1 and len(trans) == 1
    assert "TRANSITORIO" not in text_of(b, oper[0])
    assert text_of(b, trans[0]).startswith("ÚNICO.")
    all_pass(b)


ORDS = ["Primero", "Segundo", "Tercero", "Cuarto", "Quinto", "Sexto", "Séptimo", "Octavo", "Noveno", "Décimo",
        "Décimo Primero"]


def test_mx_ordinal_articles_split():
    body = "".join("Artículo %s.- Se dispone la medida número %d.\n\n" % (w, k + 1) for k, w in enumerate(ORDS))
    t = ("---\ntitle: Acuerdo\nlanguage: es\n---\nACUERDO por el que se emiten disposiciones.\n\n" + body +
         "TRANSITORIO\n\nÚnico.- El presente Acuerdo entrará en vigor el día de su publicación.\n")
    b, [(tid, st)] = bundle([(rec("mx4", unit="2:mx-dof"), t.encode())])
    p = prov(b)
    assert not st["whole_text"]
    oper = [x for x in p if x["ext"]["path"][:1] != ["trans"]]
    assert len(oper) == 11 and oper[-1]["ext"]["path"][-1] == "art:11"
    assert sum(1 for x in p if x["ext"]["path"][:1] == ["trans"]) == 1
    all_pass(b)


US = ("---\ntitle: Rule\nlanguage: en\n---\n# Rule\n\nSec. 240.15c3-1. Net capital.\n\nThe broker shall keep the "
      "reserve as required by\nSec. 240.15c3-3. Such review shall be made monthly.\n\n"
      "Sec. 240.15c3-2. Customers' free credit balances.\n\nThe broker shall notify each customer.\n")


def test_us_wrapped_section_reference_is_not_a_heading():
    b, [(tid, st)] = bundle([(rec("us1", unit="2:us-fr"), US.encode())])
    p = prov(b)
    assert len(p) == 2, [x["ext"]["path"] for x in p]
    assert "Such review" in text_of(b, p[0])
    all_pass(b)


FR = ("---\ntitle: Décret n° 98-35\nlanguage: fr\n---\nLe Premier ministre,\n\nDécrète :\n\n"
      "## Article\n\nArt. 1er. - Le présent décret s'applique aux services.\n\n"
      "## Article\n\nArt. 2. - Les dispositions sont abrogées.\n\n"
      "## Article\n\nArt. 3. - Le ministre est chargé de l'exécution du présent décret.\n")


def test_fr_bare_article_marker_belongs_to_next_article():
    b, [(tid, st)] = bundle([(rec("fr1", unit="2:fr-jo"), FR.encode())])
    p = prov(b)
    assert len(p) == 3
    for x in p:
        assert not text_of(b, x).rstrip().endswith("## Article"), text_of(b, x)
    pre = [n for n in b.rows("node") if n["kind"] == "preamble"]
    assert all("## Article" not in text_of(b, n) for n in pre)
    all_pass(b)
