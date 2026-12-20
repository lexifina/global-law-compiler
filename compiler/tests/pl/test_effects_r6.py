"""Fresh draw r6 (seed 20261220, drawn on the full pass at pl-effect/8, read strict on pl-effect/8):
the items read as wrong, as regressions for pl-effect/9, plus small synthetic cases.
Texts are the provision bodies as the adapter passes them (heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, find_act, GRAMMAR
from compiler.frontends.pl_prov import adapter

R6 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r6.json").read_text())["items"]


def _body(i):
    t = R6[i]["text"]
    return t[t.index("\n") + 1:]


def _at(body, needle, nth=0):
    pos = -1
    for _ in range(nth + 1):
        pos = body.index(needle, pos + 1)
    end = pos + len(needle)
    hits = [e for e in extract(body)["effects"] if e["action_span"][0] < end <= e["action_span"][1]]
    return hits[0] if hits else None


def test_grammar():
    assert int(GRAMMAR.split("/")[1]) >= 9


def test_r6_13_unquoted_new_text_with_inner_quote():  # lp. 52 i 53 otrzymują brzmienie: 52. AUTOSAN … 53. „BEZETEN” …
    b = _body(13)
    e = _at(b, "lp. 52 i 53 otrzymują")
    s0, s1 = e["new_text_span"]
    assert e.get("new_text_unquoted") is True
    assert b[s0:s1].startswith("52. AUTOSAN") and "53. \u201eBEZETEN\u201d" in b[s0:s1]


def test_quoted_new_text_unchanged():
    b = "W ustawie z dnia 1 stycznia 2000 r. o czymś wprowadza się następujące zmiany:\n- 1) art. 2 otrzymuje brzmienie: \u201eArt. 2. Tekst \u201esłowo\u201d.\u201d;\n"
    e = _at(b, "art. 2 otrzymuje")
    s0, s1 = e["new_text_span"]
    assert b[s0:s1].startswith("\u201eArt. 2.") and "new_text_unquoted" not in e


def test_numbered_quoted_new_text_stays_quoted():  # "brzmienie: 1) „…”": a list mark before the quote is not new text
    b = "W ustawie z dnia 1 stycznia 2000 r. o czymś art. 2 otrzymuje brzmienie: 1) \u201eArt. 2. Tekst.\u201d"
    e = _at(b, "art. 2 otrzymuje")
    assert "new_text_unquoted" not in e and b[e["new_text_span"][0]] == "\u201e"


def test_r6_18_code_without_date():  # W Kodeksie postępowania cywilnego wprowadza się następujące zmiany
    b = _body(18)
    es = extract(b)["effects"]
    assert es and es[0]["act"]["kw"] == "kodek" and es[0]["act"]["name"] == "Kodeks postępowania cywilnego"
    assert "date" not in es[0]["act"]
    a0, a1 = es[0]["act"]["span"]
    assert b[a0:a1] == "Kodeksie postępowania cywilnego"
    e = _at(b, "zdaniu drugim wyrazy \u201ePonadto sąd\u201d zastępuje")
    assert e["act"]["name"] == "Kodeks postępowania cywilnego"


def test_code_names_locative():
    for loc, nom in [("cywilnym", "Kodeks cywilny"), ("karnym", "Kodeks karny"), ("pracy", "Kodeks pracy"),
                     ("karnym wykonawczym", "Kodeks karny wykonawczy"), ("rodzinnym i opiekuńczym", "Kodeks rodzinny i opiekuńczy"),
                     ("postępowania karnego", "Kodeks postępowania karnego"), ("wykroczeń", "Kodeks wykroczeń"),
                     ("spółek handlowych", "Kodeks spółek handlowych"), ("postępowania administracyjnego", "Kodeks postępowania administracyjnego")]:
        s = "W Kodeksie %s art. 5 otrzymuje brzmienie: \u201eArt. 5. Tekst.\u201d" % loc
        a = find_act(s, 0, len(s))
        assert a and a["name"] == nom, loc


def test_code_mention_in_genitive_is_not_the_act():  # "w art. 5 Kodeksu pracy" inside a clause does not name the amended act
    s = "w art. 3 ust. 1 przepisy art. 5 Kodeksu pracy stosuje się"
    assert find_act(s, 0, len(s)) is None


def test_dated_act_still_wins():
    s = "W ustawie z dnia 26 czerwca 1974 r. - Kodeks pracy (Dz. U. poz. 1) art. 5 otrzymuje brzmienie"
    a = find_act(s, 0, len(s))
    assert a["date"] == "1974-06-26"


def test_code_with_gazette_takes_the_parenthesis():
    s = "W Kodeksie pracy (Dz. U. z 1998 r. Nr 21, poz. 94) art. 5 otrzymuje brzmienie"
    a = find_act(s, 0, len(s))
    assert s[a["span"][0]:a["span"][1]] == "Kodeksie pracy (Dz. U. z 1998 r. Nr 21, poz. 94)"


def test_title_names_code():
    for t, nom in [("o zmianie ustawy - Kodeks postępowania cywilnego", "Kodeks postępowania cywilnego"),
                   ("o zmianie Kodeksu pracy", "Kodeks pracy"), ("o zmianie ustawy \u2013 Kodeks karny", "Kodeks karny")]:
        a, basis = adapter.title_act(t)
        assert basis == "title" and a == {"kw": "kodek", "name": nom}, t
    a, basis = adapter.title_act("o zmianie ustawy - Kodeks karny oraz niektórych innych ustaw")
    assert a is None and basis == "unresolved"


def test_r6_10_quoted_paragraph_and_position():  # w załączniku nr 7: a) w paragrafie „401 …”: - pozycja „401003 …” otrzymuje
    b = _body(10)
    e = _at(b, "\u201d otrzymuje", 0) if False else None
    es = [x for x in extract(b)["effects"] if x["targets"] and any(c == "poz." and l.startswith("401003") for c, l in x["targets"][0])]
    assert es
    t = es[0]["targets"][0]
    assert t[0] == ("załącznik", "7") and t[1][0] == "§" and t[1][1].startswith("401 Wynagrodzenia")
    assert t[2][0] == "poz."


def test_named_position_as_anchor():
    s = "W ustawie z dnia 1 stycznia 2000 r. o czymś w załączniku nr 2 po pozycji \u201eOgółem\u201d dodaje się pozycję w brzmieniu: \u201eRazem\u201d"
    e = _at(s, "dodaje")
    assert e["anchor"][-1] == ("poz.", "Ogółem") and e["position"] == "after"


def test_unquoted_new_text_ends_at_next_part_clause():
    b = ("W rozporządzeniu Ministra z dnia 1 stycznia 2000 r. w sprawie czegoś w załączniku nr 1 wprowadza się zmiany:\n"
         "- grupa stanowisk \u201eA\u201d otrzymuje brzmienie: Stanowiska A naczelnik wydziału - część V \u201eIzby skarbowe\u201d otrzymuje brzmienie: V. Izby")
    e = _at(b, "\u201d otrzymuje", 0)
    s0, s1 = e["new_text_span"]
    assert b[s0:s1] == "Stanowiska A naczelnik wydziału"
    e2 = _at(b, "\u201d otrzymuje", 1)
    assert ("część", "V") in e2["targets"][0]
