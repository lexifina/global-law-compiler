"""Development cases for pl-effect/15, found by comparing the full passes 13 and 14 row by row and
reading the printed text (not a fresh draw). Texts are trimmed provision bodies (lead-in, parent
items, the item) taken from the pass at pl-effect/14; each holds exactly one effect.
- s08 587, 598, 637 (rozporządzenie of 3 July 2003 on road signs): the item follows unquoted new
  wording of the previous item, which ends with an unmatched closing quote and "patrz oryginał";
  figure mentions and captions inside that wording were read as targets at pl-effect/14.
- s45 112 (Kodeks morski): "w zdaniu wstępnym w § 1" is the introductory sentence of § 1."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, GRAMMAR

DEV = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "r11dev.json").read_text())
Z1C1 = [("załącznik", "1"), ("część", "1"), ("pkt", "1.5.3")]


def _paths(e):
    return [[tuple(c) for c in p] for p in e["targets"]]


def _only(key):
    effects = extract(DEV[key]["text"])["effects"]
    assert len(effects) == 1
    return effects[0]


def test_grammar():
    assert int(GRAMMAR.split("/")[1]) >= 15


def test_s08_587_insert_after_unquoted_wording():
    e = _only("s08_587")
    assert (e["action"], e["position"]) == ("insert", "after")
    assert _paths(e) == [Z1C1 + [("akapit", "4")]]
    assert [tuple(c) for c in e["anchor"]] == Z1C1 + [("akapit", "3")]


def test_s08_598_substitute_after_unquoted_wording():
    e = _only("s08_598")
    assert e["action"] == "substitute"
    assert _paths(e) == [[("załącznik", "1"), ("część", "3"), ("pkt", "3.2.34.3")]]


def test_s08_637_substitute_after_unquoted_wording():
    e = _only("s08_637")
    assert e["action"] == "substitute"
    assert _paths(e) == [[("załącznik", "2"), ("część", "4"), ("pkt", "4.2.5")]]


def test_s45_112_intro_sentence_before_its_paragraph():
    e = _only("s45_112")
    assert e["action"] == "insert"
    assert _paths(e) == [[("art.", "70"), ("§", "1"), ("zdanie wstępne", "")]]
