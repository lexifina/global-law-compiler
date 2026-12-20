"""pdffam-labels@11 (B1.4 and B1.7 findings of the verifier at 9c13ca7): schedule and appendix heads close the
numbered body; revision footnotes and bare section numbers at a page edge are not page furniture."""
from compiler.frontends.pdffam import adapter
from compiler.frontends.pdffam.labels import PAGE_NO, BARE_NO, ANNEX_HEAD, FOOTNOTE
from pdffam.test_gate import _build, _labels

BODY = ("THE EXAMPLE ORDINANCE, 1960\nAN\nORDINANCE\nto provide for an example.\n"
        "1.\nShort title.---This Ordinance may be called the Example Ordinance.\n"
        "2.\nDefinitions.---In this Ordinance words have their meaning.\n"
        "3.\nPower to make rules.---Government may make rules.\n"
        "4.\nRepeal.---The Example Act, 1950 is hereby repealed.\n")


def _kinds(node, kind, out=None):
    out = [] if out is None else out
    for c in node.children:
        if c.kind == kind:
            out.append(c)
        _kinds(c, kind, out)
    return out


def _furniture(pages):
    b = "".join(pages).encode()
    pm, off = [], 0
    for k, p in enumerate(pages, 1):
        pm.append([k, off, off + len(p.encode())])
        off += len(p.encode())
    lines = adapter.lines_of(b)
    return {lines[i][2] for i in adapter.furniture_lines(lines, pm)}


def test_page_number_forms():
    assert PAGE_NO.match("12") and PAGE_NO.match("- 12 -") and PAGE_NO.match("Page 3 of 9")
    assert not PAGE_NO.match("4-") and BARE_NO.match("4-") and BARE_NO.match("130.")
    assert not FOOTNOTE.match("12 inserted by section 3 of that Act shall apply")


def test_annex_head_forms():
    for t in ("SCHEDULE.", "THE SCHEDULE", "FIRST SCHEDULE.", "SCHEDULE\u2014I", "SCHEDULE \u2013 III", "APPENDIX I"):
        assert ANNEX_HEAD.match(t), t
    for t in ("SCHEDULES.", '"SCHEDULE-1"', "Schedule", "SCHEDULE of rates follows"):
        assert not ANNEX_HEAD.match(t), t


def test_schedule_items_are_not_sections():
    root, st = _build(BODY + "SCHEDULE.\n[See Section 3].\n1.\nThe Court-fees Act, 1870\n2.\nThe Contract Act, 1872\n"
                      "5.\nThe Evidence Act, 1872\n")
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4."]
    ann = _kinds(root, "annex")
    assert [a.label for a in ann] == ["SCHEDULE"] and ann[0] in root.children
    assert ann[0].children[0].kind == "heading" and not ann[0].lines
    assert any(c.kind == "paragraph" for c in ann[0].children)


def test_two_schedules_are_siblings():
    root, st = _build(BODY + "FIRST SCHEDULE.\n1.\nItem one\n2.\nItem two\nSECOND SCHEDULE.\n1.\nOther item\n")
    assert [a.label for a in _kinds(root, "annex")] == ["FIRST SCHEDULE", "SECOND SCHEDULE"]
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4."]


def test_schedule_mentioned_in_text_keeps_the_body_open():
    root, st = _build(BODY.replace("Government may make rules.", "Government may amend the\nSchedule\nby notification.")
                      + "5.\nSavings.---Nothing in this Ordinance affects the Example Act.\n")
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4.", "5."] and not _kinds(root, "annex")


def test_bare_number_at_a_page_edge_is_furniture_only_where_it_counts_pages():
    text = "Words of page %d.\nMore words here.\nAnd more words.\n%d.\n"
    assert not any(BARE_NO.match(t) for t in _furniture([text % (k, 129 + 3 * k) for k in range(1, 6)]))
    f = _furniture([text % (k, 40 + k) for k in range(1, 6)])
    assert {t for t in f if BARE_NO.match(t)} == {"41.", "42.", "43.", "44.", "45."}
    assert "4-" not in _furniture(["Row one\nRow two\nRow three\n4-\n", "Other\nwords\n"])


def test_footnotes_at_page_feet_are_not_furniture():
    pages = ["Section text of page %d goes here.\nIt continues on this line.\nAnd ends here.\n"
             "%d Subs. vide the Example Act No. IV of 2011.\n%d|Page\n" % (k, k + 1, k) for k in range(1, 5)]
    f = _furniture(pages)
    assert not any(FOOTNOTE.match(t) for t in f) and {"1|Page", "2|Page", "3|Page", "4|Page"} <= f
    assert {"12", "- 12 -"} <= _furniture(["First words\nsecond line\nthird line\n12\n", "Other\nwords\nhere\n- 12 -\n"])


def test_footnote_inside_a_paragraph_is_its_child():           # FLAG-10249
    root, st = _build("CHAPTER I\nOrdinary paragraph.\n1. Inserted by Act 2.\nRest of paragraph.\n"
                      + "".join("%d. Short title.\u2014The following rules apply to each person.\nAnother sentence.\n" % i
                                for i in range(1, 4)))
    div, = [n for n in root.children if n.kind == "division"]
    par, = [n for n in div.children if n.kind == "paragraph"]
    assert [c.kind for c in par.children] == ["editorial"] and len(par.lines) == 2
    spans = sorted(c.span() for c in div.children)
    assert all(a[1] <= b[0] for a, b in zip(spans, spans[1:]))


def test_footnote_among_the_opening_words_is_editorial():
    root, st = _build(BODY.replace("to provide for an example.\n", "to provide for an example.\nWHEREAS it is expedient;\n"
                                   "2 Subs. vide the Example Act No. IV of 2011.\nIt is hereby enacted as follows:\n"))
    pre, = [n for n in root.children if n.kind == "preamble"]
    eds = _kinds(pre, "editorial")
    assert len(eds) == 1 and not _kinds(root, "furniture") and _labels(root, "provision") == ["1.", "2.", "3.", "4."]


def test_label_words_in_schedule_rows_do_not_hide_the_numbered_sections():
    # numbered sections, then a schedule whose table rows open with "Section 4 (1) ..." (verifier B1.4, 38577a5d)
    rows = ("SCHEDULE\u2014I\n[See Section 3].\nSection 4 (1) For the words in force the following shall be read.\n"
            "Section 7 For the figure 5 the figure 10 shall be read.\nSection 2 The definition shall be omitted.\n")
    root, st = _build(BODY + rows)
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4."]
    assert len(_kinds(root, "annex")) == 1 and st["annex_rows"] == 3 and not st.get("shallow")


def test_label_words_in_sequence_under_a_schedule_stay_labels():
    # the same layout with rows in sequence from 1 passes the label gate: nothing is reclassified
    rows = ("SCHEDULE\u2014I\nSection 1 The first rule applies.\nSection 2 The second rule applies.\n"
            "Section 3 The third rule applies.\n")
    root, st = _build(BODY + rows)
    assert "annex_rows" not in st


CONTENTS = ("THE EXAMPLE ORDINANCE, 1960\nCONTENTS\nPREAMBLE\nSECTIONS\n1.\nShort title.\n2.\nDefinitions.\n"
            "3.\nPower to make rules.\n4.\nRepeal.\nSCHEDULE\n")


def test_schedule_items_longer_than_the_body_do_not_make_the_body_a_contents_list():
    # verifier B1.4, 63b5d7af and 6908fd7d: contents list, body 1 to 4, then a schedule numbering 1 to 6
    items = "".join("%d.\nItem number %d of the list.\n" % (k, k) for k in range(1, 7))
    root, st = _build(CONTENTS + BODY + "SCHEDULE\n[See Section 3].\n" + items)
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4."]
    assert len(_kinds(root, "annex")) == 1 and st["contents_runs"] == 0 and st["annexes"] == 1


def test_bare_number_with_its_heading_before_a_revision_note_is_a_section():   # pk-kp section 7 (B1.4)
    text = (BODY + "5.\nSavings.---Nothing in this Ordinance affects a pending matter.\n"
            "6.\nIndemnity.---No suit shall lie against any person for anything done.\n"
            "[6A. Delegation of powers.---The Board may delegate its powers, as the case may be.]\n"
            "7.\nPower to make rules.---Government may make rules for this Ordinance.\n\n20\n\n"
            "Inserted vide Khyber Pakhtunkhwa Act No. XLI of 2014\n")
    root, st = _build(text)
    assert "7." in _labels(root, "provision")


def test_bare_note_marker_before_a_revision_note_stays_editorial():
    root, st = _build(BODY + "5.\nInserted vide the Example Act No. IV of 2011.\n")
    assert "5." not in _labels(root, "provision")
