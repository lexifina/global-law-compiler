"""Pre-emit marker screen (coach 1038): no article leaf holds two or more line-initial provision markers
stepping upward unless it is marked parse_partial (ext.markers_inside). Fixtures are shaped on the B1
sample leaves 5cbddcac1b5d @20705 (contents lines with titles), 7554e961f1e8 @158791 (Annexe 1.. alone)
and 85b4d6ea59b1 @67665 (inline headings with the title on the same line)."""
from glcv import keys
from compiler.frontends.un_pdf import adapter
from test_un_pdf import BODY, page, _build, _nodes, _checks_ok


def _leaves(b):
    ns = _nodes(b)
    parents = {n["parent_key"] for n in ns}
    return [n for n in ns if n["kind"] == "provision" and n["node_key"] not in parents]


def _text(b, n):
    blobs = b.blobs
    return b"".join(blobs[h][s:e] for h, s, e, _ in n["segments"])


def _invariant(b):
    for n in _leaves(b):
        segs = [(s, e) for _, s, e, _ in n["segments"]]
        A = b.blobs[n["segments"][0][0]]
        if adapter.collapsed_markers(A, segs):
            assert n["quality"] == "parse_partial" and n["ext"]["markers_inside"] >= 2, n["label_raw"]


def test_screen_counts_stepping_markers_only():
    A = page("Article 2", BODY, "        Article 17.   Reduction of tariffs ....",
             "        Article 20.   Restrictions ......") 
    assert adapter.collapsed_markers(A, [(0, len(A))]) == 2
    # the same number twice (a heading repeated) or a descending pair is no collapse
    B = page("Article 4", BODY, "Article 2 of the Convention applies.", BODY, "Article 1 applies.")
    assert adapter.collapsed_markers(B, [(0, len(B))]) == 0
    # the own heading line is not counted
    C = page("Article 4", BODY, "Article 5. Other", BODY)
    assert adapter.collapsed_markers(C, [(0, len(C))]) == 0


def test_contents_lines_inside_article_marked():
    raw = page("Article 1", BODY) + b"\f" + page("Article 2", BODY,
          "        Article 17.           Reduction of Tariffs and Elimination of Preferences",
          "        Article 20.           General Elimination of Quantitative Restrictions",
          "        Article 26.           Additional Provisions on Subsidies", BODY) + b"\f"
    b, st = _build([("c1", "a/c1.pdf", raw, b"%PDF-c1")])
    _invariant(b)
    _checks_ok(b)


def test_annex_lines_alone_marked_or_split():
    raw = page("Article 1", BODY) + b"\f" + page("Article 2", BODY) + b"\f" + page("Article 3", BODY) + b"\f" + page("Article 4", BODY, "", "Annexe 1", "", BODY,
          "", "Annexe 2", "", BODY, "", "Annexe 3", BODY) + b"\f"
    b, st = _build([("c2", "a/c2.pdf", raw, b"%PDF-c2")])
    assert st[0]["provisions"] >= 4
    _invariant(b)
    _checks_ok(b)


def test_inline_title_headings_marked_or_split():
    raw = page("Article 1", BODY) + b"\f" + page("Article 2", BODY) + b"\f" + page("Article 3", BODY) + b"\f" + page("Article 4", BODY,
          "     Article 5. In this part the term vessel means any ship.", BODY,
          "     Article 6. Each Party shall take the measures necessary.", BODY) + b"\f"
    b, st = _build([("c3", "a/c3.pdf", raw, b"%PDF-c3")])
    assert st[0]["provisions"] >= 4
    _invariant(b)
    _checks_ok(b)


def test_clean_articles_stay_print_derived():
    raw = page("Article 1", BODY, "Article 3 of the Charter applies.") + b"\f" + \
        page("Article 2", BODY) + b"\f"
    b, st = _build([("c4", "a/c4.pdf", raw, b"%PDF-c4")])
    assert [n["quality"] for n in _leaves(b)] == ["print_derived", "print_derived"]
    assert not any("markers_inside" in n["ext"] for n in _leaves(b))
