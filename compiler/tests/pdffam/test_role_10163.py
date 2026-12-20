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


def test_contents_duplicate():
    body = '1.\nShort title.\n2. Definition.\n3. Application.\n4. Commencement.\n'
    assert len(labels(body)) == 4
    assert len(labels('CONTENTS\nPREAMBLE\nSECTIONS\n\n'+body+'PREAMBLE\nBe it enacted.\n'+body)) == 4


    assert labels('CONTENTS\nSECTIONS\n1.\nShort title.\n2.\nScope.\n') == []
    assert labels('CONTENTS\nSECTIONS\n1.\nShort title.\n2.\nScope.\n'
                  'Be it enacted:\n1.\nTitle.\n2. Scope.') == ['1.', '2.']
