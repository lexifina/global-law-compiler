"""US Federal Register amending notices (synthetic copies shaped like held notices): one '§' section under a PART
line is still a provision; the PART line alone is the division heading and the numbered amending words below it
are an unmarked provision; wrapped cross-references and topic headings are not provision marks."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass, adapter   # noqa: F401

HEAD = ("# Safety Zone; Allegheny River, Pittsburgh, PA\n\nDEPARTMENT OF HOMELAND SECURITY\n\nCoast Guard\n\n"
        "## List of Subjects in 33 CFR Part 165\n\nHarbors, Marine safety.\n\n"
        "For the reasons discussed in the preamble, the Coast Guard amends 33 CFR part 165 as follows:\n\n")
ONE = (HEAD + "## PART 165—REGULATED NAVIGATION AREAS AND LIMITED ACCESS AREAS\n\n"
       "1. The authority citation for part 165 continues to read as follows:\n\n"
       "## Authority:\n\n33 U.S.C. 1231; 50 U.S.C. 191.\n\n"
       "**§ 165.T08-0912**\n\n**Safety Zone; Allegheny River, Pittsburgh, PA.**\n\n"
       "(a) Location. The following area is a safety zone: all waters of the Allegheny River.\n\n"
       "(b) Effective period. This section is effective from 8 p.m. through 10 p.m.\n").encode()
SUB = (HEAD + "## PART 1234—ELECTRONIC RECORDS MANAGEMENT\n\n## Subpart C—Standards for Electronic Records\n\n"
       "1. The authority citation for part 1234 continues to read as follows:\n\n"
       "## Authority:\n\n44 U.S.C. 2904, 3101.\n\n**§ 1234.30**\n\n**[Amended]**\n\n"
       "2. In § 1234.30, remove paragraph (g)(3).\n").encode()


def _txt(A, n):
    return A[n["segments"][0][1]:n["segments"][0][2]].decode()


def _check_part(A, part, first_words, n_prov):
    b, [(tid, st)] = bundle([(rec("us", unit="2:us-fr"), A)])
    nodes = b.rows("node")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert len(prov) == n_prov, [_txt(A, p)[:40] for p in prov]
    heads = [_txt(A, n) for n in nodes if n["kind"] == "heading"]
    assert any(h.startswith(part) for h in heads)
    ph = [h for h in heads if h.startswith(part)][0]
    assert "authority citation" not in ph                      # the amending words are not heading text
    assert any(_txt(A, p).startswith(first_words) for p in prov)
    all_pass(b)
    return prov


def test_one_section_under_part_is_a_provision():
    prov = _check_part(ONE, "## PART 165", "1. The authority citation", 2)
    assert any(_txt(ONE, p).startswith("**§ 165.T08-0912**") for p in prov)


def test_subpart_line_has_its_own_heading():
    _check_part(SUB, "## PART 1234—ELECTRONIC RECORDS MANAGEMENT", "1. The authority citation", 2)
    _check_part(SUB, "## Subpart C", "1. The authority citation", 2)


def test_wrapped_cross_reference_is_not_a_mark():
    t = (HEAD + "The rule changes the exemption under the Act, see\nsection 302. Section 350 of the Act "
         "is not affected by this notice and no further action is taken.\n").encode()
    b, [(tid, st)] = bundle([(rec("us2", unit="2:us-fr"), t)])
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert len(prov) <= 1 and not any(_txt(t, p).startswith("Section 350") for p in prov)
    all_pass(b)


def test_page_cite_is_not_a_paragraph_mark():
    t = ("# Verordnung über die Gebühren\n\nAuf Grund des § 3 des Gesetzes vom 1. Juli 1969 (BGBl. II\n"
         "S. 879), wird verordnet:\n\nDie Gebühr beträgt zehn Euro für jede Bescheinigung.\n").encode()
    b, [(tid, st)] = bundle([(rec("de", unit="2:de-bgbl"), t)])
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert not any(_txt(t, p).startswith("S. 879") for p in prov)
    all_pass(b)


def test_topic_heading_is_not_a_section():
    t = (HEAD.replace("Coast Guard", "Fish and Wildlife Service") +
         "## Section 9 Take\n\nThe Act prohibits take of listed species.\n\n## Critical Habitat\n\n"
         "No critical habitat is designated.\n").encode()
    b, [(tid, st)] = bundle([(rec("us3", unit="2:us-fr"), t)])
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert not any(_txt(t, p).startswith("## Section 9") for p in prov)
    all_pass(b)
