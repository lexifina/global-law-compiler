"""French order labels written with a word or a printed stop (FLAG-40190)."""
from compiler.frontends.p6courts import cites


def leg(text):
    return {text[a:b] for a, b, _, k, _ in cites.find("fr-cass", text) if k == "legislation"}


ORDER = ("Décide :\nArticle premier : Application de l\u2019article 3 du code civil.\n"
         "Article 2 :\nLa présente décision sera publiée au Journal officiel.")


def test_premier():
    assert leg(ORDER) == {"article 3 du code civil"}


def test_printed_stops():
    for first, second in [(".", "."), (" .", " ."), (" :", "-"), (".", " :"), (" \u2013", " \u2013")]:
        text = ORDER.replace("premier :", "premier" + first).replace("2 :", "2" + second)
        assert leg(text) == {"article 3 du code civil"}, (first, second)


def test_variants():
    for cue in ("Décide ;", "Décide :", "D E C I D E"):
        for first, second in [("Article premier :", "Article 2 :"), ("Art. 1er. -", "Art. 2. -")]:
            text = (f"{cue}\n{first} Application de l\u2019article 3 du code civil.\n"
                    f"{second} La présente décision sera publiée.")
            assert leg(text) == {"article 3 du code civil"}, (cue, first)


def test_decimal_stays():
    text = "Décide :\nArticle premier : Renvoi au texte suivant :\nArticle 2.1 du code civil."
    assert leg(text) == {"Article 2.1 du code civil"}


def test_out_of_sequence_stays():
    text = ("Décide :\nArticle 1er : Sont contraires à la Constitution les dispositions suivantes :\n"
            "Article 89 : Par le motif que cette disposition est irrégulière.\nArticle 2 : Publication.")
    got = {a for a, b, _, k, _ in cites.find("fr-cass", text) if k == "legislation"}
    assert got == {text.index("Article 89")}


def test_quoted_word_order_stays():
    text = "Le code dispose : \u00ab\nDécide :\nArticle premier : Champ.\nArticle 2 : Entrée.\n\u00bb."
    got = {a for a, b, _, k, _ in cites.find("fr-cass", text) if k == "legislation"}
    assert text.index("Article 2") in got


def test_no_cue_stays():
    text = "Le texte prévoit :\nArticle premier : Champ.\nArticle 2 : Entrée en vigueur."
    got = {a for a, b, _, k, _ in cites.find("fr-cass", text) if k == "legislation"}
    assert got == {text.index("Article 2")}
