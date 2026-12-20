"""inventory.stated_sha: an act file naming one of several held PDFs is not a hash failure for the others."""
import hashlib, os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import inventory as I

A, B, C = (hashlib.sha256(x).hexdigest() for x in (b"a", b"b", b"c"))


def test_stated_sha_cases():
    held = {A, B}
    assert I.stated_sha({"source_sha256": A}, A, held) == (True, "match")
    assert I.stated_sha({"source_sha256": A.upper()}, A, held) == (True, "match")
    assert I.stated_sha({"source_sha256": A}, B, held) == (None, "other_file")
    assert I.stated_sha({"source_sha256": C}, A, held) == (False, "mismatch")
    assert I.stated_sha({}, A, held) == (None, "none")
    assert I.stated_sha({"source_files": [{"sha256": B}, {"sha256": A}]}, A, held) == (True, "match")


def test_two_pdfs_one_act_unit():
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "originals")); os.makedirs(os.path.join(d, "acts"))
        for n, b in (("x.pdf", b"%PDF-1 x"), ("y.pdf", b"%PDF-1 y")):
            open(os.path.join(d, "originals", n), "wb").write(b)
        hx = hashlib.sha256(b"%PDF-1 x").hexdigest()
        open(os.path.join(d, "acts", "a.md"), "w").write(
            "---\ntitle: T\nsource_sha256: %s\nsource_files: [{\"path\": \"originals/y.pdf\"}]\n"
            "facsimile_path: originals/x.pdf\n---\nbody\n" % hx)
        open(os.path.join(d, "acts", "b.md"), "w").write(
            "---\ntitle: T\nsource_sha256: %s\noriginal_path: originals/y.pdf\n---\nbody\n" % hx)
        recs, summ = I.unit_records("2:t", d)
        by = {r["path"]: r for r in recs}
        assert by["originals/x.pdf"]["stated_sha_ok"] is True
        assert by["originals/y.pdf"]["stated_sha_ok"] is None
        assert by["originals/y.pdf"]["stated_sha_note"] == "other_file"
        assert summ["stated_sha"]["mismatch"] == 0
