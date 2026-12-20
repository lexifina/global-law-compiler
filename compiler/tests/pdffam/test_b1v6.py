"""ADAPTER b1v6 (V5 B1 on b1v5 a2390ed3, builder screens of the PK revised editions), rebuilt as synthetic text.
- "Rule 2 (3) of" ending a margin-note line cites another code; it does not open a provision (cc8ea22792).
- "[5 * * *]." (an omission line with its full stop) carries the numbered run across the left-out section.
- "Section 87 was amended by ..." and "Section 9 omitted by ..." are notes, not provision labels.
- "It is hereby enacted as follows.1." is split before "1." (4449f1441e).
- "SCHEDULE 4[ * * *]" is a schedule head with an omission marker."""
from compiler.frontends.pdffam import adapter as A
from compiler.frontends.pdffam import labels as L


def _provs(root):
    out = []

    def walk(n):
        if n.kind == "provision":
            out.append(n.label)
        for c in n.children:
            walk(c)
    walk(root)
    return out


def _build(lines):
    b = ("\n".join(lines) + "\n").encode()
    return A.build(b, [[1, 0, len(b)]])


def test_dangling_rule_reference_is_a_citation():
    assert L.act_reference("Rule 2 (3) of", "Rule 2")
    assert L.act_reference("Section 4 under the", "Section 4")
    assert not L.act_reference("Rule 2 Application of this Part", "Rule 2")   # a heading stays a candidate
    assert not L.act_reference("Rule 2", "Rule 2")


def test_omission_line_with_full_stop():
    assert A.OMITTED_SECS.match("[5 * * *].")
    assert A.OMITTED_SECS.match("[9, 10 * * *]")
    assert not A.OMITTED_SECS.match("[5 * * *] of the Act")


def test_numbered_run_over_left_out_section_and_margin_citation():
    sec = lambda k: ["%d." % k, "(1) The officer shall act in the ordinary way under this Ordinance,",
                     "and he shall record the matter in the register kept for it by the Board."]
    lines = ["THE EXAMPLE RELIEF ORDINANCE, 1959", "WHEREAS it is expedient to provide relief."]
    for k in (1, 2, 3, 4):
        lines += sec(k)
    lines += ["[5 * * *].", "6.", "Nothing in Order XXI, Rule 2, sub-rule (3) of the Code shall apply.",
              "of Order XXI,", "Rule 2 (3) of", "the Civil", "Procedure", "Code."]
    for k in (7, 8, 9):
        lines += sec(k)
    root, st = _build(lines)
    p = _provs(root)
    assert p == ["1.", "2.", "3.", "4.", "6.", "7.", "8.", "9."], p


def test_amendment_note_words():
    for t in ("was amended by the Fire and Rescue Services Act 2004", "omitted by Khyber Pakhtunkhwa Act No. XII",
              "substituted vide W. P. Act XVI of 1957."):
        assert A.AMEND_NOTE.match(" " + t), t
    assert not A.AMEND_NOTE.match(" Amendment of the principal Act.")


def test_enacted_as_follows_dot_split():
    t = "It is hereby enacted as follows.1. Short title.- This Act may be called the Example Act."
    out = A.split_fused([(0, len(t.encode()), t)])
    assert [x[2] for x in out][-1].startswith("1. Short title")
    assert out[0][2].endswith("as follows.")
    assert out[0][1] <= out[1][0]


def test_schedule_head_with_omission_marker():
    assert L.ANNEX_HEAD.match("SCHEDULE 4[ * * *]")
    assert L.ANNEX_HEAD.match("SCHEDULE")
