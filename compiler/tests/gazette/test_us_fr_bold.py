"""US Federal Register documents (synthetic copies shaped like held notices): bold section lines under a Markdown
discussion are provision marks even when the TOC lists the same numbers; the FR Doc line is page furniture and the
issuing lines before it are a signature."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass   # noqa: F401

DISC = ("# Rules of Practice\n\nAGENCY\n\n## SUPPLEMENTARY INFORMATION:\n\n## I. Background\n\n"
        "The Commission proposed changes to its rules of practice and received comments.\n\n"
        "## II. Discussion\n\nSection (d)(1) of the Act states that the agency may adopt rules.\n\n"
        "Section 4 of the order requires an analysis, which is set out below.\n\n")
TOC = ("Sec.\n\n**17.1000**\n\nScope.\n\n**17.1001**\n\nDefinitions.\n\n")
BODY = ("**§ 17.1000**\n\n**Scope.**\n\nThis subpart applies to every filing made after the effective date.\n\n"
        "**§ 17.1001**\n\n**Definitions.**\n\nIn this subpart, filing means any submission to the agency.\n")
LOS = ("## List of Subjects in 17 CFR Part 17\n\nAdministrative practice.\n\n"
       "For the reasons set out in the preamble, the agency amends 17 CFR part 17 as follows:\n\n"
       "## PART 17—RULES OF PRACTICE\n\n")
TAIL1 = ("\nIssued in Renton, Washington, on March 3, 2011.\n\nJohn Smith,\n\nActing Manager, Aircraft Division.\n\n"
         "[FR Doc. 2011-5555 Filed 3-8-11; 8:45 am]\n\nBILLING CODE 4910-13-P\n")
TAIL2 = ("\nFederal Communications Commission.\n\nJane Doe,\n\nSecretary.\n\n"
         "[FR Doc. 2018-1111 Filed 1-8-18; 8:45 am]\n\nBILLING CODE 6712-01-P\n")


def _txt(A, n):
    return A[n["segments"][0][1]:n["segments"][0][2]].decode()


def _tree(t, rid):
    A = t.encode()
    b, [(tid, st)] = bundle([(rec(rid, unit="2:us-fr"), A)])
    return A, b, b.rows("node")


def _bold_in(s):
    return sum(1 for ln in s.splitlines() if ln.startswith("**§ "))


def test_bold_sections_after_toc_are_provisions():
    A, b, nodes = _tree(DISC + LOS + TOC + BODY, "usb1")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert len(prov) >= 2, [_txt(A, p)[:40] for p in prov]
    assert all(_bold_in(_txt(A, p)) <= 1 for p in prov)
    assert sum(1 for p in prov if _txt(A, p).startswith("**§ 17.10")) == 2
    all_pass(b)


def test_bold_sections_under_discussion_without_toc():
    A, b, nodes = _tree(DISC + LOS + BODY, "usb2")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert sum(1 for p in prov if _txt(A, p).startswith("**§ 17.10")) == 2
    assert not any(_txt(A, p).startswith("Section (d)(1)") for p in prov)
    all_pass(b)


def test_issued_in_lines_are_signature_and_fr_doc_is_furniture():
    A, b, nodes = _tree(DISC + LOS + BODY + TAIL1, "usb3")
    sig = [n for n in nodes if n["kind"] == "signature"]
    assert len(sig) == 1 and _txt(A, sig[0]).startswith("Issued in Renton")
    assert "[FR Doc." not in _txt(A, sig[0])
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert not any("[FR Doc." in _txt(A, p) or "Issued in" in _txt(A, p) for p in prov)
    all_pass(b)


def test_lone_agency_line_is_signature():
    A, b, nodes = _tree(DISC + LOS + BODY + TAIL2, "usb4")
    sig = [n for n in nodes if n["kind"] == "signature"]
    assert len(sig) == 1 and _txt(A, sig[0]).startswith("Federal Communications Commission.")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert not any("[FR Doc." in _txt(A, p) for p in prov)
    all_pass(b)
