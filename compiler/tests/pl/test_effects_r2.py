"""Dev round 2 (fresh draw r2, seed 20261216, read 24/30, now a development set): the six
items read as wrong, as regressions for pl-effect/3. Texts are the provision bodies as the
adapter passes them (heading line removed). An annex with no number is ("załącznik", "")."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract

R2 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r2.json").read_text())["items"]


def _body(i):
    t = R2[i]["text"]
    return t[t.index("\n") + 1:]


def _at(body, needle, nth=0):
    """Effect whose action span contains the end of the nth occurrence of needle (needle ends in the verb)."""
    pos = -1
    for _ in range(nth + 1):
        pos = body.index(needle, pos + 1)
    end = pos + len(needle)
    hits = [e for e in extract(body)["effects"] if e["action_span"][0] < end <= e["action_span"][1]]
    return hits[0] if hits else None


def test_superscript_letter_kept_in_label():  # item 7: "uchyla się art. 241²⁵ᵃ"
    e = _at(_body(7), "- 10) uchyla")
    assert e["action"] == "repeal"
    assert e["targets"] == [[("art.", "241\u00b2\u2075\u1d43")]]


def test_unnumbered_annex_and_ppkt():  # item 8
    e = _at(_body(8), "- a) ppkt 6 otrzymuje")
    assert e["targets"] == [[("załącznik", ""), ("pkt", "3"), ("ppkt", "6")]]


def test_annex_poz_items_not_gazette():  # item 13
    e = _at(_body(13), "- 1) poz. 4 i 5 otrzymują")
    assert e["targets"] == [[("załącznik", "1"), ("poz.", "4,5")]]
    assert e["act"]["date"] == "2010-12-27"


def test_unnumbered_annex_lead_in():  # item 18: "w załączniku wprowadza się ... 3) § 7"
    e = _at(_body(18), "- 3) § 7 otrzymuje")
    assert e["targets"] == [[("załącznik", ""), ("§", "7")]]


def test_written_order_chain_in_annex_table():  # item 19
    e = _at(_body(19), "- a) lit. a otrzymuje")
    assert e["targets"] == [[("załącznik", "1"), ("lp.", "1"), ("lit.", "b"), ("tiret", "2"), ("kolumna", "3"),
                             ("ust.", "7"), ("pkt", "3"), ("lit.", "a")]]
    e2 = _at(_body(19), "- a) lit. a otrzymuje", nth=1)
    assert e2["targets"] == [[("załącznik", "1"), ("lp.", "2"), ("lit.", "b"), ("tiret", "2"), ("kolumna", "3"),
                              ("ust.", "3"), ("pkt", "3"), ("lit.", "a")]]


def test_annex_named_by_title():  # item 25: "w załączniku „Nomenklatura ...” wprowadza się"
    e = _at(_body(25), "„Dobrzyca 5.4.30.57.20.03.2” zastępuje")
    assert e["action"] == "substitute"
    assert e["targets"] == [[("załącznik", "")]]
    assert e["old_text_span"] is not None


def test_gazette_poz_is_not_a_target():
    b = "W ustawie z dnia 1 lipca 2010 r. o czymś (Dz. U. z 2020 r. poz. 12) w art. 3 ust. 1 otrzymuje brzmienie: „ 1. X. ”"
    e = extract(b)["effects"][0]
    assert e["targets"] == [[("art.", "3"), ("ust.", "1")]]


def test_ordinal_tiret_list():  # dev30 item 5 form: "w lit. c tiret pierwsze i drugie otrzymują"
    b = "W ustawie z dnia 1 lipca 2010 r. o czymś (Dz. U. poz. 1) w art. 2 w pkt 6 w lit. c tiret pierwsze i drugie otrzymują brzmienie: „ - a ”"
    assert extract(b)["effects"][0]["targets"] == [[("art.", "2"), ("pkt", "6"), ("lit.", "c"), ("tiret", "1,2")]]


def test_own_annex_is_not_a_target():
    b = ("W rozporządzeniu Ministra X z dnia 1 lipca 2010 r. w sprawie Y (Dz. U. poz. 1) załącznik nr 2 do rozporządzenia "
         "otrzymuje brzmienie określone w załączniku do niniejszego rozporządzenia.")
    assert extract(b)["effects"][0]["targets"] == [[("załącznik", "2")]]
