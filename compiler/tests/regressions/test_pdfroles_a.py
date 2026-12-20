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


def test_contents_duplicate():
    body = '1.\nShort title.\n2. Definition.\n3. Application.\n4. Commencement.\n'
    assert len(labels(body)) == 4
    assert len(labels('CONTENTS\nPREAMBLE\nSECTIONS\n\n'+body+'PREAMBLE\nBe it enacted.\n'+body)) == 4


def test_nested_definition():
    assert labels('1. Title.\nThis act applies.\n2. Definition.\n3. Application.\n')
    assert not labels('(a) a person is fatally or seriously injured as a result of:\n'
                      '1. being in the aircraft, or\nincluding any attached part, or\n'
                      '2. direct contact with any part of the aircraft, or\nincluding any attached part, or\n'
                      '3. direct exposure to jet blast, except as stated.\n')
