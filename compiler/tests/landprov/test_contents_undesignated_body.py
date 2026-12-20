"""A document held as one file with no provision designation (Nigeria, quality of service business rules 2026:
cover page, document history, TABLE OF CONTENTS, then 160 pages of numbered rules): the text after the contents
line is the body of the instrument. It is never an attached document whose whole remainder is a contents list.
The attached-document rule needs a designated provision before the contents line (test_contents_annex_refs)."""
from _lp_util import build, text, kind

DOC = ("---\ntitle: \"Business Rules\"\nkind: \"regulation\"\n---\n\n"
       "   Quality of Service Business Rules\n(Issued Pursuant to the Regulations)\n\n"
       "                                   1|Page\n\n"
       "                    Document History\nVersion 1   July 2024   First Issuance\n\n"
       "                                   2|Page\n\n\n"
       "TABLE OF CONTENTS\n"
       "PART I – GENERAL.................................................. 3\n"
       "    1. Introduction............................................... 3\n"
       "    2. Definitions................................................ 3\n\n"
       "                                   3|Page\n\n"
       "PART I – GENERAL\n\n1. Introduction\n\nThese Business Rules set the targets that every licensee shall meet.\n\n"
       "2. Definitions\n\nIn these Business Rules a licensee is a person holding a licence.\n")


def test_body_after_contents_is_not_an_attached_document():
    out = build({"rules.md": DOC.encode()}, 1, unit="2:test-ng")
    assert kind(out, "annex") == []
    assert kind(out, "note", "contents_list") == [] or all(
        "every licensee shall meet" not in text(out, n) for n in kind(out, "note", "contents_list"))
    prov = kind(out, "provision")
    assert len(prov) == 1
    t = text(out, prov[0])
    assert "every licensee shall meet" in t and "a licensee is a person holding a licence" in t
