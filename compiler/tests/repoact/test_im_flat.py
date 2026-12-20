"""Consolidated acts printed as running paragraphs (Isle of Man layout): sections open at number and
title after a sentence end or footnote number, in strict sequence; running heads, endnotes and
out-of-sequence numbers never open a section."""
from compiler.tests.repoact.test_repoact import rec, bundle

HEAD = ("# Dogs Act 1990\n\nReceived Royal Assent:\n\n10 July 1990 Passed:\n\n10 July 1990 Commenced:\n\n"
        "1 April 1992 AN ACT to make fresh provision for duties in respect of dogs.\n\n")
BODY = ("PART I – MICROCHIPPING OF DOGS1 1 Obligation to microchip dogs (1) Every dog owner shall ensure it.\n\n"
        "Section 2 (5) As of the date licences shall be of no effect.3 2 Defences (1) In proceedings it is a defence.\n\n"
        "(2) A certificate shall be sufficient proof.4 3 Duties in respect of databases (1) A keeper shall enter it.\n\n"
        "(2) A fine not exceeding £1000.6 7 4 Power to seize dogs (1) A constable may seize a dog; see section 9 Inspection.\n\n"
        "5 Attempt to collect dogs (1) Where a dog is seized it shall be kept.\n\n"
        "Section 5 (2) The owner shall pay the fee.\n\n"
        "(3) This applies in Part III.8 Section 6 6 Short title This Act may be cited as the Dogs Act 1990.68 "
        "SCHEDULE 1 AMENDMENTS The Acts are amended.\n\n")
ENDN = ("Endnotes ENDNOTES Table of Legislation History Legislation Year\n\n"
        "2 Subs (1) substituted by Dogs (Amendment) Act 2006.\n\n3 Para (b) amended by SD 2019/0123.\n")


def _tree(text):
    b, [(tid, st)] = bundle([(rec("dogs", unit="n:im"), text.encode())])
    data = text.encode()
    rows = []
    for n in b.rows("node"):
        if n["kind"] in ("provision", "annex", "note"):
            s = n["segments"][0]
            rows.append(("/".join(n["ext"]["path"]), data[s[1]:s[2]].decode()))
    return st, rows


def test_sections_in_sequence_from_running_text():
    st, rows = _tree(HEAD + BODY + ENDN)
    secs = [p for p, _ in rows if p.startswith("sec:")]
    assert secs == ["sec:1", "sec:2", "sec:3", "sec:4", "sec:5", "sec:6"]
    body = dict(rows)
    assert body["sec:2"].startswith("2 Defences")
    assert body["sec:4"].startswith("4 Power to seize")
    assert "section 9 Inspection" in body["sec:4"]          # a cross-reference stays in the body
    assert "Section 5 (2)" in body["sec:5"]                  # running head stays in the body, opens nothing
    assert body["sch:1"].startswith("SCHEDULE 1 AMENDMENTS")


def test_endnotes_are_notes_not_sections():
    st, rows = _tree(HEAD + BODY + ENDN)
    paths = [p for p, _ in rows]
    assert paths[-1] == "note:endnotes"
    assert dict(rows)["note:endnotes"].startswith("Endnotes ENDNOTES")
    assert paths.count("sec:2") == 1 and paths.count("sec:3") == 1


def test_running_head_alone_opens_nothing():
    text = HEAD + "1 Title words (1) Text.\n\nSection 2 (5) More text.\n\nSection 3 (1) Yet more text.\n"
    st, rows = _tree(text)
    assert [p for p, _ in rows if p.startswith("sec:")] != ["sec:1", "sec:2", "sec:3"]


def test_out_of_sequence_number_opens_nothing():
    text = HEAD + ("1 Title one (1) Text ends.\n\n2 Title two Text ends. 9 Ninety words here.\n\n"
                   "3 Title three Text ends.\n\n4 Title four Text.\n")
    st, rows = _tree(text)
    assert [p for p, _ in rows if p.startswith("sec:")] == ["sec:1", "sec:2", "sec:3", "sec:4"]


def test_other_layouts_untouched():
    text = "# Some Act\n\nAN ACT to do things.\n\n1 Title one Text ends. 2 Title two Text.\n\n3 Title three.\n"
    st, rows = _tree(text)
    assert not any(p == "sec:2" for p, _ in rows)
