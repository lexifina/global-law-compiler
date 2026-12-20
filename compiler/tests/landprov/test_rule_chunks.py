"""Trailing headings in whole-instrument rule chunks, not just article files."""
from _lp_util import build, kind, text


def test_rule_chunks_release_the_following_division_and_caption():
    # EU rules of procedure: the engine splits on Rule, not Chapter.
    rule = 'Rule 2 - Procedure\n1. The committee shall adopt a plan.'
    chapter = 'CHAPTER 2\nMEMBERS OF THE COMMITTEE'
    nxt = 'Rule 3 - Status\nMembership shall be recorded.'
    title = 'TITLE II\nPROCEDURES'
    later = 'CHAPTER 1\nFORWARDING AND PUBLICATION'
    last = 'Rule 4 - Review\nThe plan shall be revised.'
    out = build({'text.md': '\n'.join((rule, chapter, nxt, title, later, last)).encode()}, 3, unit='2:eu')
    assert [text(out, p) for p in kind(out, 'provision')] == [rule, nxt, last]
    heads = kind(out, 'heading', 'structural_heading_following')
    assert [text(out, h) for h in heads] == [chapter, title, later]
    assert all(h['parent_key'] == kind(out, 'provision')[0]['parent_key'] for h in heads)


def test_rule_chunk_keeps_cross_reference_and_quoted_text():
    a = 'Rule 1\nFor the purpose of\nChapter 2 of this Regulation.'
    b = 'Rule 2\nInsert the following:\n“New title\nCHAPTER 1\nGENERAL RULES”'
    c = 'Rule 3\nThis rule applies.'
    out = build({'text.md': '\n'.join((a, b, c)).encode()}, 3, unit='2:eu')
    assert [text(out, p) for p in kind(out, 'provision')] == [a, b, c]
    assert not kind(out, 'heading', 'structural_heading_following')
