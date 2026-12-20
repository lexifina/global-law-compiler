"""Dev round 3 (fresh draw r3, seed 20261217, read 26-28/30, now a development set): the items
read as wrong or doubtful, as regressions for pl-effect/4, plus small synthetic cases.
Texts are the provision bodies as the adapter passes them (heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, GRAMMAR

R3 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r3.json").read_text())["items"]
INTRO = ("wprowadzenie do wyliczenia", "")


def _body(i):
    t = R3[i]["text"]
    return t[t.index("\n") + 1:]


def _at(body, needle, nth=0):
    """Effect whose action span contains the end of the nth occurrence of needle (needle ends in the verb)."""
    pos = -1
    for _ in range(nth + 1):
        pos = body.index(needle, pos + 1)
    end = pos + len(needle)
    hits = [e for e in extract(body)["effects"] if e["action_span"][0] < end <= e["action_span"][1]]
    return hits[0] if hits else None


def _txt(body, span):
    return body[span[0]:span[1]] if span else None


def test_grammar_version():
    assert GRAMMAR.startswith("pl-effect/") and int(GRAMMAR.split("/")[1]) >= 4


def test_intro_inherited_item20():  # "w art. 28: a) w ust. 1: - wprowadzenie do wyliczenia otrzymuje brzmienie"
    e = _at(_body(20), "- wprowadzenie do wyliczenia otrzymuje")
    assert e["targets"] == [[("art.", "28"), ("ust.", "1"), INTRO]]
    assert not e.get("target_inherited")


def test_intro_locative_item6():  # "w ust. 1 we wprowadzeniu do wyliczenia wyrazy „…” zastępuje się"
    b = _body(6)
    e = _at(b, "1303/2013\u201d zastępuje")
    assert e["targets"] == [[("art.", "3"), ("ust.", "1"), INTRO]]
    assert _txt(b, e["old_text_span"]).startswith("\u201eart. 33")
    e = _at(b, "właściwy do spraw rybołówstwa opracowują\u201d zastępuje")
    assert e["targets"] == [[("art.", "15"), ("ust.", "1"), INTRO]]


def test_part_and_column_in_table_item15():  # "w tabeli nr 2 …: - w części II. „…”: - - w lp. 4 kolumna nr 4 otrzymuje"
    e = _at(_body(15), "- - w lp. 4 kolumna nr 4 otrzymuje")
    assert e["targets"] == [[("załącznik", "4"), ("tabela", "2"), ("część", "II"), ("lp.", "4"), ("kolumna", "4")]]


def test_punctuation_item3():  # "w § 3 w pkt 64 kropkę zastępuje się średnikiem"
    b = _body(3)
    e = _at(b, "kropkę zastępuje")
    assert e["targets"] == [[("§", "3"), ("pkt", "64")]]
    assert _txt(b, e["old_text_span"]) == "kropkę" and _txt(b, e["new_text_span"]) == "średnikiem"
    assert e["punctuation"] == {"old": ".", "new": ";"}


def test_punctuation_semicolon_item6():  # "- - w lit. c średnik zastępuje się przecinkiem"
    e = _at(_body(6), "w lit. c średnik zastępuje")
    assert e["punctuation"] == {"old": ";", "new": ","}


def test_punctuation_at_end_synthetic():
    b = "W ustawie z dnia 1 lutego 2001 r. o x (Dz. U. poz. 1) w art. 2 w pkt 7 kropkę na końcu zastępuje się średnikiem i dodaje się pkt 8 w brzmieniu: „8) y.”."
    es = extract(b)["effects"]
    assert es[0]["action"] == "substitute" and es[0]["punctuation"] == {"old": ".", "new": ";"}
    assert _txt(b, es[0]["old_text_span"]) == "kropkę"
    assert es[1]["action"] == "insert" and es[1]["targets"] == [[("art.", "2"), ("pkt", "8")]]


def test_intro_then_point_synthetic():
    b = "W ustawie z dnia 1 lutego 2001 r. o x (Dz. U. poz. 1) w art. 5 w ust. 1 wprowadzenie do wyliczenia i pkt 1 otrzymują brzmienie: „x”."
    e = extract(b)["effects"][0]
    assert e["targets"] == [[("art.", "5"), ("ust.", "1"), INTRO], [("art.", "5"), ("ust.", "1"), ("pkt", "1")]]


def test_closing_words_synthetic():
    b = "W ustawie z dnia 1 lutego 2001 r. o x (Dz. U. poz. 1) w art. 5 w ust. 1 część wspólna otrzymuje brzmienie: „x”."
    e = extract(b)["effects"][0]
    assert e["targets"] == [[("art.", "5"), ("ust.", "1"), ("część wspólna", "")]]


def test_sentence_synthetic():
    b = "W ustawie z dnia 1 lutego 2001 r. o x (Dz. U. poz. 1) w art. 5 w ust. 2 zdanie drugie otrzymuje brzmienie: „x”."
    e = extract(b)["effects"][0]
    assert e["targets"] == [[("art.", "5"), ("ust.", "2"), ("zdanie", "2")]]


def test_part_without_label_not_a_unit():
    b = "W ustawie z dnia 1 lutego 2001 r. o x (Dz. U. poz. 1) w art. 4 w części dotyczącej opłat wyrazy „a” zastępuje się wyrazami „b”."
    e = extract(b)["effects"][0]
    assert e["targets"] == [[("art.", "4")]]
