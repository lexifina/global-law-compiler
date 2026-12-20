"""Tests for the path-blind provision count of English session-law folders (us_blind.py, F2A landing family).
The reader sees only each file's bytes; names are returned for the reconciliation report only."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import us_blind

LONG = ("That the Secretary of the Treasury is hereby authorized and directed to pay out of any money in the "
        "Treasury not otherwise appropriated the sum of five hundred dollars to the person named in this Act.")


def cls(t):
    return us_blind.classify(t)[:2]


def test_card_heading_only():
    assert cls("## TREASURY DEPARTMENT\n\n## OFFICE OF THE SECRETARY\n") == ("card", 0)
    assert cls("") == ("card", 0)


def test_history():
    assert cls("## LEGISLATIVE HISTORY--H.R. 1234:\n\nHOUSE REPORTS: No. 101-1 (Comm. on Ways and Means).") == ("history", 0)


def test_front_caption_only():
    t = ("An Act\n\nTo provide for the relief of John Doe.\n\n"
         "Be it enacted by the Senate and House of Representatives of the United States of America in Congress assembled,")
    assert cls(t) == ("front", 0)


def test_whole_caption_with_operative():
    t = ("An Act\n\nFor the relief of John Doe.\n\nBe it enacted by the Senate and House of Representatives of the "
         "United States of America in Congress assembled,\n\n" + LONG)
    assert cls(t) == ("whole", 1)


def test_bill_number_caption():
    t = "[H. R. 1]\n\nAn Act\n\nTo amend title 5.\n\nSEC. 1. SHORT TITLE.\n\nThis Act may be cited as the Test Act.\n\nSEC. 2. AMENDMENT.\n\n" + LONG
    c, n, secs = us_blind.classify(t)
    assert (c, n, secs) == ("whole", 2, [1, 2])


def test_body_section_count_distinct():
    t = "SEC. 3. FINDINGS.\n\n" + LONG + "\n\nSEC. 4. PURPOSE.\n\n" + LONG + "\n\nSEC. 3. FINDINGS.\n\n" + LONG
    assert cls(t) == ("body", 2)


def test_body_without_sections_is_one():
    assert cls(LONG) == ("body", 1)


def test_leadin_is_not_operative_front():
    t = ("An Act\n\nMaking appropriations.\n\nBe it enacted by the Senate and House of Representatives of the United "
         "States of America in Congress assembled, That the following sums are appropriated, namely:")
    assert us_blind.classify(t)[0] in ("front", "whole")


def test_name_blind_same_bytes_same_count():
    a = {"pre.md": LONG.encode(), "heading-00001.md": b"## TITLE I\n"}
    b = {"zz-unrelated.md": LONG.encode(), "x.md": b"## TITLE I\n"}
    ra, rb = us_blind.act_count(a), us_blind.act_count(b)
    assert ra[0] == rb[0] == 1
    assert sorted(r[:2] for r in ra[1]) == sorted(r[:2] for r in rb[1])


def test_metadata_names_skipped():
    files = {"index.txt": LONG.encode(), "meta.json": b"{}", "title.md": LONG.encode(), "text.md": LONG.encode()}
    n, rows = us_blind.act_count(files)
    assert n == 1 and [r[3] for r in rows] == ["text.md"]
