"""pdffam-labels@7: sentence ends of other scripts, amending-act references, a contents list two lines per item
before a body run whose first label is fused to the enacting words, repeated running-head divisions, the
label-sequence gate and furniture-only pages. Patterns from held documents (readcheck sample of gen1)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import adapter


def _build(text, pages=None):
    b = text.encode()
    if pages is None:
        return adapter.build(b, [[1, 0, len(b)]])
    pm, off = [], 0
    for k, p in enumerate(pages, 1):
        pm.append([k, off, off + len(p.encode())])
        off += len(p.encode())
    return adapter.build("".join(pages).encode(), pm)


def _labels(node, kind, out=None):
    out = [] if out is None else out
    for c in node.children:
        if c.kind == kind:
            out.append(c.label)
        _labels(c, kind, out)
    return out


def test_armenian_full_stop_ends_item():
    long = "Հայաստանի Հանրապետության կառավարության որոշման մեջ կատարել հետևյալ լրացումները և փոփոխությունները"
    t = ("ՈՐՈՇՈՒՄ\n1. " + long + "։\n2. " + long + "։\n3. " + long + "\nորոշման մեջ կատարել լրացումներ։\n"
         "4. Սույն որոշումն ուժի մեջ է մտնում պաշտոնական հրապարակմանը\nհաջորդող օրվանից:\n")
    root, st = _build(t)
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4."]


def test_principal_act_reference_not_a_label():
    t = ("AN ACT to amend the Act.\nBE IT ENACTED by Parliament as follows:\n"
         "1. Commencement.\nThis Act comes into force on publication.\n"
         "2. Repeal of section 8 of the principal Act.\n"
         "Section 8 of the principal Act is repealed.\n"
         "3. Amendment of section 9 of the principal Act.\n"
         "Section 9 of Act 2 of 2003 is amended by substituting the words.\n")
    root, st = _build(t)
    assert _labels(root, "provision") == ["1.", "2.", "3."]


def test_contents_two_lines_apart_then_fused_body_start():
    items = ["Short title.", "Definitions.", "Prohibition.", "Penalty."]
    toc = "".join("%d.\n%s\n" % (k, s) for k, s in enumerate(items, 1))
    body = ("WHEREAS it is expedient to provide for the matter;\n"
            "Now, therefore, the Governor is pleased to make the following Ordinance:1.\n"
            "(1) This Ordinance may be called the Ordinance.\n")
    for k in range(2, 5):
        body += "%d.\n(1) The rule number %d applies to every holder of land in the area.\n" % (k, k)
    root, st = _build("", ["THE ORDINANCE\nCONTENTS\nPREAMBLE.\nSECTIONS.\n" + toc, body])
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4."]
    # "PREAMBLE." / "SECTIONS." with a full stop are now read as the navigation heading itself (B1.4), so
    # the contents list is navigation before classification rather than a dropped contents run.
    assert st.get("contents_runs") == 1 or st.get("contents_span", (9, 0))[0] <= 1


def test_repeated_running_head_division_is_furniture():
    pages = ["RULES OF THE AIR\nCHAPTER 1\nDEFINITIONS\nArticle 1\nThe words have these meanings.\n",
             "RULES OF THE AIR\nCHAPTER 2\nGENERAL RULES\nArticle 2\nAn aircraft shall be flown with care.\n"]
    for k in range(3, 7):
        pages.append("RULES OF THE AIR\nChapter 2 – General Rules\nArticle %d\nA rule applies here.\n" % k)
    root, st = _build("", pages)
    assert _labels(root, "division") == ["CHAPTER 1", "CHAPTER 2"]
    assert _labels(root, "provision") == ["Article %d" % k for k in range(1, 7)]
    assert not st.get("shallow")


def test_label_sequence_gate_marks_shallow():
    t = "".join("Article %d\nA rule applies here and continues.\n" % n for n in (7, 3, 12, 5, 30, 2, 18))
    root, st = _build(t)
    assert st.get("shallow") and st.get("shallow_reason") == "label_sequence"
    assert _labels(root, "provision") == []


def test_label_sequence_gate_keeps_ordered_and_restarting():
    t = "".join("Article %d\nA rule applies here.\n" % n for n in (1, 2, 3, 4, 1, 2, 3))
    root, st = _build(t)
    assert not st.get("shallow")
    assert len(_labels(root, "provision")) == 7


def test_label_sequence_gate_short_extract_kept():
    root, st = _build("Article 15\nThe rule is amended.\nArticle 16\nThis comes into force.\n")
    assert not st.get("shallow") and _labels(root, "provision") == ["Article 15", "Article 16"]


def test_furniture_only_pages_listed():
    pages = ["Article 1\nA rule.\n12\n", "13\n", "Article 2\nA rule.\n14\n"]
    root, st = _build("", pages)
    assert st.get("thin_pages") == [2]
