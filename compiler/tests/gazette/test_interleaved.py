"""Anchor finder for interleaved two-column text layers (synthetic lines shaped like the held BGBl text layers)."""
from compiler.frontends.gazette.interleaved import anchors


def nums(text, j=0):
    return [(sym, num) for _, sym, num in anchors(text, start_line=j)]


def test_running_numbers_one_per_provision():
    t = ("Inhalt\n§ 1   Zweck\n§ 2   Begriffe\n§ 1                      Abschnitt 2\nDieses Gesetz regelt\n"
         "§ 2                      § 3\nIm Sinne dieses           Die Behoerde\n")
    got = nums(t)
    assert [n for _, n in got] == ["1", "2", "3"]


def test_symbol_by_running_order_not_quotation():
    # the articles run 1, 2, 3; a section sign quoted inside the amending text (§ 40) is not an anchor
    t = ("Artikel 1\nAenderung\nIn § 40 wird folgender Satz angefuegt:\nArtikel 2\nText\nArtikel 3\n"
         "Inkrafttreten\n")
    got = nums(t)
    assert got and {s for s, _ in got} == {"Artikel"} and [n for _, n in got] == ["1", "2", "3"]


def test_digit_before_cell_does_not_merge():
    # a page figure '8' separated by three spaces stays its own cell: '§ 4' is still read
    t = "§ 1\nText eins\n§ 2\nText zwei\n8   § 3\nText drei\n§ 4\nText vier\n"
    assert [n for _, n in nums(t)] == ["1", "2", "3", "4"]


def test_fewer_than_two_anchors():
    assert len(anchors("Artikel 1\nDieses Gesetz tritt in Kraft.\n")) < 2
