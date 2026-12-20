"""Numbered sections with no label word (pdffam-labels@3): positive controls and near misses."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam.labels import numbered, numbered_runs
from compiler.frontends.pdffam import adapter


def _build(text):
    b = text.encode()
    return adapter.build(b, [[1, 0, len(b)]])


def _provs(node, out=None):
    out = [] if out is None else out
    for c in node.children:
        if c.kind == "provision":
            out.append(c.label)
        _provs(c, out)
    return out


def test_numbered_forms():
    assert numbered("1.") == ("1.", 1)
    assert numbered("12. The scheme is confirmed.") == ("12.", 12)
    assert numbered("3.\u2014Interpretation") == ("3.", 3)
    assert numbered("\u202b\u202a .7\u202c\u202c") == (".7", 7)          # right-to-left text layer


def test_numbered_near_misses():
    for s in ("1)", "(1)", "1.1 Scope", "2014.", "1", "12", "1. Short title ........ 3",
              "a. item", "1,000 rupees", "1.5 per cent", "\u202b\u202a .1\u202c name \u202a1 .........\u202c"):
        assert numbered(s) is None, s


def test_runs():
    assert numbered_runs([(0, 1), (5, 2), (9, 3)]) == {0, 5, 9}
    assert numbered_runs([(0, 1)]) == set()                      # a lone "1." is not a section run
    assert numbered_runs([(0, 1), (5, 3), (7, 2)]) == {0, 7}     # out-of-step number skipped
    assert numbered_runs([(0, 1), (1, 2), (2, 3)]) == set()      # one-line items: a contents list
    assert numbered_runs([(0, 1), (4, 2), (20, 1), (24, 2)]) == {0, 4, 20, 24}   # restart at 1


def test_kp_layout():
    t = ("NOTIFICATION\nthe following rules, namely:\nCHAPTER 1\nGENERAL PROVISIONS\n1.\n"
         "Short title and commencement.-- (1)\nThese rules may be called the Rules.\n(2)\nThese come into force.\n"
         "2.\nDefinitions.-- (1)\nIn these rules,\n1\n(a)\n\u201cAct\u201d means the Act;\n3.\nApplication.--\nThey apply.\n")
    root, st = _build(t)
    assert _provs(root) == ["1.", "2.", "3."]
    assert st["numbered"] == 3
    d = [c for c in root.children if c.kind == "division"]
    assert len(d) == 1 and [c.label for c in d[0].children if c.kind == "provision"] == ["1.", "2.", "3."]


def test_old_uk_inline():
    t = ("An Act to confirm a Scheme.\n[23rd May 1898.]\nBe it enacted as follows:\n"
         "1. The amended scheme is confirmed.\n2. This Act may be cited as the Act.\n")
    root, _ = _build(t)
    assert _provs(root) == ["1.", "2."]


def test_word_labels_take_precedence():
    t = "Article 1\nScope.\n1. A list item.\n2. Another item.\nArticle 2\nEntry.\n"
    root, st = _build(t)
    assert _provs(root) == ["Article 1", "Article 2"] and not st.get("numbered")


def test_list_items_not_sections():
    t = "ORDER\nI order:\n1) that the form be approved;\n2) that it be published.\nMinister\n"
    root, st = _build(t)
    assert _provs(root) == [] and st.get("shallow")


def test_wrapped_body_number_not_label():
    t = ("The amount shall be paid within the period stated in the notice, being not less than\n1. day\n"
         "and further the authority may extend it by a period stated in the regulation made under\n2. above\n")
    root, st = _build(t)
    assert _provs(root) == []
