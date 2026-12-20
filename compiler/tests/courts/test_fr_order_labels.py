"""FLAG-40186: numbered items of a French decision's own operative part are order labels, not legislative citations."""
from compiler.frontends.courts.families import fam_fr, jx

def leg(t): return [t[c["start"]:c["end"]] for c in jx.extract(t, fam_fr.FAM)["citations"] if c["type"] == "leg"]

BODY = "Vu l'article 1er bis du code civil.\n"
ORDER = ("Article 1er : Annulation.\nArticle 1er bis : Application de l'article 2 du code civil.\n"
         "Article 1er ter : Renvoi.\nArticle 2 : Notification.")

def test_after_cue():
    for cue in ("DÉCIDE :", "D E C I D E", "ORDONNE :"):
        assert leg(BODY + cue + "\n" + ORDER) == ["article 1er bis du code civil", "article 2 du code civil"]

def test_no_cue_after_last_reasoning_line():
    t = "Vu le code civil ;\nConsidérant que la requête doit être rejetée ;\nArticle 1er : La requête est rejetée.\nArticle 2 : La présente décision sera notifiée."
    assert leg(t) == []

def test_quoted_order_is_legislation():
    t = "DÉCIDE :\nLe code dispose : «\n" + ORDER + "\n»."
    assert len(leg(t)) == 5

def test_single_label_kept_and_line_start_citation_kept():
    got = leg("DÉCIDE :\nArticle 2 du code civil applicable.")
    assert len(got) == 1 and got[0].startswith("Article 2 du code civil")
    assert leg("DÉCIDE :\nArticle 1er : Annulation.") == ["Article 1er"]   # one label is no ordered run

def test_run_must_start_at_one_and_be_ordered():
    t = "DÉCIDE :\nArticle 5 : x.\nArticle 9 : y."
    assert leg(t) == ["Article 5", "Article 9"]

def test_before_cue_untouched():
    t = "Article 1er : texte.\nArticle 2 : texte.\nDÉCIDE :\nArticle 1er : Rejet.\nArticle 2 : Notification."
    assert leg(t) == ["Article 1er", "Article 2"]
