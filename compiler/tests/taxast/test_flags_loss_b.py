"""Regressions for the "loses information" flags FLAG-2, FLAG-5, FLAG-6 and FLAG-9."""
import unittest
import hashlib

from compiler.frontends.taxast import importer, spans
from compiler.tests.taxast.test_flags import doc_of, nd, rt


def tax(r, i):
    return next(n["ext"]["tax"] for n in r["nodes"][1:] if n["ext"]["tax"]["id"] == i)


def laid(parts):
    """Source bytes and (start, end) of each part, joined by one space."""
    src, out = b"", []
    for p in parts:
        if src:
            src += b" "
        out.append(dict(start=len(src), end=len(src) + len(p.encode())))
        src += p.encode()
    return src, out


# ---- FLAG-2: a sequence nested as a chain ----

def test_flag2_chained_subsections_withheld():
    # UK s24A shape: (2), (3), (4) each given the previous subsection as parent
    texts = ["24A Limit.", "(1) Relief is limited.", "(2) The limit is determined as follows.",
             "(3) Third.", "(4) Fourth."]
    src, sp = laid(texts)
    ids = ["A", "A/1", "A/1/2", "A/1/2/3", "A/1/2/3/4"]
    nodes = [nd("A", texts[0], sp[0], num="24A")]
    for k in range(1, 5):
        nodes.append(nd(ids[k], texts[k], sp[k], parent=ids[k - 1], kind="subsection", num=str(k)))
    r = rt(doc_of(nodes, src), src)
    for i in ids[2:]:
        assert (i, "address_withheld") in r["faults"]
        assert tax(r, i)["id"] == i
    assert ("A/1", "address_withheld") not in r["faults"]
    assert not r["tree"]["counters"]["eligible"]


def test_flag2_sibling_of_ancestor():
    # (b) placed under (a)(i) although it follows (a): the chain passes a different kind
    texts = ["13 Scope.", "(a) first,", "(i) inner,", "(b) second."]
    src, sp = laid(texts)
    r = rt(doc_of([nd("S", texts[0], sp[0], kind="subsection", num="13"),
                   nd("S/a", texts[1], sp[1], parent="S", kind="item", num="a"),
                   nd("S/a/i", texts[2], sp[2], parent="S/a", kind="sentence", num="i"),
                   nd("S/a/i/b", texts[3], sp[3], parent="S/a/i", kind="item", num="b")],
                  src), src)
    t = tax(r, "S/a/i/b")
    assert t["address_withheld"] == "sibling_of_ancestor" and t["sibling_of"] == "S/a"
    assert ("S/a/i/b", "address_withheld") in r["faults"]


def test_flag2_own_run_is_not_a_chain():
    # MT 56(1)(a)(i)(a),(b) shape: (b) follows its own sibling (a) under (i); the item (a)
    # two levels up is not its predecessor
    texts = ["56 Rates.", "(a) first,", "(i) inner,", "(a) one,", "(b) two."]
    src, sp = laid(texts)
    r = rt(doc_of([nd("M", texts[0], sp[0], kind="subsection", num="56"),
                   nd("M/a", texts[1], sp[1], parent="M", kind="item", num="a"),
                   nd("M/a/i", texts[2], sp[2], parent="M/a", kind="sentence", num="i"),
                   nd("M/a/i/a", texts[3], sp[3], parent="M/a/i", kind="item", num="a"),
                   nd("M/a/i/b", texts[4], sp[4], parent="M/a/i", kind="item", num="b")],
                  src), src)
    for i in ("M/a/i/a", "M/a/i/b"):
        assert "address_withheld" not in tax(r, i)
        assert (i, "address_withheld") not in r["faults"]


def test_flag2_chained_ids_with_right_parents_is_a_note():
    texts = ["24A Limit.", "(1) One.", "(2) Two."]
    src, sp = laid(texts)
    r = rt(doc_of([nd("A", texts[0], sp[0], num="24A"),
                   nd("A/1", texts[1], sp[1], parent="A", kind="subsection", num="1"),
                   nd("A/1/2", texts[2], sp[2], parent="A", kind="subsection", num="2")], src), src)
    t = tax(r, "A/1/2")
    assert t["id"] == "A/1/2" and {"id_form": "through_sibling"} in t["notes"]
    assert "address_withheld" not in t and not r["faults"]
    assert r["nodes"][3]["path"] == (1, 2)


def test_flag2_controls():
    texts = ["13 Scope.", "(a) first,", "(i) inner,", "(ii) more,", "(b) second."]
    src, sp = laid(texts)
    r = rt(doc_of([nd("S", texts[0], sp[0], kind="subsection", num="13"),
                   nd("S/a", texts[1], sp[1], parent="S", kind="item", num="a"),
                   nd("S/a/i", texts[2], sp[2], parent="S/a", kind="sentence", num="i"),
                   nd("S/a/ii", texts[3], sp[3], parent="S/a", kind="sentence", num="ii"),
                   nd("S/b", texts[4], sp[4], parent="S", kind="item", num="b")], src), src)
    assert not r["faults"]
    assert all("notes" not in n["ext"]["tax"] for n in r["nodes"][1:])


# ---- FLAG-5: units of the sequence printed inside a node with no node of their own ----

def test_flag5_repealed_section_inside_previous():
    texts = ["24. Wages are taxed. 25. [Section 25 Repealed by No. 82 of 2009, s. 14, "
             "Applied:01 Jul 2009] . . .", "26. Place where wages are payable."]
    src, sp = laid(texts)
    r = rt(doc_of([nd("T/24", texts[0], sp[0], num="24"), nd("T/26", texts[1], sp[1], num="26")],
                  src), src)
    t = tax(r, "T/24")
    assert ("T/24", "embedded_units") in r["faults"]
    assert {e["num"] for e in t["embedded_units"]} == {"25"}
    assert {e["how"] for e in t["embedded_units"]} == {"numbered", "repeal_marker"}
    assert not r["tree"]["counters"]["eligible"]


def test_flag5_repeal_marker_alone():
    texts = ["5. Rate. [Section 5A Repealed by No. 3 of 2001]", "6. Returns."]
    src, sp = laid(texts)
    r = rt(doc_of([nd("L/5", texts[0], sp[0], num="5"), nd("L/6", texts[1], sp[1], num="6")],
                  src), src)
    assert [e["num"] for e in tax(r, "L/5")["embedded_units"]] == ["5A"]


def test_flag5_controls():
    # numbered paragraphs inside a section, a reference "section 3.", and a node that exists
    texts = ["2. Definitions. 1. a means b. 2. c means d. 3. e means f.",
             "3. Scope, as in section 4. Under the Act.", "5. Next. [Section 6 Repealed by No. 1]",
             "6. Repealed."]
    src, sp = laid(texts)
    r = rt(doc_of([nd("D/2", texts[0], sp[0], num="2"), nd("D/3", texts[1], sp[1], num="3"),
                   nd("D/5", texts[2], sp[2], num="5"), nd("D/6", texts[3], sp[3], num="6")],
                  src), src)
    assert not [f for f in r["faults"] if f[1] == "embedded_units"]


# ---- FLAG-6: a payload cut inside a word at the cap is never exact ----

def test_flag6_cut_inside_word():
    text = ("w " * importer.CAP)[:importer.CAP - 2] + "na"  # "nach" cut after "na"
    assert len(text) == importer.CAP
    src = (text + "ch Abs. 2 gilt.").encode()
    r = rt(doc_of([nd("C/155", text, dict(start=0, end=len(src)))], src), src)
    assert ("C/155", "capped_payload") in r["faults"]
    assert r["tree"]["counters"]["cap"] >= 1 and not r["tree"]["counters"]["eligible"]


def test_flag6_complete_at_cap_control():
    text = ("w " * importer.CAP)[:importer.CAP - 1] + "z"
    src = text.encode()
    r = rt(doc_of([nd("C/1", text, dict(start=0, end=len(src)))], src), src)
    assert not r["faults"]


# ---- FLAG-9: a nonempty text with the empty-string SHA1 is kept and quarantined ----

def test_flag9_empty_sha1_on_text():
    src = b"Article 1. Tax is due."
    n = nd("K/1", "Article 1. Tax is due.", dict(start=0, end=len(src)))
    n["text_sha1"] = hashlib.sha1(b"").hexdigest()
    assert n["text_sha1"].startswith("da39a3ee")
    r = rt(doc_of([n], src), src)
    row = r["nodes"][1]
    assert row["quality"] == "parse_partial" and row["ext"]["tax"]["gap"] == "text_sha1_mismatch"
    assert row["ext"]["tax"]["text_sha1"] == n["text_sha1"]
    assert ("K/1", "text_sha1_mismatch") in r["faults"] and not r["tree"]["counters"]["eligible"]


def test_flag2_later_own_sibling_does_not_exempt():
    # FLAG-20256, IE VATCA s64(7)(c) shape: (c) under (b)(iii) follows the ancestor (b); the
    # only (b) under its own parent comes later, so it cannot make (c) part of its own run
    texts = ["64 Scope.", "(b) second,", "(iii) inner,", "(c) third,", "(b) later."]
    src, sp = laid(texts)
    r = rt(doc_of([nd("S", texts[0], sp[0], kind="subsection", num="64"),
                   nd("S/b", texts[1], sp[1], parent="S", kind="item", num="b"),
                   nd("S/b/iii", texts[2], sp[2], parent="S/b", kind="sentence", num="iii"),
                   nd("S/b/iii/c", texts[3], sp[3], parent="S/b/iii", kind="item", num="c"),
                   nd("S/b/iii/b", texts[4], sp[4], parent="S/b/iii", kind="item", num="b")],
                  src), src)
    t = tax(r, "S/b/iii/c")
    assert t["address_withheld"] == "sibling_of_ancestor" and t["sibling_of"] == "S/b"
    assert ("S/b/iii/c", "address_withheld") in r["faults"]


def test_num_key():
    assert importer.num_key("3") == ("d", 3) and importer.num_key("b") == ("a", 98)
    assert importer.num_key("iii") is None and importer.num_key(None) is None


class Flag20265NonDecimalDigits(unittest.TestCase):
    """FLAG-20265: str.isdigit() accepts superscript and circled digits that int() rejects."""

    def test_non_decimal_labels(self):
        from compiler.frontends.taxast import importer
        self.assertEqual(importer.num_key("\u0662"), ("d", 2))
        self.assertEqual(importer.num_key("12"), ("d", 12))
        self.assertTrue(importer.successor("\u0661", "\u0662"))
        for label in ("1\u00b2", "\u00b2", "\u2460", "\u0663\u00b9", "", "9" * 19):
            with self.subTest(label=label):
                self.assertIsNone(importer.num_key(label))
                self.assertFalse(importer.successor(label, "2"))
                self.assertFalse(importer.successor("1", label))
