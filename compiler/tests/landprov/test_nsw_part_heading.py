"""A file of an act folder that holds only a Part, Division, Chapter or Subdivision heading line (New South
Wales: pt-001.md = "# Part 1 Preliminary") is a heading node, never a provision; the stated body count is
lowered by the number of such files. Decided by content (one heading line), never by length."""
from _lp_util import build, text, kind

FILES = {"long-title.md": b"An Act to provide for the making of orders.\n",
         "pt-001.md": b"# Part 1 Preliminary\n",
         "sec-001.md": b"1 Name of Act\nThis Act is the Test Act 2016.\n",
         "sec-002.md": b"2 Commencement\nThis Act commences on the date of assent.\n",
         "pt-002.md": b"# Part 2 Orders\n",
         "sec-003.md": b"3 Orders\nA court may make an order.\n",
         "pt-003.md": b"Part 3 Miscellaneous\n\n",
         "sec-004.md": b"4 Regulations\nThe Governor may make regulations.\n",
         "sch-001.md": b"# Schedule 1 Savings\n",
         "sch-001-pt-001.md": b"# Part 1 General\n"}


def test_heading_only_files_are_headings():
    out = build(FILES, 10, stated_pre=3)     # the plan holds out long-title and the two sch-* files
    prov = kind(out, "provision")
    assert [p["ext"]["file"] for p in prov] == ["sec-001.md", "sec-002.md", "sec-003.md", "sec-004.md"]
    heads = kind(out, "heading", "structural_heading")
    assert [(h["ext"]["file"], text(out, h)) for h in heads] == [
        ("pt-001.md", "# Part 1 Preliminary"), ("pt-002.md", "# Part 2 Orders"), ("pt-003.md", "Part 3 Miscellaneous")]
    assert out["_stats"]["heading_files"] == 3
    assert out["index_act"][0]["provisions"] == 4            # 10 stated, 3 held out by name, 3 heading files


def test_a_part_file_with_text_stays_a_provision():
    files = dict(FILES, **{"pt-002.md": b"# Part 2 Orders\nThis Part applies to all orders.\n"})
    out = build(files, 10, stated_pre=3)
    assert "pt-002.md" in [p["ext"]["file"] for p in kind(out, "provision")]
    assert out["_stats"]["heading_files"] == 2


def test_a_short_section_is_not_a_heading():
    files = {"sec-001.md": b"1 Repealed\n", "sec-002.md": b"2 Part payments\nPart 4 applies.\n",
             "sec-003.md": b"Part payments are allowed.\n"}
    out = build(files, 3)
    assert len(kind(out, "provision")) == 3 and not kind(out, "heading", "structural_heading")
