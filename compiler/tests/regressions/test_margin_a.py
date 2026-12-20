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


def test_amending_side_notes():
    assert 'Regulation 3' in labels('Regulation 3. Approval\nThe rule applies.\n')
    assert 'Regulation 3' not in labels('1. Citation.\n2. Regulation 3 is amended–\n'
        'by inserting the words\nRegulation 3\namended\n“new text”.\n3. Expiry.\n')
