"""The closing formula after an act's last article (BR-SP "Palácio dos Bandeirantes, <date>", AR-B "Dada en
la Sala de Sesiones", "IN WITNESS WHEREOF") and the signatures after it form a signature node, never article
text; stacked trailing headings (CHAPTER then SECTION) each end the article. Found by the shared span
overrun check on the b1-74ca578 sample (337 of 22,192 leaves)."""
from _lp_util import build, text, kind


def test_br_sp_closing_formula():
    a = ("Artigo 7.º - Esta lei complementar entrará em vigor na data de sua publicação.\n"
         "Palácio dos Bandeirantes, 19 de dezembro de 1986.\nFRANCO MONTORO\nRomeu Ricupero\n"
         "Publicada na Assessoria Técnico-Legislativa, aos 19 de dezembro de 1986.\n")
    out = build({"art-0007.md": a.encode()}, 1, unit="s:br-sp")
    p = kind(out, "provision")
    assert len(p) == 1 and "Palácio" not in text(out, p[0])
    s = kind(out, "signature")
    assert len(s) == 1 and text(out, s[0]).startswith("Palácio dos Bandeirantes, 19") and \
        text(out, s[0]).rstrip().endswith("1986.")


def test_ar_b_dada_en_la_sala():
    a = ("ARTÍCULO 21: Comuníquese al Poder Ejecutivo.\n"
         "Dada en la Sala de Sesiones de la Honorable Legislatura de la Provincia de Buenos Aires, "
         "a los veintiséis días del mes de octubre.\nJuan Pérez\nPresidente\n")
    out = build({"art-021.md": a.encode()}, 1, unit="s:ar-b")
    p = kind(out, "provision")
    assert text(out, p[0]).strip() == "ARTÍCULO 21: Comuníquese al Poder Ejecutivo."
    assert len(kind(out, "signature")) == 1


def test_quoted_closing_stays():
    a = ("Artigo 2.º - O artigo 5.º passa a vigorar com a seguinte redação:\n"
         "\"Palácio dos Bandeirantes, sede do Governo, abriga a Secretaria.\"\n")
    out = build({"art-0002.md": a.encode()}, 1, unit="s:br-sp")
    assert not kind(out, "signature")
    assert "Palácio" in text(out, kind(out, "provision")[0])


def test_stacked_trailing_headings():
    a = ("# Article 1\nAim and scope\nBy means of this Decision, the Member States intend to step up "
         "cooperation (Chapter 5).\nCHAPTER 2\nONLINE ACCESS AND FOLLOW-UP REQUESTS\nSECTION 1\nDNA profiles\n")
    b = "# Article 2\nEstablishment of national DNA analysis files\nMember States shall open files.\n"
    out = build({"art-001.md": a.encode(), "art-002.md": b.encode()}, 2, unit="2:eu")
    p = [x for x in kind(out, "provision") if x["ext"]["file"] == "art-001.md"][0]
    assert "CHAPTER 2" not in text(out, p) and text(out, p).rstrip().endswith("(Chapter 5).")
    h = kind(out, "heading", "structural_heading_following")
    assert sorted(text(out, x).split("\n")[0] for x in h) == ["CHAPTER 2", "SECTION 1"]
