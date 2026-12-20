import pytest
build = pytest.importorskip('compiler.frontends.pdffam.adapter').build


def labels(s):
    b = s.encode()
    root, _ = build(b, [[1, 0, len(b)]])
    def walk(n):
        if n.kind == 'provision':
            yield n.label
        for child in n.children:
            yield from walk(child)
    return list(walk(root))


def test_foreign_section_list():
    assert labels('Section 120. Accountability of officers\nThe officer shall report.\n')
    assert not labels('The Act of 1933Section 119 (Security to be given by officers);\n'
                      'Section 120 (Accountability of officers);\n'
                      'Section 122 (Members of local authorities);\n')


    # labels@4 (cited_rest): a line that is only a label and a bracketed title closed by ; or . is a list
    # item citing a provision, with or without a fused act heading before it.
    assert labels('Section 1 (Title);\nSection 2 (Dates).\n') == []
    assert labels('Section 1 (1) The officer shall report.\nSection 2. Dates\nWords.\n') == ['Section 1', 'Section 2']
    assert labels('The Act of 1900\nSection 4 (Title);\nSection 5 (Two\nlines).\n'
                  'Section 9. Scope.\n') == ['Section 9']
