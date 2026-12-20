"""Margin headings set apart from their section number (common.margin_captions), from real land acts.

BM: l:bm-hamilton acts/ordinances/2017/br-123-2017 (each caption printed before the next '## Sec. N', so the
previous section ended with it). DM: l:dm-good-hope acts/by-law/2025/5-of-2025 (side notes beside the first
body line, one with its first words detached before the number line); l:dm-marigot acts/by-law/2025/1-of-2025
(caption on its own line after a number line that carries text). NO: l:no-vegarshei acts/disposisjonsplan/
2022/22-1106-2 ('## Vedtak' over the decision's words).
"""
from compiler.frontends.common import margin_captions as MC
from compiler.frontends.landact.adapter import layout
from .test_adapter import all_pass, bundle, rec

BM = """---
title: "Hamilton Sewerage Tax Ordinance 2017"
---

The Corporation of Hamilton, in exercise of the powers conferred by sections 20
and 22A of the Hamilton Sewerage Act 1917 and sections 23 and 38 of the Municipalities
Act 1923, makes the following Ordinance:

Citation

## Sec. 1

1       This Ordinance may be cited as the Hamilton Sewerage Tax Ordinance 2017.

Interpretation

## Sec. 2

2       In this Ordinance, unless the context otherwise requires—

“the Corporation” means the Corporation of Hamilton;
“Treasurer” means the Treasurer for the time being of the Corporation.

Amount of sewerage tax

## Sec. 3

3        Subject to this Ordinance, sewerage tax shall be charged, levied and collected in
respect of every sewerage district valuation unit at an owner's rate in the amount of 20 cents
for every hundred dollars of the annual rental value thereof.

Commencement

## Sec. 4

4   This Ordinance shall come into operation on 1 January 2018.
"""

DM = """---
title: Good Hope Village Council House Rate By-Law, 2025
---

COMMONWEALTH OF DOMINICA
BY-LAW NO. 5 OF 2025.

(Gazetted 17th July , 2025.)

## Section 1.

This By-law may be cited as the-                                  Short title.

GOOD HOPE VILLAGE COUNCIL
HOUSE RATE BY-LAW, 2025.

## Section 2.

The owner or occupier of every dwelling house or                  Rates on houses.

residence shall pay the rate of five dollars ($5.00) per annum in
respect to each room of every such dwelling house or residence.

## Section 3.

The Council may, by notice in writing served on the           Power to order

trees to be cut.
occupier of any land, order such occupier to cut down growing trees.

## Section 4.

The rate specified in section 2 shall be the rate for the year   Aliteration of rate.

2025 and shall remain the annual rate until altered by resolution
of the Village Council and approved by the Minister.

Rates within

## Section 5.

The council shall impose the rates specified in section 2         one mile of limits.

on houses or dwellings within one mile of limits of the village in
accordance with section 18 (xv) of the Village Council Ordinance.
"""

MARIGOT = """---
title: Marigot Village Council House Rate By-Law, 2025
---

COMMONWEALTH OF DOMINICA

## Section 1. The By-Law may be cited as the -

Short title.

MARIGOT VILLAGE COUNCIL
HOUSE RATE BY-LAW, 2025

## Section 2. The owner of every dwelling house or residence shall pay

Rate on houses.

the rate per annum in respect of the number of rooms of every
such dwelling house or resident as specified.

## Section 3. The rate on houses specified in section 2 shall be due and

Payment of rate.
payable between the 15th of January and 15th of March each year.

Alteration of rate.

## Section 4. The rate specified in section 2 shall be the rate for the year

2025 and shall remain the annual rate until altered by resolution of

the Village Council and approved by the Minister.
"""

NO = """---
title: "Små endringer disposisjonsplan D12, Storøy, gnr/bnr 25/1 - delegert vedtak"
language: nb
---

## Vedtak

Etter plan- og bygningsloven vedtas små endringer av disposisjonsplan for Storøy (D12) slik det fremgår av dette vedtaksbrevet.

Denne bestemmelsen endres til:

På hver tomt tillates oppført 2 bygninger.
"""


def _captions(text, unit):
    data = text.encode()
    b, [(_, st)] = bundle([(rec("x", unit=unit), data)])
    nodes = b.rows("node")
    keys = {n["node_key"]: n for n in nodes}
    out = []
    for n in nodes:
        if n["kind"] == "heading" and (n.get("ext") or {}).get("role") == "caption":
            parent = keys[n["parent_key"]]
            words = " | ".join(data[s[1]:s[2]].decode() for s in n["segments"])
            out.append((parent.get("label_raw"), words))
    return b, st, out


def test_detached_caption_moves_to_the_section_it_captions():
    lines, _, _, chunks, _ = layout(BM, "bm")
    secs = [c for c in chunks if c["path"][0].startswith("sec:")]
    assert [lines[c["a"]] for c in secs] == ["Citation", "Interpretation", "Amount of sewerage tax", "Commencement"]
    pre = next(c for c in chunks if c["path"] == ["pre"])
    assert pre["b"] <= secs[0]["a"] and all(p["b"] <= c["a"] for p, c in zip(secs, secs[1:]))
    b, st, caps = _captions(BM, "l:bm-hamilton")
    assert caps == [("Sec. 1", "Citation"), ("Sec. 2", "Interpretation"), ("Sec. 3", "Amount of sewerage tax"),
                    ("Sec. 4", "Commencement")]
    words = BM.encode()
    for n in b.rows("node"):
        if n["kind"] == "provision":
            own = b"".join(words[s[1]:s[2]] for s in n["segments"]).decode()
            assert not own.rstrip().endswith(("Interpretation", "Amount of sewerage tax", "Commencement"))


def test_side_notes_beside_the_first_line_are_the_sections_captions():
    _, st, caps = _captions(DM, "l:dm-good-hope")
    assert st["provisions"] == 5
    assert caps == [("Section 1.", "Short title."), ("Section 2.", "Rates on houses."),
                    ("Section 3.", "Power to order | trees to be cut."), ("Section 4.", "Aliteration of rate."),
                    ("Section 5.", "Rates within | one mile of limits.")]


def test_caption_on_its_own_line_after_a_number_line_with_text():
    _, st, caps = _captions(MARIGOT, "l:dm-marigot")
    assert caps == [("Section 1.", "Short title."), ("Section 2.", "Rate on houses."),
                    ("Section 3.", "Payment of rate."), ("Section 4.", "Alteration of rate.")]


def test_markdown_caption_heading_of_an_unnumbered_provision():
    _, st, caps = _captions(NO, "l:no-vegarshei")
    assert st["provisions"] == 1 and caps == [(None, "## Vedtak")]


def test_one_short_line_is_not_a_series():
    one = BM.replace("Interpretation\n\n", "").replace("Amount of sewerage tax\n\n", "").replace("Commencement\n\n", "")
    _, _, caps = _captions(one, "l:bm-hamilton")
    assert caps == []
    # a closing sentence or a division line is never a caption
    assert not MC.caption_words("PART II") and not MC.caption_words("Made this 1st day of May")
    assert not MC.caption_words("The Minister shall pay.") and MC.caption_words("Short title.", True)
    assert not MC.lead_heading("## 3. Formål") and not MC.lead_heading("## Section 2") and MC.lead_heading("## Vedtak")
    assert MC.side("The rate specified in section 2 shall be the rate for the year   Alteration of rate.")
    assert MC.side("shall be the rate    for the year") is None


def test_series_does_not_touch_sections_without_margin_captions():
    plain = ("ENACTED by the Legislature.\n\n## Section 1.\n\nThis Act may be cited as the Test Act.\n\n"
             "## Section 2.\n\nThe Minister shall pay.\n\nThe Fund shall bear the cost.\n\n"
             "## Section 3.\n\nA final sentence.\n")
    lines, _, _, chunks, _ = layout(plain, "bm")
    assert not any("caption" in c or "margins" in c for c in chunks)
