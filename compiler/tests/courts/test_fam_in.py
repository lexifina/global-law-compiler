"""India Supreme Court family: structure markers and citation spans on reported-text shapes (synthetic)."""
from compiler.frontends.courts.families import family, jx
from compiler.frontends.courts import adapter

T = ("\n# Supreme Court of India, CIVIL APPEAL No. 3166/2017, 2017-02-23\n\n"
     "CIVIL APPELLATE JURISDICTION: Civil Appeal No. 3166 of 2017.\n"
     "From the Judgment and Order dated 01.08.2011 of the High Court.\n"
     "The Judgment of the Court was delivered by\n"
     "D PINAKI CHANDRA GHOSE, J. 1. Leave granted. An application under Section 92 of the Code of Civil Procedure\n"
     "and Article 16(4) of the Constitution; see [1950] 1 S.C.R. 15 and (2004) 3 SCC 75 and 2017 INSC 12.\n"
     + "Text.\n" * 40 + "Nidhi Jain Appeal disposed of.\n")


def kinds(t):
    return [n["kind"] for n in jx.segment(t, family("in-sc")["rules"])]


def test_structure():
    assert kinds(T) == ["header", "procedure", "reasoning", "note"]


def test_order_and_judge_line_open_reasoning():
    t = "# x\n\nThe following Order of the Court was delivered :\nText.\n"
    assert kinds(t) == ["header", "reasoning"]
    t = "# x\n\nFrom the Judgment and Order dated 1.1.2020 of the High Court.\nVikram Nath, J.\nText.\n"
    assert kinds(t) == ["header", "reasoning"]


def test_judgment_and_order_in_prose_is_not_a_marker():
    t = "# x\n\nFrom the Judgment and Order dated 1.1.2020 of the High Court.\nText.\n"
    assert kinds(t) == ["unparsed"]


def test_citations():
    raws = [(c["type"], c["raw"]) for c in jx.extract(T, family("in-sc"))["citations"]]
    assert ("leg", "Section 92 of the Code of Civil Procedure") in raws
    assert ("leg", "Article 16(4) of the Constitution") in raws
    for r in ("[1950] 1 S.C.R. 15", "(2004) 3 SCC 75", "2017 INSC 12", "Civil Appeal No. 3166 of 2017"):
        assert ("case", r) in raws, r


def test_negative_controls():
    raws = [c["raw"] for c in jx.extract("In section of the house; article was read; 1950 INSC.", family("in-sc"))["citations"]]
    assert raws == []


def test_third_party_copy():
    assert adapter.authority_of("in-sc") == "third_party"
