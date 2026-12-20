"""B1.7 spot repairs (glc-verify3 spots at b84a2f1): a contents list under PREAMBLE / SECTIONS with no
CONTENTS line, footnotes numbered like sections, and a gazette running head read with OCR variants.
Patterns from held documents (pk-kp facsimiles dd4c24271ce6639d, 8da4ab41d4133cf4, 6c6dedea3aa640c1)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import adapter
from pdffam.test_gate import _build


def _all(node, kind, out=None):
    out = [] if out is None else out
    for c in node.children:
        if c.kind == kind:
            out.append(c)
        _all(c, kind, out)
    return out


def _txt(b, nd):
    s, e = nd.span()
    return b[s:e].decode()


TOC = ("ORDINANCE NO. IX OF 1972.\nTHE VILLAGES PATROL ORDINANCE, 1972.\nAN\nORDINANCE\nPREAMBLE\nSECTIONS\n"
       "1.\nShort title.\n2.\nDefinitions.\n3.\nRecovery of fines.\n"
       "WHEREAS it is expedient to provide for patrol;\nthe Governor is pleased to promulgate the following Ordinance:\n"
       "1.\nShort title. This Ordinance may be called the Patrol Ordinance.\n"
       "2.\nIn this Ordinance, unless the context otherwise requires, words have these meanings.\n"
       "3.\nFines shall be recovered as arrears of land revenue.\n")


def test_contents_under_preamble_sections_without_contents_line():
    root, st = _build(TOC)
    b = TOC.encode()
    ps = _all(root, "provision")
    assert [p.label for p in ps] == ["1.", "2.", "3."]
    assert ps[0].span()[0] > b.index(b"promulgate")                 # the body run, not the contents
    assert "Patrol Ordinance" in _txt(b, ps[0])


def test_contents_line_path_unchanged():
    t = "CONTENTS\nPREAMBLE\nSECTIONS\n1.\nShort title.\n2.\nExtent.\nPREAMBLE\n1.\nThis Act may be called X.\n2.\nIt extends.\n"
    root, st = _build(t)
    ps = _all(root, "provision")
    assert [p.label for p in ps] == ["1.", "2."] and ps[0].span()[0] > t.encode().index(b"Extent.")


FOOT = ["1. This Act may be called the Valuation Act.\n2. In this Act the Code means the Code of Civil Procedure.\n"
        "1. For rules as to valuation of certain classes of suits see the Code.\n"
        "2. This section has been amended in the Punjab by Punjab Act 13 of 1942, s.3.\n",
        "3. Nothing in this Act shall be construed to affect the jurisdiction of any Court with respect to\n"
        "(b)\n1.\n2.\nwith respect to any appeal arising out of any such suit.\n"
        "Sec now s. 115 the Code of Civil Procedure, 1908.\nSub by the Central Laws Ordinance 1960.\n"
        "4. This section extends to the whole of Pakistan.\n"]


def test_footnotes_numbered_like_sections_are_editorial():
    root, st = _build("".join(FOOT), FOOT)
    b = "".join(FOOT).encode()
    ps = _all(root, "provision")
    assert [p.label for p in ps] == ["1.", "2.", "3.", "4."]
    ed = [_txt(b, e) for e in _all(root, "editorial")]
    assert any(e.startswith("1. For rules") for e in ed) and any(e.startswith("2. This section has") for e in ed)
    assert "1." in ed and "2." in ed and any(e.startswith("Sec now") for e in ed) and any(e.startswith("Sub by") for e in ed)
    assert all(e.ext.get("role") == "footnote" for e in _all(root, "editorial"))
    assert "any appeal arising" in _txt(b, ps[2])


def test_enacted_line_starting_like_a_note_stays_text():
    t = ("1. Subject to this Act, the tax is due\nat the end of the year.\n2. For the purposes of this Act words\n"
         "have their ordinary meanings.\n3. This Act comes into force\nat once.\n")
    root, st = _build(t)
    assert [p.label for p in _all(root, "provision")] == ["1.", "2.", "3."] and not _all(root, "editorial")


def test_gazette_running_head_with_ocr_variants_is_furniture():
    body = ["Act text line %d of the provision.\n" % i for i in range(4)]
    pages = ["252 KHYBER PAKHTUNKHWA GOVERNMENT GAZEITE, EXTRAORDINARY, 18th NOVEMBER, 2024.\n" + "".join(body),
             "KHYBER PAKHTUNKHWA GOVERNMENT GAZETIE, EXTRAORDINARY, 1St\" NOVEMBER, 2024. 253\n" + "".join(body)]
    root, st = _build("".join(pages), pages)
    b = "".join(pages).encode()
    fu = [_txt(b, f) for f in _all(root, "furniture")]
    assert sum(1 for f in fu if "EXTRAORDINARY" in f) == 2
