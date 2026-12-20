"""Extractor tests on synthetic PDFs written by hand (no PDF library needed)."""
import os, sys, zlib
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import extract as X


def make_pdf(pages):
    """pages: list of lists of text lines (None = page with no text). Returns PDF bytes (Helvetica, WinAnsi)."""
    objs = []
    def add(b):
        objs.append(b); return len(objs)
    font = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    kids, pobjs = [], []
    pages_id = 2 + 0  # placeholder, fixed below
    content_ids = []
    for lines in pages:
        if lines:
            ops = ["BT /F1 11 Tf 72 760 Td 14 TL"]
            for l in lines:
                esc = l.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
                ops.append("(%s) Tj T*" % esc)
            ops.append("ET")
            s = "\n".join(ops).encode("cp1252")
        else:
            s = b"0 0 1 rg 72 72 100 100 re f"
        content_ids.append(add(b"<< /Length %d >>\nstream\n" % len(s) + s + b"\nendstream"))
    pages_obj = len(objs) + 1 + len(pages)
    for c in content_ids:
        kids.append(add(b"<< /Type /Page /Parent %d 0 R /MediaBox [0 0 612 792] /Contents %d 0 R "
                        b"/Resources << /Font << /F1 %d 0 R >> >> >>" % (pages_obj, c, font)))
    assert add(b"<< /Type /Pages /Kids [%s] /Count %d >>" % (b" ".join(b"%d 0 R" % k for k in kids), len(kids))) == pages_obj
    cat = add(b"<< /Type /Catalog /Pages %d 0 R >>" % pages_obj)
    out = bytearray(b"%PDF-1.4\n")
    offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += b"%d 0 obj\n" % i + o + b"\nendobj\n"
    x = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    for o in offs:
        out += b"%010d 00000 n \n" % o
    out += b"trailer\n<< /Size %d /Root %d 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, cat, x)
    return bytes(out)


def test_pages_and_map():
    pdf = make_pdf([["LEY 1", "Art\xedculo 1. Objeto."], None, ["Art\xedculo 2. Vigencia."]])
    r = X.extract(pdf)
    assert r["pages"] == 3
    assert r["textless"] == [2]
    t = r["text"]
    assert [p for p, _, _ in r["page_map"]] == [1, 3]
    assert r["page_map"][0][1] == 0 and r["page_map"][-1][2] == len(t)
    for (p, a, z), (q, b, y) in zip(r["page_map"], r["page_map"][1:]):
        assert z == b
    assert "Artículo 2" in t[r["page_map"][1][1]:r["page_map"][1][2]].decode()
    assert t.decode("utf-8") == __import__("unicodedata").normalize("NFC", t.decode("utf-8"))


def test_rebuild_same_hash():
    pdf = make_pdf([["Article 1", "Text."], ["Article 2", "More."]])
    assert X.sha(X.extract(pdf)["text"]) == X.sha(X.extract(pdf)["text"])


def test_all_textless():
    r = X.extract(make_pdf([None, None]))
    assert r["text"] == b"" and r["page_map"] == [] and r["textless"] == [1, 2]


def test_not_pdf():
    try:
        X.extract(b"hello")
    except X.ExtractError:
        return
    assert False


def test_page_of():
    pm = [[1, 0, 10], [3, 10, 25]]
    assert X.page_of(pm, 2, 5) == (1, 1)
    assert X.page_of(pm, 8, 12) == (1, 3)
    assert X.page_of(pm, 10, 10) == (3, 3)
