"""B8 repair tests: the B1.3 and B1.7 cases of verify5 on b7 (91697fd). Synthetic texts."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)

from compiler.frontends.repo_prov import embedded as E      # noqa: E402


def _split(text, path=("sec:185",)):
    A = text.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=list(path)))
    return A, ps


def _kinds(A, ps):
    return [(p["kind"], A[p["s"]:p["e"]].decode()) for p in ps]


def test_ag_part_heading_keeps_its_caption_line():
    A, ps = _split("185. Revocation\n(1) The Cannabis Regulations are revoked.\n\nPART IX\nBUSINESS RECORDS\n")
    k = _kinds(A, ps)
    assert k[0][0] == "provision" and k[0][1].endswith("revoked.")
    assert k[1:] == [("heading", "PART IX\nBUSINESS RECORDS")]


def test_ec_capitulo_caption_after_blank_line_joins_heading():
    A, ps = _split("Art. 54.- El buque deberá llevar el equipo.\n\nCapítulo VII\n\nDE LAS RADIOCOMUNICACIONES\n",
                   ("art:054",))
    assert _kinds(A, ps)[1:] == [("heading", "Capítulo VII\n\nDE LAS RADIOCOMUNICACIONES")]


def test_heading_without_caption_unchanged_and_prose_stays_note():
    A, ps = _split("185. Revocation\nThe rules are revoked.\n\nPART IX\nThis Part applies to records.\n")
    k = _kinds(A, ps)
    assert k[1] == ("heading", "PART IX")
    assert k[2] == ("note", "This Part applies to records.")


def test_second_heading_is_not_taken_as_caption():
    A, ps = _split("185. Revocation\nThe rules are revoked.\n\nPART IX\nCHAPTER 1\n")
    assert _kinds(A, ps)[1] == ("heading", "PART IX")


def test_tj_decision_signed_by_sarvaziri_is_framed():
    t = ("ДЕВОНИ ВАЗИРОНИ ҶУМУРИИ ТОҶИКИСТОН\nҚАРОР\nДар бораи сохтмони СЭО\n"
         "Бо мақсади таъмини сохтмон, Девони Вазирони Ҷумҳурии Тоҷикистон қарор мекунад:\n"
         "1. Ба маълумот гирифта шавад.\n2. Вазорати молия маблағ ҷудо намояд.\n3. Иҷро карда шавад.\n"
         "Сарвазири\nҶумҳурии Тоҷикистон И. Ҳаёев\nш. Душанбе,\nаз 29 декабри соли 1991, № 383\nҚАРОР\n")
    A, ps = _split(t, ("matn",))
    k = _kinds(A, ps)
    assert [x[0] for x in k] == ["heading"] + ["provision"] * 4 + ["signature", "note"]
    assert k[0][1].endswith("Дар бораи сохтмони СЭО")
    assert k[1][1].startswith("Бо мақсади") and k[1][1].endswith("қарор мекунад:")
    assert k[2][1].startswith("1. ") and k[4][1] == "3. Иҷро карда шавад."
    assert k[5][1].startswith("Сарвазири") and k[5][1].endswith("№ 383")


def test_tj_decision_with_annex_after_signature_is_framed():
    t = ("Ҳукумати Ҷумҳурии Тоҷикистон\nҚАРОР\nДар бораи тамдид\n"
         "Мутобиқи моддаи 213 Ҳукумати Ҷумҳурии Тоҷикистон қарор мекунад:\n"
         "1. Мӯҳлат тамдид карда шавад.\n2. Риоя карда шавад.\n"
         "Раиси\nҲукумати Ҷумҳурии Тоҷикистон Эмомалӣ Раҳмон\nаз 31 декабри соли 2014 № 818\nш. Душанбе\n"
         "ҚАРОР\nНомгӯи воситаҳо\n" + "".join("|сатр %d | 1 |\n" % i for i in range(12)))
    A, ps = _split(t, ("matn",))
    k = _kinds(A, ps)
    assert [x[0] for x in k] == ["heading"] + ["provision"] * 3 + ["signature", "note"]
    assert k[3][1] == "2. Риоя карда шавад."
    assert k[4][1].startswith("Раиси") and k[4][1].endswith("№ 818")


def test_tj_spelling_variants_karor_and_prezideni_are_framed():
    for dec, sig in (("карор мекунад:", "Раиси"), ("фармон медиҳам:", "Президени")):
        t = ("ҲУКУМАТИ ҶУМҲУРИИ ТОҶИКИСТОН\nДар бораи тадбирҳо\nБо дарназардошти вазъият " + dec + "\n"
             "1. Маблағ ҷудо карда шавад.\n2. Иҷро карда шавад.\n" + sig +
             "\nҶумҳурии Тоҷикистон Э. Раҳмонов\nаз 26 марти соли 1997 № 122\nш. Душанбе\nҚАРОР\n")
        A, ps = _split(t, ("matn",))
        assert [x[0] for x in _kinds(A, ps)] == ["heading"] + ["provision"] * 3 + ["signature", "note"], dec


def test_capital_caption_wrapped_over_two_lines_joins_heading():
    A, ps = _split("54. Uso\nEl uso es libre.\n\nCapítulo VII\n\nDEL REGISTRO DE LAS\n\nNAVES\n")
    assert _kinds(A, ps)[1:] == [("heading", "Capítulo VII\n\nDEL REGISTRO DE LAS\n\nNAVES")]
    A, ps = _split("185. Revocation\nThe rules are revoked.\n\nPART IX\nMEDICINAL CANNABIS BUSINESS\n"
                   "APPLICATIONS, FEES AND LICENSING\n")
    assert _kinds(A, ps)[1:] == [("heading", "PART IX\nMEDICINAL CANNABIS BUSINESS\nAPPLICATIONS, FEES AND LICENSING")]


def test_mixed_case_line_after_capital_caption_stays_note():
    A, ps = _split("185. Revocation\nThe rules are revoked.\n\nPART IX\nBUSINESS RECORDS\nRecords Kept By Licensees\n")
    assert _kinds(A, ps)[1:] == [("heading", "PART IX\nBUSINESS RECORDS"), ("note", "Records Kept By Licensees")]


# b9: cases of the verify5 division screen 1dd5a177 on b8 (8fe59f3)

def test_stacked_division_headings_each_keep_their_caption():
    t = ("Artículo 91.- El Senado se compone de senadores.\n\nSECCIÓN IV\nPODER LEGISLATIVO\n"
         "CAPÍTULO I\nDISPOSICIONES GENERALES\n")
    A, ps = _split(t, ("art:091",))
    k = _kinds(A, ps)
    assert k[0][0] == "provision" and k[0][1].endswith("senadores.")
    assert k[1:] == [("heading", "SECCIÓN IV\nPODER LEGISLATIVO"),
                     ("heading", "CAPÍTULO I\nDISPOSICIONES GENERALES")]


def test_long_capital_caption_joins_part_heading():
    cap = ("ESTABLISHMENT OF THE NATIONAL TRUST FOR THE ADMINISTRATION OF PROPERTY HELD "
           "FOR RELIGIOUS AND CHARITABLE PURPOSES IN SRI LANKA")
    assert 120 < len(cap) <= 200
    A, ps = _split("24. Rules\nThe Minister may make rules.\n\nPART IV\n" + cap + "\n", ("sec:024",))
    assert _kinds(A, ps)[1:] == [("heading", "PART IV\n" + cap)]


def test_long_lower_case_line_is_still_not_a_caption():
    line = "This Part applies to " + "every trust " * 12 + "in the country"
    assert len(line) > 120
    A, ps = _split("24. Rules\nThe Minister may make rules.\n\nPART IV\n" + line + "\n", ("sec:024",))
    k = _kinds(A, ps)
    assert k[1] == ("heading", "PART IV") and k[2][0] == "note"


def test_upper_case_articulo_after_lead_division_line():
    t = "CAPÍTULO II. De la cobertura del Colegio\nARTÍCULO 3º.- El Colegio comprende a todos los profesionales.\n"
    A, ps = _split(t, ("articulo-3",))
    k = _kinds(A, ps)
    assert k == [("heading", "CAPÍTULO II. De la cobertura del Colegio\n"),
                 ("provision", "ARTÍCULO 3º.- El Colegio comprende a todos los profesionales.\n")] or \
        [x[0] for x in k] == ["heading", "provision"]
    assert k[1][1].startswith("ARTÍCULO 3º")


def test_lower_case_prose_before_article_is_not_a_lead_heading():
    t = "Se aprueba lo siguiente:\nARTÍCULO 3º.- El Colegio comprende a todos.\n"
    A, ps = _split(t, ("articulo-3",))
    assert not ps or [p["kind"] for p in ps][0] != "heading"
