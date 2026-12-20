"""A first section fused to a short enacting line (pk-kp 1959-22, 1959-7, 1959-28, 1975-11): the line is split
after the colon (and its dash), so section 1 is a candidate and the numbered run starts at 1."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import adapter


def _split(text):
    return adapter.split_fused(adapter.lines_of(text.encode()))


def test_short_following_ordinance_line_is_split():
    ls = _split("is pleased to make and promulgate the\nfollowing Ordinance:1. (1) This Ordinance may be called the Example Ordinance.\n")
    assert [t for _, _, t in ls][-2:] == ["following Ordinance:", "1. (1) This Ordinance may be called the Example Ordinance."]


def test_enacted_as_follows_with_dashes_is_split():
    ls = _split("It is hereby enacted as follows:--1. This Act may be called the Example Act.\n")
    assert [t for _, _, t in ls] == ["It is hereby enacted as follows:--", "1. This Act may be called the Example Act."]


def test_offsets_stay_exact():
    text = "x\nIt is hereby enacted as follows:\u20141. This Act may be called the Example Act.\n"
    b = text.encode()
    for s, e, t in _split(text):
        assert b[s:e].decode() == t


def test_list_inside_a_section_stays_whole():
    # the new rule needs "the following <instrument>" or "enacted as follows" right before the colon
    for line in ("the following persons shall be members:1. the Chairman",
                 "the following Ordinance shall apply to members:1. the Chairman",
                 "enacted as follows in the schedule:1. the Chairman"):
        assert adapter.FUSED_ONE_LEAD.match(line) is None
        assert [t for _, _, t in _split(line + "\n")] == [line]


def test_fused_first_chapter_heading_is_split():
    ls = _split("to make and promulgate the following Ordinance:CHAPTER - I\nPRELIMINARY\n")
    assert [t for _, _, t in ls][:2] == ["to make and promulgate the following Ordinance:", "CHAPTER - I"]
