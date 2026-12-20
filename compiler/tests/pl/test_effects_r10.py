"""Fresh draw r10 (seed 20261224, drawn on the full pass full_13 at pl-effect/13, read strict on
pl-effect/13: 28/30): the two items read as wrong, as regressions for pl-effect/14, plus guard cases
built from wordings found in the full pass. Texts are the provision bodies as the adapter passes them
(heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, GRAMMAR

R10 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r10.json").read_text())["items"]


def _body(i):
    t = R10[i]["text"]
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


def _one(text):
    return extract(text)["effects"][0]


def test_grammar():
    assert int(GRAMMAR.split("/")[1]) >= 14


def test_dotted_point_labels_in_annex():  # r10 item 14
    b = _body(14)
    pre = [("załącznik", ""), ("część", "II")]
    e = _at(b, "w pkt 2.3.4 ppkt 2.3.4.4 otrzymuje")
    assert e["action"] == "substitute" and _paths(e) == [pre + [("pkt", "2.3.4"), ("ppkt", "2.3.4.4")]]
    e = _at(b, "w pkt 2.3.5 uchyla się")
    assert e["action"] == "repeal" and _paths(e) == [pre + [("pkt", "2.3.5"), ("ppkt", "2.3.5.1,2.3.5.3")]]
    e = _at(b, "w pkt 2.5.4 ppkt 2.5.4.1 otrzymuje")
    assert e["action"] == "substitute" and _paths(e) == [pre + [("pkt", "2.5.4"), ("ppkt", "2.5.4.1")]]


def test_figure_description_in_annex():  # r10 item 16
    b = _body(16)
    es = [x for x in extract(b)["effects"] if x["action"] == "insert"]
    assert [("załącznik", "11"), ("rysunek", "3"), ("opis", "")] in [p for x in es for p in _paths(x)]
    assert [("załącznik", "13"), ("rysunek", "2"), ("opis", ""), ("zdanie", "4")] in [p for x in es for p in _paths(x)]
    assert all(p != [("załącznik", "11")] and p != [("załącznik", "13"), ("zdanie", "4")]
               for x in es for p in _paths(x))


def test_dotted_point_with_final_dot_and_sentence():
    e = _one("w załączniku nr 1 w pkt 4.3. zdanie pierwsze otrzymuje brzmienie: „A.”")
    assert _paths(e) == [[("załącznik", "1"), ("pkt", "4.3"), ("zdanie", "1")]]
    e = _one("w załączniku w części 1 w pkt 1.1. „Przepisy ogólne” akapit drugi otrzymuje brzmienie: „B.”")
    assert _paths(e) == [[("załącznik", ""), ("część", "1"), ("pkt", "1.1"), ("akapit", "2")]]
    e = _one("w załączniku nr 2 w pkt 3.3. wyrazy „a” zastępuje się wyrazami „b”")
    assert _paths(e) == [[("załącznik", "2"), ("pkt", "3.3")]]


def test_dotted_subsection_and_guards():
    e = _one("w załączniku nr 3 ust. 1.2. otrzymuje brzmienie: „1.2. C.”")
    assert _paths(e) == [[("załącznik", "3"), ("ust.", "1.2")]]
    # plain labels, lists and articles stay as they were
    e = _one("w art. 5 w ust. 1 pkt 2 i 3 otrzymują brzmienie: „2) a; 3) b”")
    assert _paths(e) == [[("art.", "5"), ("ust.", "1"), ("pkt", "2,3")]]
    e = _one("w § 4 ust. 2 otrzymuje brzmienie: „2. D.”")
    assert _paths(e) == [[("§", "4"), ("ust.", "2")]]


def test_dotted_label_refines_same_unit():
    e = _one("w załączniku nr 1 w pkt 2.3 pkt 2.3.5 otrzymuje brzmienie: „2.3.5. E.”")
    assert _paths(e) == [[("załącznik", "1"), ("pkt", "2.3.5")]]


def test_introductory_sentence():
    e = _one("w art. 4 w ust. 2 zdanie wstępne otrzymuje brzmienie: „F:”")
    assert e["action"] == "substitute" and _paths(e) == [[("art.", "4"), ("ust.", "2"), ("zdanie wstępne", "")]]
    e = _one("w § 1 w zdaniu wstępnym wyrazy „a” zastępuje się wyrazami „b”")
    assert _paths(e) == [[("§", "1"), ("zdanie wstępne", "")]]
    e = _one("w art. 7 w ust. 1 zdanie drugie otrzymuje brzmienie: „G.”")
    assert _paths(e) == [[("art.", "7"), ("ust.", "1"), ("zdanie", "2")]]


def test_figure_units():
    e = _one("w załączniku nr 1 w pkt 9.5. „Znaki kierunku i miejscowości” po rys. 9.5.41 dodaje się rys. 9.5.41a w brzmieniu: „H”")
    assert e["action"] == "insert" and e["position"] == "after"
    assert [tuple(x) for x in e["anchor"]][-1] == ("rysunek", "9.5.41")
    assert _paths(e) == [[("załącznik", "1"), ("pkt", "9.5"), ("rysunek", "9.5.41a")]]
    e = _one("w załączniku nr 4 rysunek 1 otrzymuje brzmienie: „I”")
    assert _paths(e) == [[("załącznik", "4"), ("rysunek", "1")]]
    e = _one("w załączniku nr 1 w pkt 7.3 opis nad rysunkiem 7.3.1 otrzymuje brzmienie: „J”")
    assert _paths(e) == [[("załącznik", "1"), ("pkt", "7.3"), ("rysunek", "7.3.1"), ("opis", "")]]
    e = _one("w załączniku nr 1 w pkt 9.6 podpis pod rysunkiem 9.6.18 otrzymuje brzmienie: „K”")
    assert _paths(e) == [[("załącznik", "1"), ("pkt", "9.6"), ("rysunek", "9.6.18"), ("podpis", "")]]


def test_figure_guards():
    # a figure named without a number is not a unit; "opis" without a figure is not a unit
    e = _one("w załączniku nr 2 w Pracowni rysunku technicznego wyrazy „a” zastępuje się wyrazami „b”")
    assert _paths(e) == [[("załącznik", "2")]]
    e = _one("w załączniku nr 5 opis granic i terenu otrzymuje brzmienie: „L”")
    assert _paths(e) == [[("załącznik", "5")]]


def test_dotted_lists_and_ranges():
    e = _one("w załączniku w pkt 5.1-5.4 wyrazy „a” zastępuje się wyrazami „b”")
    assert _paths(e) == [[("załącznik", ""), ("pkt", "5.1-5.4")]]
    e = _one("w załączniku nr 1 uchyla się pkt 2.3.5, 2.3.7 i 2.4")
    assert e["action"] == "repeal" and _paths(e) == [[("załącznik", "1"), ("pkt", "2.3.5,2.3.7,2.4")]]
    e = _one("w załączniku nr 1 w pkt 9.10 skreśla się rys. 9.10.4. i rys. 9.10.5")
    assert _paths(e) == [[("załącznik", "1"), ("pkt", "9.10"), ("rysunek", "9.10.4")],
                         [("załącznik", "1"), ("pkt", "9.10"), ("rysunek", "9.10.5")]]
    e = _one("w § 3.1 wyrazy „a” zastępuje się wyrazami „b”")  # § and art. labels keep the cut
    assert _paths(e) == [[("§", "3")]]
