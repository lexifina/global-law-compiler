"""Fresh draw r8 (seed 20261222, drawn on the full pass full_10 at pl-effect/10, read strict on
pl-effect/10: 28/30): the two items read as wrong, as regressions for pl-effect/11, plus guard cases.
Texts are the provision bodies as the adapter passes them (heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, GRAMMAR

R8 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r8.json").read_text())["items"]


def _body(i):
    t = R8[i]["text"]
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
    assert int(GRAMMAR.split("/")[1]) >= 11


def test_r8_1_table_letter_label():
    b = _body(1)
    effs = extract(b)["effects"]
    assert effs and all(p[:2] == [("załącznik", ""), ("tabela", "B")] for e in effs for p in _paths(e))


def test_r8_11_negated_verb_is_no_effect():
    assert extract(_body(11))["effects"] == []


def test_table_letter_and_roman_after_word():
    for lab in ("B", "II"):
        b = "W załączniku w tabeli %s lp. 5 otrzymuje brzmienie: \u201e5 abc\u201d." % lab
        assert _paths(_at(b, "otrzymuje brzmienie")) == [[("załącznik", ""), ("tabela", lab), ("lp.", "5")]]


def test_table_ordinal_before_word_kept():
    b = "W załączniku w II tabeli lp. 5 otrzymuje brzmienie: \u201e5 abc\u201d."
    assert _paths(_at(b, "otrzymuje brzmienie")) == [[("załącznik", ""), ("tabela", "II"), ("lp.", "5")]]


def test_table_number_kept():
    b = "W załączniku w tabeli nr 3 lp. 5 otrzymuje brzmienie: \u201e5 abc\u201d."
    assert _paths(_at(b, "otrzymuje brzmienie")) == [[("załącznik", ""), ("tabela", "3"), ("lp.", "5")]]


def test_positive_repeal_kept():
    e = _at("W art. 5 ust. 2 traci moc.", "traci moc")
    assert e["action"] == "repeal" and _paths(e) == [[("art.", "5"), ("ust.", "2")]]
    e = _at("Traci moc ustawa z dnia 1 stycznia 2000 r. o czymś (Dz. U. poz. 1).", "Traci moc")
    assert e["action"] == "repeal" and e.get("whole_act")


def test_remains_in_force_no_effect():
    assert extract("Decyzja pozostaje w mocy i nie traci mocy z dniem wejścia w życie ustawy.")["effects"] == []


_ACT = "W rozporządzeniu Ministra X z dnia 1 lutego 2008 r. w sprawie czegoś (Dz. U. Nr 46, poz. 272) "


def test_sibling_table_keeps_part_and_division():  # full_11 diff: "- - w tabeli A …: - - - po pkt 10.4 dodaje się pkt 10.5 … - - w tabeli B"
    b = (_ACT + "wprowadza się następujące zmiany:\n- 1) w załączniku nr 1 do rozporządzenia: - a) w części A: - w dziale I: "
         "- - w tabeli A. Owady: - - - po pkt 10.4 dodaje się pkt 10.5 w brzmieniu: 10.5. Diaphorina citri "
         "- - w tabeli B. Bakterie przed pkt 1 dodaje się pkt 0 w brzmieniu: 0. Coś;\n")
    e = _at(b, "przed pkt 1 dodaje się")
    assert _paths(e)[0][:4] == [("załącznik", "1"), ("część", "A"), ("dział", "I"), ("tabela", "B")]


def test_table_under_part_with_cited_title():  # "w części IV. Interwencja wymieniona w § 3 pkt 5 … - w tabeli I: - - lp. 1"
    b = (_ACT + "wprowadza się następujące zmiany:\n- 1) w załączniku nr 2: - c) w części IV. Interwencja wymieniona w § 3 pkt 5 "
         "rozporządzenia w ust. 2: - pkt 1 otrzymuje brzmienie: \u201e1) abc\u201d , - w tabeli I: - - lp. 1 otrzymuje brzmienie: \u201e1 x\u201d;\n")
    e = _at(b, "lp. 1 otrzymuje")
    assert _paths(e) == [[("załącznik", "2"), ("część", "IV"), ("tabela", "I"), ("lp.", "1")]]
