"""Fresh draw r7 (seed 20261221, drawn on the full pass full_9 at pl-effect/9 (09c2f48), read strict on
pl-effect/9: 28/30): the two items read as wrong, as regressions for pl-effect/10, plus guard cases.
Texts are the provision bodies as the adapter passes them (heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, GRAMMAR

R7 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r7.json").read_text())["items"]


def _body(i):
    t = R7[i]["text"]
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
    assert int(GRAMMAR.split("/")[1]) >= 10


def test_r7_8_sibling_dash_after_comma_drops_earlier_sentence():
    b = _body(8)
    e = _at(b, "butów z cholewami i prawidłami otrzymują")
    assert _paths(e) == [[("załącznik", "1"), ("część", "I")]]


def test_r7_8_sentence_named_in_item_kept():
    b = _body(8)
    assert _paths(_at(b, "zimowego zdanie piąte otrzymuje")) == [[("załącznik", "1"), ("część", "I"), ("zdanie", "5")]]
    assert _paths(_at(b, "zimowego zdanie szóste otrzymuje")) == [[("załącznik", "1"), ("część", "I"), ("zdanie", "6")]]
    assert _paths(_at(b, "galowego zdanie trzecie otrzymuje")) == [[("załącznik", "1"), ("część", "I"), ("zdanie", "3")]]


def test_r7_19_table_of_contents_in_path():
    b = _body(19)
    e = _at(b, "poz. 136 otrzymuje")
    assert _paths(e) == [[("załącznik", ""), ("spis treści", ""), ("część", "II"), ("poz.", "136")]]


def test_comma_inside_list_lead_in_not_a_mark():
    b = ("W ustawie z dnia 1 stycznia 2000 r. o czymś wprowadza się następujące zmiany:\n"
         "- 1) w art. 2 w ust. 1, w pkt 3 wyrazy \u201eabc\u201d zastępuje się wyrazami \u201edef\u201d;\n")
    e = _at(b, "zastępuje się")
    assert _paths(e) == [[("art.", "2"), ("ust.", "1"), ("pkt", "3")]]


def test_spis_tresci_bare():
    b = "W załączniku do rozporządzenia w spisie treści poz. 5 otrzymuje brzmienie: \u201e5. Tekst\u201d."
    e = _at(b, "otrzymuje brzmienie")
    assert ("spis treści", "") in _paths(e)[0]
