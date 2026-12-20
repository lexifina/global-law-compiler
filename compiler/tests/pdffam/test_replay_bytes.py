"""Whole-rendition byte replay (verifier B1.2, b84a2f1: every tree lost the terminal LF).
The tree rebuilt by the harness replay must equal the entire fresh rendition byte for byte: no strip."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
for p in (ROOT, os.path.join(ROOT, "compiler", "tests"), HERE):
    sys.path.insert(0, p)
from glcv.checks import Index, replay_tree
from compiler.frontends.pdffam import extract as X
from pdffam.test_extract import make_pdf
from pdffam.test_adapter import rec, bundle_of, DOC


def whole_replay(pdfs):
    pairs = [(d, rec(d, path="p%d.pdf" % i, act="acts/a%d.md" % i)) for i, d in enumerate(pdfs)]
    b, _ = bundle_of(pairs)
    ix = Index(b)
    out = []
    for tid, t in ix.trees.items():
        root = ix.by_key[t["root_key"]]
        rebuilt, gaps = replay_tree(ix, root)
        for th, got in rebuilt.items():
            out.append((ix.text_bytes(th), got, gaps))
    return out


def test_terminal_lf_kept():
    res = whole_replay([make_pdf(DOC)])
    assert res
    for data, got, gaps in res:
        assert data.endswith(b"\n")
        assert got == data, (len(got), len(data))
        assert gaps == []


def test_rendition_is_the_extracted_text():
    pdf = make_pdf([["Article 1", "Short."], ["Article 2", "End"]])
    x = X.extract(pdf)
    (data, got, _), = whole_replay([pdf])
    assert data == x["text"] and got == x["text"]


def test_crlf_and_unterminated_page_text_normalised_then_replayed():
    # the text layer is normalised (CRLF -> LF, one LF ends each page); replay covers it whole
    assert X.norm_page("Article 1\r\nWords") == "Article 1\nWords\n"
    assert X.norm_page("Article 1\rWords\n\n") == "Article 1\nWords\n"
    res = whole_replay([make_pdf([["Article 1", "Words"]]), make_pdf([["Article 9", "x"], None, ["y"]])])
    assert len(res) == 2
    for data, got, _ in res:
        assert got == data


def test_shallow_tree_whole_replay():
    res = whole_replay([make_pdf([["Some notice", "without numbered parts."], ["More text."]])])
    for data, got, _ in res:
        assert got == data
