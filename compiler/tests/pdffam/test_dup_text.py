"""Two different PDF files whose text layers give identical bytes: each source keeps its own text row
(C01_inventory counts a source with no text row as unregistered); acquisition ext carries the licence
note and the raw retrieval time."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from pdffam.test_adapter import DOC, rec, bundle_of, failed
from pdffam.test_extract import make_pdf
from compiler.frontends.pdffam import adapter


def test_identical_text_from_two_pdfs_each_source_has_text():
    p1 = make_pdf(DOC)
    p2 = p1 + b"\n% second scan of the same print\n"
    assert adapter.sha(p1) != adapter.sha(p2)
    b, st = bundle_of([(p1, rec(p1, path="a/one.pdf")), (p2, rec(p2, path="b/two.pdf", act="acts/law-5b.md"))])
    assert len(b.rows("source")) == 2
    by_src = {}
    for t in b.rows("text"):
        by_src.setdefault(t["source_sha256"], []).append(t["text_sha256"])
    assert set(by_src) == {adapter.sha(p1), adapter.sha(p2)}
    assert by_src[adapter.sha(p1)] == by_src[adapter.sha(p2)]
    assert failed(b) == []


def test_acquisition_ext_licence_note():
    # FLAG-70103: the core acquisition key needs a retrieval time; the inventory supplies the held copy mtime
    # with ext.retrieval_basis = held_copy_mtime when the holding states none (inventory.py).
    p = make_pdf(DOC)
    r = rec(p)
    r.update(licence="not_recorded", ext={"licence_note": "no licence statement found",
                                          "retrieved_at_raw": "2026-12-01", "retrieval_basis": "held_copy_mtime"},
             retrieved_at="2026-12-02T03:04:05Z")
    b, _ = bundle_of([(p, r)])
    a = b.rows("acquisition")[0]
    assert a["licence"] == "not_recorded" and a["ext"]["licence_note"] and a["ext"]["retrieved_at_raw"] == "2026-12-01"
    assert a["retrieved_at"] == "2026-12-02T03:04:05Z" and a["ext"]["retrieval_basis"] == "held_copy_mtime"


def test_no_retrieval_time_fails_closed():
    p = make_pdf(DOC)
    r = rec(p)
    r.update(retrieved_at=None)
    b, st = bundle_of([(p, r)])
    assert b.rows("acquisition") == [] and b.rows("tree") == []
    assert st[0]["tree_id"] is None and "bad_revision" in st[0]["errors"][0]
