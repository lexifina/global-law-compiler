"""A gazette issue folder holds several instruments, each with its own article files (art-015.md of an
ILO convention next to art-013.md of the tax regulations). An article line inside art-013.md that
continues its numbers opens a provision of art-013.md even though another file of the folder holds that
designation; a prose reference to it ("第十五条规定的") never does, and an article whose first line is the
same as the owning file's first line stays in that file."""
from _lp_util import build, text, kind

A13 = ("第十三条　纳税人应当按期申报。\n“第十四祭　（OCR）扣缴义务人应当代扣。\n"
       "第十五条　税务机关应当审核。\n第十六条　纳税人依照第十五条规定的期限缴纳。\n"
       "第十七条　逾期的，加收滞纳金。\n第十八条　本条例由财政部解释。\n")
OTHER = {"art-015.md": "第十五条  国际劳工局理事会召集的大会。\n".encode(),
         "art-016.md": "第十六条  本公约应当批准。\n".encode(),
         "art-017.md": "第十七条  本公约生效。\n".encode()}


def provs(out):
    return [(p["ext"].get("file"), text(out, p).split("\u3000")[0].split(" ")[0]) for p in kind(out, "provision")]


def test_owned_designations_continue_sequence():
    files = dict(OTHER, **{"art-013.md": A13.encode()})
    out = build(files, 9, unit="2:cn-test")
    got = provs(out)
    mine = [t for f, t in got if f == "art-013.md"]
    assert mine == ["第十三条", "第十五条", "第十六条", "第十七条", "第十八条"], got
    assert sum(1 for f, _ in got if f != "art-013.md") == 3
    # the reference inside 第十六条 stays in its text
    p16 = [p for p in kind(out, "provision") if text(out, p).startswith("第十六条　")][0]
    assert "第十五条规定的期限" in text(out, p16)


def test_prose_reference_line_is_not_a_cut():
    a = "第十三条　纳税人应当按期申报。\n第十四条规定的期限，适用本条。\n"
    out = build({"art-013.md": a.encode(), "art-014.md": "第十四条　其他。\n".encode()}, 2, unit="2:cn-test")
    assert len(kind(out, "provision")) == 2


def test_same_first_line_as_owner_is_not_a_cut():
    a = "第十三条　纳税人应当按期申报。\n第十四条　其他。\n"
    out = build({"art-013.md": a.encode(), "art-014.md": "第十四条　其他。\n".encode()}, 2, unit="2:cn-test")
    assert len(kind(out, "provision")) == 2
