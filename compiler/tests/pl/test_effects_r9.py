"""Fresh draw r9 (seed 20261223, drawn on the full pass full_12 at pl-effect/12, read strict on
pl-effect/12: 26/30): the four items read as wrong, as regressions for pl-effect/13, plus guard cases.
Texts are the provision bodies as the adapter passes them (heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, GRAMMAR

R9 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r9.json").read_text())["items"]


def _body(i):
    t = R9[i]["text"]
    return t[t.index("\n") + 1:]


def _at(body, needle, nth=0):
    pos = -1
    for _ in range(nth + 1):
        pos = body.index(needle, pos + 1)
    end = pos + len(needle)
    hits = [e for e in extract(body)["effects"] if e["action_span"][0] < end <= e["action_span"][1]]
    return hits[0] if hits else None


def _paths(e):
    return [[tuple(c) for c in p] for p in e["targets"]]


def test_grammar():
    assert int(GRAMMAR.split("/")[1]) >= 13


def test_book_part_ordinals_and_trailing_title_heading():  # r9 item 0
    e = _at(_body(0), "w dziale IVa tytuł otrzymuje")
    assert e["action"] == "substitute"
    assert _paths(e) == [[("część", "1"), ("księga", "1"), ("tytuł", "VII"), ("dział", "IVa")]]
    assert e.get("heading") is True


def test_thematic_block_survey_paragraph():  # r9 item 4
    e = _at(_body(4), "w pkt 8 w akapicie drugim dodaje się")
    assert e["action"] == "insert"
    p = _paths(e)
    assert len(p) == 1 and p[0][-5:] == [("blok tematyczny", "1.51"), ("badanie", "1.51.09"), ("pkt", "8"),
                                         ("akapit", "2"), ("tiret", "3")]


def test_paragraph_word_ordinal_insert():
    e = extract("w § 2 w pkt 6 dodaje się akapit siódmy w brzmieniu: „Osoby.”")["effects"][0]
    assert e["action"] == "insert" and _paths(e) == [[("§", "2"), ("pkt", "6"), ("akapit", "7")]]


def test_bare_add_after_substitute():  # r9 item 25
    b = _body(25)
    s = _at(b, "w pkt 19 w lit. g średnik zastępuje się")
    assert s["action"] == "substitute" and _paths(s) == [[("§", "27"), ("ust.", "1"), ("pkt", "19"), ("lit.", "g")]]
    assert s.get("punctuation") == {"old": ";", "new": ","}
    i = _at(b, "przecinkiem i dodaje", 1)
    assert i["action"] == "insert" and _paths(i) == [[("§", "27"), ("ust.", "1"), ("pkt", "19"), ("lit.", "h")]]


def test_bare_add_needs_conjunction():
    assert all(e["action"] != "insert" for e in extract("Minister dodaje, że w art. 5 nic nie zmienia.")["effects"])


def test_spaced_letter_suffix_labels():  # r9 item 29
    e = _at(_body(29), "po ust. 1 b dodaje się")
    assert e["action"] == "insert"
    assert _paths(e) == [[("art.", "4"), ("ust.", "1ba,1bb")]]
    assert [tuple(x) for x in e["anchor"]][-1] == ("ust.", "1b") and e["position"] == "after"


def test_spaced_suffix_guards():
    e = extract("w art. 5 ust. 1 i 2 otrzymują brzmienie: „1. A.”")["effects"][0]
    assert _paths(e) == [[("art.", "5"), ("ust.", "1,2")]]
    e = extract("w art. 5 w pkt 1 w lit. a dodaje się tiret w brzmieniu: „- B”")["effects"][0]
    assert _paths(e)[0][:3] == [("art.", "5"), ("pkt", "1"), ("lit.", "a")]


def test_part_ordinal_alone_and_title_rank():
    e = extract("w części drugiej w tytule III dział I otrzymuje brzmienie: „Dział I …”")["effects"][0]
    assert _paths(e) == [[("część", "2"), ("tytuł", "III"), ("dział", "I")]]
    assert not e.get("heading")
