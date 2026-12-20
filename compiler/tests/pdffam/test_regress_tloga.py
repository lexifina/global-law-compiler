"""Regressions FLAG-10161..10164 (verifier regressions test_margin_a / test_pdfroles_a), pdffam-labels@4,
with positive controls and near misses."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam.adapter import build


def _root(s):
    b = s.encode()
    return build(b, [[1, 0, len(b)]])[0]


def labels(s):
    def walk(n):
        if n.kind == 'provision':
            yield n.label
        for child in n.children:
            yield from walk(child)
    return list(walk(_root(s)))


def _all(n):
    yield n
    for c in n.children:
        yield from _all(c)


def test_amending_side_notes():                     # FLAG-10161
    assert 'Regulation 3' in labels('Regulation 3. Approval\nThe rule applies.\n')
    assert 'Regulation 3' not in labels('1. Citation.\n2. Regulation 3 is amended–\n'
        'by inserting the words\nRegulation 3\namended\n“new text”.\n3. Expiry.\n')
    assert labels('1. Citation.\n2. Regulation 3 is amended–\nby inserting the words\nRegulation 3\namended\n'
                  '“new text”.\n3. Expiry.\n') == ['1.', '2.', '3.']


def test_side_note_role():
    r = _root('1. Title.\nWords.\n2. Change.\nRule 4\nsubstituted\nText.\n3. Expiry.\n')
    assert labels('1. Title.\nWords.\n2. Change.\nRule 4\nsubstituted\nText.\n3. Expiry.\n') == ['1.', '2.', '3.']
    assert [n.ext.get('role') for n in _all(r) if n.kind == 'note'] == ['side_note']


def test_quoted_label_is_text():
    s = 'Section 1. Short title\nThis Act.\nSection 2. Amendment\nFor section 9 substitute—\n“Section 9. New rule\nWords.”\nSection 3. Commencement\n'
    assert labels(s) == ['Section 1', 'Section 2', 'Section 3']


def test_foreign_section_list():                    # FLAG-10162
    assert labels('Section 120. Accountability of officers\nThe officer shall report.\n')
    assert not labels('The Act of 1933Section 119 (Security to be given by officers);\n'
                      'Section 120 (Accountability of officers);\n'
                      'Section 122 (Members of local authorities);\n')
    assert labels('Section 5 (1) The officer shall report.\n') == ['Section 5']   # subsection, not a title


def test_contents_duplicate():                      # FLAG-10163
    body = '1.\nShort title.\n2. Definition.\n3. Application.\n4. Commencement.\n'
    assert len(labels(body)) == 4
    s = 'CONTENTS\nPREAMBLE\nSECTIONS\n\n' + body + 'PREAMBLE\nBe it enacted.\n' + body
    assert len(labels(s)) == 4
    r = _root(s)
    assert [n.kind for n in _all(r) if n.ext.get('role') == 'contents'] == ['paragraph']
    # no contents heading: the run under a schedule head is kept, as the words of the schedule. Until
    # pdffam-labels@11 this line expected 8 section labels; the verifier's B1.4 count at 9c13ca7 rules that
    # items numbered under a schedule are not sections of the act (test_b1v2.py).
    s2 = body + 'SCHEDULE\n' + body
    assert len(labels(s2)) == 4
    ann, = [n for n in _all(_root(s2)) if n.kind == 'annex']
    assert ann.span() == (len(body), len(s2) - 1)


def test_nested_definition():                       # FLAG-10164
    assert labels('1. Title.\nThis act applies.\n2. Definition.\n3. Application.\n')
    assert not labels('(a) a person is fatally or seriously injured as a result of:\n'
                      '1. being in the aircraft, or\nincluding any attached part, or\n'
                      '2. direct contact with any part of the aircraft, or\nincluding any attached part, or\n'
                      '3. direct exposure to jet blast, except as stated.\n')
    # sections whose body sentence ends with ":" still count when items do not end as list items
    assert labels('1. Short title.\nThis Act may be cited as follows:\n2. Definitions.\nIn this Act:\n3. Commencement.\n') \
        == ['1.', '2.', '3.']


def test_bracket_mark_is_not_title():
    assert labels('Section 5 (1)\nThe officer shall report.\nSection 6 (a)\nWords.\n') == ['Section 5', 'Section 6']


def _hull(n):
    iv = [(s, e) for s, e in ([(l[0], l[1]) for l in n.lines] if n.lines else [])]
    for c in n.children:
        h = _hull(c)
        if h:
            iv.append(h)
    return (min(s for s, _ in iv), max(e for _, e in iv)) if iv else None


def test_contents_after_first_division_no_overlap():   # gen1b s02 C03_sibling_overlap (MV regulations)
    body = '1.\nShort title.\n2. Definition.\n3. Application.\n'
    s = ('Date:\nRegulation No: 2025/R-9\nTitle of the regulation\nIntro line\nChapter 1\nDefinitions\n'
         'CONTENTS\n' + body + 'PREAMBLE\nBe it enacted.\n' + body + 'Chapter 2\nGeneral\n' + body)
    r = _root(s)
    hs = sorted(h for h in (_hull(c) for c in r.children) if h)
    for a, b in zip(hs, hs[1:]):
        assert b[0] >= a[1], (a, b)


def test_contents_with_chapters():                    # gen1b s00 (PK): chapter lines inside the contents list
    toc = 'CHAPTER I\nPRELIMINARY\n1. Short title.\n2. Definitions.\nCHAPTER II\nPOWERS\n3. Powers.\n'
    act = ('CHAPTER I\nPRELIMINARY\n1. Short title.\n(1) This Act may be cited.\n2. Definitions.\nIn this Act.\n'
           'CHAPTER II\nPOWERS\n3. Powers.\nThe Board may act.\n')
    s = 'THE EXAMPLE ACT, 2024\n(ACT NO. IX OF 2024)\nAn Act\nCONTENTS\nPREAMBLE\n' + toc + 'PREAMBLE\nWHEREAS it is expedient.\n' + act
    r = _root(s)
    hs = sorted(h for h in (_hull(c) for c in r.children) if h)
    for a, b in zip(hs, hs[1:]):
        assert b[0] >= a[1], (a, b)
    assert labels(s) == ['1.', '2.', '3.']
    assert len([n for n in _all(r) if n.kind == 'division']) == 2
    assert [n.kind for n in _all(r) if n.ext.get('role') == 'contents'] == ['paragraph']
