"""FLAG-40188/40189/40190/40193: French order labels written as words or with dotted stops; quoted blocks."""
from compiler.frontends.courts.families import fam_fr, jx

def leg(t): return [t[c["start"]:c["end"]] for c in jx.extract(t, fam_fr.FAM)["citations"] if c["type"] == "leg"]

def test_premier_and_1er_runs():
    for first in ("Article premier", "ARTICLE PREMIER", "Article 1er"):
        for cue in ("Décide :", "Décide ;", "DÉCIDE :"):
            t = cue + "\n" + first + " : Rejet.\nArticle 2 : Notification."
            assert leg(t) == [], (first, cue, leg(t))

def test_printed_stops():
    for stop in (" :", ".", ". -", " .", " -", "-"):
        t = "DÉCIDE :\nArticle 1er" + stop + " Rejet.\nArticle 2" + stop + " Notification."
        assert leg(t) == [], (stop, leg(t))

def test_art_dotted():
    t = "DÉCIDE :\nArt. 1er. - Rejet.\nArt. 2. - Notification."
    assert leg(t) == []

def test_quoted_blocks_kept():
    body = "Article 1er : a.\nArticle 2 : b."
    for o, c in (("«", "»"), ("“", "”")):
        t = "DÉCIDE :\nLe texte dispose : " + o + "\n" + body + "\n" + c + "."
        assert len(leg(t)) == 2, (o, leg(t))
    t = 'DÉCIDE :\nLe texte dispose : "\n' + body + '\n".'
    assert len(leg(t)) == 2

def test_run_resumes_after_quote():
    t = ("DÉCIDE :\nArticle 1er : L'article 3 est ainsi rédigé : «\nArticle 1er : x.\nArticle 2 : y.\n».\n"
         "Article 2 : Notification.")
    got = leg(t)
    assert got.count("Article 1er") == 1 and got.count("Article 2") == 1, got

def test_inline_citation_kept():
    t = "DÉCIDE :\nArticle 1er : L'article 3 du code civil s'applique.\nArticle 2 : Notification."
    got = leg(t)
    assert len(got) == 1 and got[0].startswith("article 3 du code civil"), got

def test_stray_straight_quote():
    t = 'Vu la pièce de 12" ;\nDÉCIDE :\nArticle 1er : Rejet.\nArticle 2 : Notification.'
    assert leg(t) == []

def test_dotted_number_not_a_stop():
    # "Article 2.1" is a numbered provision, not an order label with a dot stop
    assert fam_fr.HEAD.search("Article 2.1 du règlement") is None
    assert fam_fr.HEAD.search("Article 2. - Notification") is not None
