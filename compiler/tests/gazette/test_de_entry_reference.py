"""The entry-into-force notice before a published agreement cites an article on a line of its own; that
line is a reference, not the start of a provision (B1.7 DE teil-2 2003/018-04)."""
from compiler.frontends.gazette.interleaved import anchors


def nums(text):
    return [n for _, _, n in anchors(text)]


NOTICE = ("Bekanntmachung\nDas am 7. Mai 2003 unterzeichnete Abkommen ist nach seinem\nArtikel 6\n"
          "am 7. Mai 2003\nin Kraft getreten; es wird nachstehend veröffentlicht.\nBonn, den 13. Juni 2003\n")
BODY = ("Artikel 1                Artikel 2\nDie Regierung           Die Verwendung\n"
        "Artikel 3\nText drei\nArtikel 6\nDieses Abkommen tritt am Tage seiner Unterzeichnung in Kraft.\n")


def test_notice_reference_is_not_an_anchor():
    got = anchors(NOTICE + BODY)
    assert nums(NOTICE + BODY) == ["1", "2", "3", "6"]
    assert got[0][0] == len(NOTICE)                     # the first provision starts in the body
    six = [o for o, _, n in got if n == "6"][0]
    assert six > len(NOTICE)


def test_other_forms_of_the_notice():
    for before, after in (("gemäß ihrem", "mit Ablauf des 3. Mai"), ("nach ihrem", "in Kraft getreten")):
        t = "Das Protokoll ist " + before + "\nArtikel 9\n" + after + "\n" + BODY
        assert "9" not in nums(t)


def test_genuine_head_between_column_lines_stays():
    # a head on its own line after a column line that does not end in the reference words is kept
    t = "Artikel 1\nText eins bis\nArtikel 2\nam Ende des Jahres\nArtikel 3\nText\n"
    assert nums(t) == ["1", "2", "3"]
