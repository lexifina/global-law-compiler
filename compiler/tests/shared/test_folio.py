"""FLAG-10364: printed page furniture (form feed + lone folio, gazette mastheads) inside a node's own text."""
from compiler.tests.shared.absorb import folio_line, scan_tree
from compiler.tests.shared.test_absorb import tree


def hits(rows, blob, conf=("high", "root")):
    return [(h.cls, h.lang, h.marker) for h in scan_tree(rows, blob) if h.conf in conf and h.cls == "folio"]


def test_am_ff_lone_numeral_inside_paragraph():
    t = ("Հոդված 1. Առաջին\n1. Տեքստի սկիզբ, որը շարունակվում է\n\f2\nէջի վրա և ավարտվում է.\n"
         "Հոդված 2. Երկրորդ\nՏեքստ.\n")
    rows, blob = tree(t, [("provision", "Հոդված 1", "Հոդված 1", "Հոդված 2", None),
                          ("provision", "Հոդված 2", "Հոդված 2", None, None)])
    assert hits(rows, blob) == [("folio", "any", "FF 2")]


def test_ff_then_numeral_on_next_line():
    t = "Article 1\nText runs\n\f\n12\non the next page.\nArticle 2\nText.\n"
    rows, blob = tree(t, [("provision", "Article 1", "Article 1", "Article 2", None),
                          ("provision", "Article 2", "Article 2", None, None)])
    assert ("folio", "any", "FF 12") in hits(rows, blob)


def test_gr_ff_folio_then_masthead():
    t = "Άρθρο 5\nΚείμενο που συνεχίζεται\n\f3866\nΕΦΗΜΕΡΙΣ ΤΗΣ ΚΥΒΕΡΝΗΣΕΩΣ (ΤΕΥΧΟΣ ΠΡΩΤΟ)\nστην επόμενη σελίδα.\n"
    rows, blob = tree(t, [("provision", "Άρθρο 5", "Άρθρο 5", None, None)])
    assert len(hits(rows, blob)) == 1  # one lead per node, the folio line


def test_th_native_masthead_without_ff():
    t = "มาตรา ๑๕๗ ข้อความ\nต่อไป\nหน้า ๑๒\nเล่ม ๑๓๘ ตอนที่ ๗๖ ก ราชกิจจานุเบกษา ๘ พฤศจิกายน ๒๕๖๔\nข้อความต่อ\n"
    rows, blob = tree(t, [("provision", "มาตรา ๑๕๗", "มาตรา ๑๕๗", None, None)])
    h = hits(rows, blob)
    assert len(h) == 1 and h[0][1] == "th"


def test_negative_lone_numeral_without_ff():
    t = "Article 1\nThe amounts are:\n2\n3\nArticle 2\nText.\n"
    rows, blob = tree(t, [("provision", "Article 1", "Article 1", "Article 2", None),
                          ("provision", "Article 2", "Article 2", None, None)])
    assert hits(rows, blob, ("high", "root", "low")) == []


def test_negative_separate_furniture_node():
    t = "Članak 1\nTekst.\n\f2\nČlanak 2\nTekst.\n"
    rows, blob = tree(t, [("provision", "Članak 1", "Članak 1", "\f2", None),
                          ("furniture", "", "\f2", "Članak 2", None),
                          ("provision", "Članak 2", "Članak 2", None, None)])
    assert hits(rows, blob) == []


def test_negative_quoted_page_reference():
    assert folio_line("see page 2 of the Gazette") is None
    assert folio_line("Seite 2") is None
    assert folio_line("\f", "Die Verordnung gilt") is None
