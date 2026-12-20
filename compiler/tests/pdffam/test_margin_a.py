
from compiler.frontends.pdffam.adapter import build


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


def test_role_and_numbered_run():
    b = b'1. Title.\nWords.\n2. Change.\nRegulation 3\namended\nText.\n3. Expiry.\n'
    assert labels(b.decode()) == ['1.', '2.', '3.']
    root, _ = build(b, [[1, 0, len(b)]])
    notes = [n for n in root.children[1].children if n.kind == 'note']
    assert [b[s:e] for n in notes for s, e in [n.span()]] == [b'Regulation 3\namended']
    assert labels('Regulation 3\namended\nScope.\n') == ['Regulation 3']
    assert labels('Regulation 1. Intro.\n1. Item.\n2. Item.\nRegulation 2\namended\n') == [
        'Regulation 1', 'Regulation 2']
