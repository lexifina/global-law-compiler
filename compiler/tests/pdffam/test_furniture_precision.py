"""Page furniture precision (b1v6): what stands at a page edge is furniture only with evidence of a folio
or of a repeated running head; enumerators, table cells, provision openings and years in the body are text.
Synthetic pages modelled on the b1v5 screen (55,512 furniture lines read, 2,187 moved back to text)."""
from compiler.frontends.pdffam import adapter as A

BODY = ["The officer shall record every matter received in the register kept for that purpose under this Act.",
        "A copy of the register shall be open to inspection by any person at the office during working hours.",
        "The Minister may by order published in the Gazette make provision for the fees payable under it.",
        "Every order made under this section shall be laid before the House as soon as may be after it is made.",
        "No person shall be liable to any penalty for an act done in good faith under the authority of this Act.",
        "The register may be kept in electronic form where the Minister so directs by notice in the Gazette."]


WORDS = ["alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel"]


def body(k):
    """Body lines that differ from page to page, as they do in an act."""
    return [t.replace("register", "register of %s" % WORDS[k % 8]) for t in BODY]


def _furn(pages):
    text = "".join("\n".join(p) + "\n" for p in pages)
    b = text.encode()
    pm, off = [], 0
    for k, p in enumerate(pages, 1):
        n = len(("\n".join(p) + "\n").encode())
        pm.append([k, off, off + n])
        off += n
    lines = A.lines_of(b)
    pg = A.page_index(pm)
    return {(pg(lines[i][0]), lines[i][2]) for i in A.furniture_lines(lines, pm)}


def _texts(f):
    return {t for _, t in f}


def test_folios_are_furniture():
    pages = [BODY + [str(k)] for k in range(1, 7)]
    f = _furn(pages)
    assert {(k, str(k)) for k in range(1, 7)} <= f
    pages = [BODY + ["- %d -" % k] for k in range(1, 7)]
    assert {"- %d -" % k for k in range(1, 7)} <= _texts(_furn(pages))
    pages = [BODY + ["Page %d of 6" % k] for k in range(1, 7)]
    assert {"Page %d of 6" % k for k in range(1, 7)} <= _texts(_furn(pages))


def test_year_after_folio_is_text():
    pages = [[str(k)] + BODY for k in range(1, 7)]
    pages[3] = [str(4), "1969"] + BODY
    f = _furn(pages)
    assert (4, "4") in f and "1969" not in _texts(f)


def test_enumerator_and_table_cell_at_page_top_are_text():
    pages = [["(2)"] + BODY for _ in range(6)]
    assert "(2)" not in _texts(_furn(pages))
    pages = [["x"] + BODY + ["x"] for _ in range(6)]
    assert "x" not in _texts(_furn(pages))


def test_provision_opening_after_page_head_is_text():
    pages = [["%d|Page" % k] + body(k) for k in range(1, 7)]
    pages[4] = ["5|Page", "5."] + body(5)
    f = _texts(_furn(pages))
    assert "5|Page" in f and "5." not in f


def test_wrapped_clause_is_text():
    """A wrapped clause on the line under a running head is never paired into a two-line head."""
    assert A.CLAUSE_END.search("product to Government; or") and not A.CLAUSE_END.search("Materia")
    pages = [["NATIONAL LIBRARY ACT"] + body(k) + [str(k)] for k in range(1, 7)]
    pages[2] = ["NATIONAL LIBRARY ACT", "product to Government; or"] + body(3) + ["3"]
    f = _texts(_furn(pages))
    assert "NATIONAL LIBRARY ACT" in f and "product to Government; or" not in f


def test_running_head_is_furniture():
    pages = [["NATIONAL LIBRARY ACT"] + BODY + [str(k)] for k in range(1, 7)]
    f = _texts(_furn(pages))
    assert "NATIONAL LIBRARY ACT" in f


def test_gazette_masthead_and_its_number_are_furniture():
    m = "Legal Supplement Part A to the Gazette, Vol. 65, No. 188\u201417th November, 2026"
    assert A.MASTHEAD.match(m)
    pages = [body(k) for k in range(1, 7)]
    pages[1] = ["2137", m] + body(2)
    f = _texts(_furn(pages))
    assert m in f and "2137" in f


def test_enumerator_forms():
    for t in ("(2)", "(b)", "x", "iv.", "I"):
        assert A.ENUM_CELL.match(t)
    for t in ("5.", "(2)", "16A.", "11-A)"):
        assert A.NUM_OPEN.match(t)


def test_superscript_marker_alone_on_a_line_does_not_raise():
    """FLAG-40235 (glc-tlg): a lone "\u00b9" passes str.isdigit but not int(); it is a note marker, not a folio."""
    for m in ("\u00b9", "\u00b2", "\u2074", "\u2460"):
        pages = [[m] + body(k) + [m] for k in range(1, 4)]
        f = _texts(_furn(pages))
        assert m not in f
    b = "\u00b9\nSection 1. Scope\nText.\nSection 2. Effect\nFinal.\n".encode()
    A.build(b, [[1, 0, len(b)]])
