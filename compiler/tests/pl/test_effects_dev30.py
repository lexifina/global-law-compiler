"""Dev round 1 (first fresh draw, seed 20261215, now a development set): the six items
read as incomplete, as regressions for pl-effect/2. Texts are the provision bodies as the
adapter passes them (heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract

DEV = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "dev30_r1.json").read_text())["items"]


def _body(i):
    t = DEV[i]["text"]
    return t[t.index("\n") + 1:]


def _at(body, needle, nth=0):
    """Effect whose action span starts at the nth occurrence of needle (needle starts with the verb)."""
    pos = -1
    for _ in range(nth + 1):
        pos = body.index(needle, pos + 1)
    hits = [e for e in extract(body)["effects"] if e["action_span"][0] == pos]
    return hits[0] if hits else None


def test_general_repeal_is_flagged_and_unresolved():  # item 0
    e = _at(_body(0), "tracą moc")
    assert e["action"] == "repeal" and e.get("general_repeal") is True
    assert e["targets"] == [] and e.get("target_unresolved") is True


def test_word_units_with_numeral_before_and_after():  # item 8
    e = _at(_body(8), "skreśla się")
    assert e["act"]["date"] == "1921-02-04"
    assert e["targets"] == [[("art.", "12"), ("ust.", "1")]]


def test_dotted_lp_label_and_column():  # item 11
    e = _at(_body(11), "otrzymuje brzmienie: „ Wpływy ogółem funduszu")
    assert e["action"] == "substitute"
    assert len(e["targets"]) == 1
    assert e["targets"][0][-2:] == [("lp.", "45.2"), ("rubryka", "1.4")]


def test_inline_dash_items_stop_the_target():  # item 16
    e = _at(_body(16), "uchyla się lp. 51")
    assert e["action"] == "repeal"
    assert [p[-1] for p in e["targets"]] == [("lp.", "51")]


def test_ordinary_wording_is_no_effect():  # item 21
    assert _at(_body(21), "skreśla się osoby") is None


def test_procedure_code_lead_in_and_ordinal_paragraph():  # item 22
    b = _body(22)
    e7 = _at(b, "Zastępuje się")
    assert e7 is not None and e7["action"] == "substitute"
    assert e7["act"]["date"] == "1895-08-01"
    assert e7["targets"] == [[("§", "227"), ("ust.", "3")]]
    e8 = _at(b, "zastępuje się", b.count("zastępuje się", 0, b.index("§ 448")))
    assert e8["targets"] == [[("§", "448"), ("ust.", "1")]]


def test_small_cases():
    e, = extract("W art. 5 w ust. 2 pkt 3 otrzymuje brzmienie: „x”.")["effects"]
    assert e["targets"] == [[("art.", "5"), ("ust.", "2"), ("pkt", "3")]]
    assert extract("Z listy skreśla się członka, który zmarł.")["effects"] == []


def test_old_number_units_in_chain():  # item 22, points 6 and 9
    b = _body(22)
    e6 = _at(b, "zastępuje się", b.count("zastępuje się", 0, b.index("§ 224")))
    assert e6["targets"] == [[("§", "224"), ("ust.", "1"), ("liczba", "7")]]
