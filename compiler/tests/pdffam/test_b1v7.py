"""Common-law PDFs: numbered subsections, enacting words in the preamble, English closing blocks.
Every line stays in exactly one node."""
from compiler.frontends.pdffam import adapter as A


def _tree(body):
    b = (body + "\n").encode()
    root, st = A.build(b, [[1, 0, len(b)]])

    def walk(n):
        yield n
        for child in n.children:
            yield from walk(child)

    end = 0
    for x, y in sorted(p for n in walk(root) for p in n.lines):
        assert end <= x < y and not b[end:x].decode().strip()
        end = y
    assert not b[end:].decode().strip()
    return root, b, list(walk(root))


def _txt(b, n):
    s, e = n.span()
    return b[s:e].decode()


def test_subsections_become_paragraphs():
    root, b, ns = _tree("1. Short title.\n(1) This Act may be cited.\n(2) It extends to the Province.\n"
                        "2. Definitions.\nIn this Act, unless the context otherwise requires.\n"
                        "3. Board.\n(1) There shall be a Board.\nconsisting of members.\n(2) The Board shall meet.")
    provs = [n for n in ns if n.kind == "provision"]
    assert len(provs) == 3
    assert [c.label for c in provs[0].children] == ["(1)", "(2)"]
    assert not provs[1].children
    assert [c.label for c in provs[2].children] == ["(1)", "(2)"]
    assert _txt(b, provs[2].children[0]) == "(1) There shall be a Board.\nconsisting of members."


def test_first_subsection_on_label_line():
    root, b, ns = _tree("1. Short title and commencement.-(1) This Act may be cited.\n(2) It shall come into force.\n"
                        "2. Repeal.\nThe Ordinance is repealed.")
    p = [n for n in ns if n.kind == "provision"][0]
    assert [c.label for c in p.children] == ["(1)", "(2)"]
    assert _txt(b, p.children[0]) == "(1) This Act may be cited."


def test_unordered_markers_left_alone():
    root, b, ns = _tree("1. Amendment.\nIn section 5,\n(3) for the word x, substitute y.\n2. Commencement.\nIt comes into force.")
    assert not [n for n in ns if n.kind == "provision"][0].children


def test_enacting_words_split_from_preamble():
    root, b, ns = _tree("ORDINANCE No. II OF 1980\nAN\nORDINANCE\nto provide for roads\n"
                        "WHEREAS it is expedient to provide for roads;\n"
                        "NOW, THEREFORE, in pursuance of the Proclamation, the Governor is pleased to make\n"
                        "the following Ordinance:-\n1. Short title.\nThis Ordinance may be cited.\n2. Roads.\nRoads are public.")
    ew = [n for n in ns if n.kind == "enacting_words"]
    assert len(ew) == 1 and _txt(b, ew[0]).startswith("NOW, THEREFORE") and _txt(b, ew[0]).endswith("Ordinance:-")


def test_english_closing_block_after_last_provision():
    root, b, ns = _tree("1. Citation.\nThese Regulations may be cited.\n2. Amendment.\nRegulation 3 is amended.\n"
                        "Dated this 1st day of December, 2026.\nC. PRICE\nDirector General")
    sig = [n for n in ns if n.kind == "signature"]
    assert len(sig) == 1 and _txt(b, sig[0]) == "Dated this 1st day of December, 2026.\nC. PRICE\nDirector General"
    last = [n for n in ns if n.kind == "provision"][-1]
    assert "Dated" not in _txt(b, last)


def test_by_order_of_closing():
    root, b, ns = _tree("1. Short title.\nThis Act may be cited.\n2. Amendment.\nSection 20 is amended.\n"
                        "BY ORDER OF MR. SPEAKER\nPROVINCIAL ASSEMBLY\n(A. B.)\nSecretary")
    sig = [n for n in ns if n.kind == "signature"]
    assert len(sig) == 1 and _txt(b, sig[0]).startswith("BY ORDER OF") and _txt(b, sig[0]).endswith("Secretary")


def test_leaf_owns_furniture_it_spans():
    """A page folio inside a signature or enacting block stays a line of that leaf (no children)."""
    root = A.N("root")
    sig = A.N("signature")
    sig.lines = [(0, 10), (20, 30)]
    root.children.append(sig)
    A._insert(root, A.N("furniture"), (12, 15))
    assert not sig.children and (12, 15) in sig.lines
    ew = A.N("enacting_words")
    ew.lines = [(40, 50), (60, 70)]
    root.children.append(ew)
    A._insert(root, A.N("furniture"), (52, 55))
    assert not ew.children and (52, 55) in ew.lines
