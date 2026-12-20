"""Cross-reference line rule (0.4.4): a heading line is read as the end of the running sentence only when
the line before starts near the margin, is long, ends in a word that leads into a reference, and the
heading line holds only the label and a stop. Cases from the c0bb286 sample review."""
from compiler.frontends.un_pdf import adapter

FR = "Les Parties appliquent les dispositions de la présente convention dans les territoires et aux mesures.\n"


def test_lead_in_sentence_without_reference_word_keeps_the_heading():
    # "Sont convenus des dispositions suivantes" then an indented "Article I. 1. Les locaux ..."
    pv = "          Sont convenus des dispositions suivantes :"
    assert not adapter.continues(pv, "      Article I. 1. Les locaux de la mission sont inviolables.")
    assert not adapter.continues("Sont convenus des dispositions suivantes de", "      Article I. 1. Les locaux")


def test_deep_indented_line_of_a_column_keeps_the_heading():
    pv = " " * 71 + "les différends seront réglés par voie de"
    assert not adapter.continues(pv, " " * 22 + "Article premier")


def test_reference_at_the_end_of_a_sentence_is_still_a_reference():
    pv = "and operate the equipment installed on its territory and provided under"
    assert adapter.continues(pv, "Article 4.")
    assert adapter.continues("conformément aux dispositions prévues par la convention et visées à l'", "Article 4.") is False


def test_plan_keeps_article_after_lead_in_sentence():
    t = ("Sont convenus des dispositions suivantes de\n      Article I. 1. " + FR +
         "      Article II. " + FR + "      Article III. " + FR)
    data = t.encode()
    P = adapter.plan(data, [[1, 0, len(data)]])
    labels = [i[1] for k, a, z, i, r in P if k == "provision"]
    assert labels[:3] == [1, 2, 3]
