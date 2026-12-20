"""B7 repair tests: the B1.3 and B1.7 cases of verify5 on b6 (dc5b1f2). Synthetic texts."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))

from compiler.frontends.repo_prov import embedded as E      # noqa: E402
from compiler.frontends.repo_prov import folder             # noqa: E402
from compiler.frontends.repo_prov import heading            # noqa: E402


def _txt(A, p):
    return A[p["s"]:p["e"]].decode()


def _hs(text, label):
    A = text.encode()
    r = heading.heading_span(A, 0, len(A), label)
    return None if r is None else A[r[0]:r[1]].decode()


def test_cn_sentence_with_cjk_punctuation_is_not_a_title():
    t = "第三条\n国家实行统一的标准管理制度。\n各级人民政府应当加强领导。\n"
    assert _hs(t, "第三条") is None


def test_cn_short_caption_still_a_title():
    t = "第三条\n管理体制\n\n国家实行统一的标准管理制度。\n"
    assert _hs(t, "第三条") == "管理体制"


def test_lu_wrapped_prose_before_number_is_not_a_title():
    t = ("Article 5\nCet article détaille les modalités d’application prévues à l’article\n"
         "37 de la loi modifiée du 8 juin 1999.\nLe Conseil d’État n’a pas d’observation.\n")
    assert _hs(t, "Article 5") is None
    t2 = ("Article 6\nLe Conseil d’État renvoie à son observation formulée à l’égard de l’article\n"
          "60.1. du projet.\nIl n’y a pas d’autre observation.\n")
    assert _hs(t2, "Article 6") is None


def test_pt_title_above_numbered_paragraph_kept():
    t = "Artigo 2.º\nReservas\n1 - Ao aprovar o presente Protocolo, a República formula reservas.\n2 - Outro.\n"
    assert _hs(t, "Artigo 2.º") == "Reservas"


def test_mx_division_heading_above_own_label():
    t = ("(DEROGADO, P.O. 30 DE DICIEMBRE DE 2023)\nCAPÍTULO IV (SIC)\n"
         "DE LA SECRETARÍA DE EDUCACIÓN Y DEPORTE\n"
         "Artículo 115-1. (DEROGADO, P.O. 28 DE DICIEMBRE DE 2024)\n")
    A = t.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["art:115-1"]))
    assert [(p["kind"], p.get("role")) for p in ps] == [
        ("note", "carried_to_previous"), ("heading", "division_heading"), ("provision", None)]
    assert _txt(A, ps[2]).startswith("Artículo 115-1.")
    assert _txt(A, ps[1]).endswith("DEPORTE")


def test_mx_label_below_needs_own_label():
    t = "CAPÍTULO IV\nDE LA SECRETARÍA\nArtículo 116. Texto.\n"
    A = t.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["art:115-1"])) or []
    assert not any(p.get("role") == "division_heading" for p in ps)


def test_sk_ad_hash_lines_above_label_are_division_headings():
    assert folder._carried_class("## TRETIA ČASŤ") == "heading"
    assert folder._carried_class("### Capítol segon. Disposicions generals") == "heading"
    assert folder._carried_class("## (2) ak ide o osobu,") == "carried"
    assert folder._carried_class("# a v odseku 3,") == "carried"
    assert folder._carried_class("Poznámka redakcie") == "editorial"


IE = ("TITLE BYE-LAWS 2020\n"
      "I, JOHN SMITH, Chief Executive, in exercise of the powers conferred on me, make the following bye-laws:\n"
      "1 Citation.\n1. These bye-laws may be cited as the Title Bye-Laws.\n"
      "2 Commencement.\n2. These bye-laws come into operation on 1 January.\n"
      "3 Interpretation.\n3. In these bye-laws a word has its meaning.\n"
      "GIVEN under my hand, 1 December 2020.\nJOHN SMITH\n"
      "EXPLANATORY NOTE.\nThis note is not part of the instrument.\n")


def test_ie_whole_act_file():
    A = IE.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["text:bye-law-3"]))
    ks = [p["kind"] for p in ps]
    assert ks == ["provision", "enacting_words", "provision", "provision", "provision", "signature", "note"]
    assert ps[0].get("orig") and _txt(A, ps[0]) == "TITLE BYE-LAWS 2020"
    assert [p.get("path") for p in ps[2:5]] == [["text:bye-law-%d" % n] for n in (1, 2, 3)]
    assert all(p.get("count") is False for p in ps[2:6])
    assert ps[6]["role"] == "explanatory_note"


def test_ar_next_article_caption():
    t = "Art. 184º: El contribuyente abonará la tasa.\nDe las exenciones\n"
    A = t.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["art:184"]))
    assert [(p["kind"], p.get("role")) for p in ps] == [("provision", None), ("heading", "next_caption")]
    assert _txt(A, ps[1]) == "De las exenciones"


def test_ar_last_line_with_number_is_text():
    t = "Art. 184º: El contribuyente abonará la tasa.\nComuníquese, publíquese y archívese 2020\n"
    A = t.encode()
    ps = E.split_file(A, 0, len(A), "provision", dict(path=["art:184"])) or []
    assert not any(p.get("role") == "next_caption" for p in ps)


def test_lu_gap_heading_then_prose_is_heading_and_note():
    from compiler.frontends.repo_prov import adapter
    t = ("Chapitre 2 – […]\nSection 1re – […] ».\n\n" + "Les articles sont à numéroter de manière continue.\n" * 12)
    A = t.encode()
    out = adapter.split_gap(A, (0, len(A)))
    assert [k for k, *_ in out] == ["heading", "note"]
    assert A[out[0][1][0]:out[0][1][1]].decode() == "Chapitre 2 – […]\nSection 1re – […] »."


def test_short_gap_stays_heading():
    from compiler.frontends.repo_prov import adapter
    t = "CHAPITRE II\n\nDispositions finales\n"
    A = t.encode()
    assert [k for k, *_ in adapter.split_gap(A, (0, len(A)))] == ["heading"]
