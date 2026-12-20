"""pdffam: a lone number at a page tip without a folio run is no page number inside a table or quoted block (a
neighbour without letters or of at most three characters; V3 02:08Z, AM decision 47322: operative table cells)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pdffam.test_b1v2 import _furniture   # noqa: E402


def test_table_cells_at_page_tips_are_not_page_numbers():
    # the cells of 47322: "1,2" / "47", "«" / "39", "2" / "3.2", "2" / "»,"
    pages = ["Row text of page 1.\nMore words of the row.\n1,2\n", "47\nRow text of page 2.\nMore words.\n«\n",
             "39\nRow text of page 2.\nMore words.\n",
             "Row text of page 3.\nMore words of the row.\n2\n3.2\n", "Row text of page 4.\nMore words.\n2\n»,\n"]
    assert not any(t.strip().isdecimal() for t in _furniture(pages))


def test_tip_number_beside_words_stays_a_page_number():
    # a short document without a folio run: "3" and "4" at the page feet, words around them
    pages = ["Words of page %d.\nMore words here.\n%d\n" % (k, k + 2) for k in (1, 2)]
    assert {"3", "4"} <= _furniture(pages)
