"""Fresh draw r5 (seed 20261219, drawn on the full pass at pl-effect/6, read strict on pl-effect/6):
the items read as wrong or doubtful, as regressions for pl-effect/7, plus small synthetic cases.
Texts are the provision bodies as the adapter passes them (heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, GRAMMAR
from compiler.frontends.pl_prov import adapter

R5 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r5.json").read_text())["items"]


def _body(i):
    t = R5[i]["text"]
    return t[t.index("\n") + 1:]


def _at(body, needle, nth=0):
    """Effect whose action span contains the end of the nth occurrence of needle (needle ends in the verb)."""
    pos = -1
    for _ in range(nth + 1):
        pos = body.index(needle, pos + 1)
    end = pos + len(needle)
    hits = [e for e in extract(body)["effects"] if e["action_span"][0] < end <= e["action_span"][1]]
    return hits[0] if hits else None


def test_grammar():
    assert GRAMMAR.startswith("pl-effect/") and int(GRAMMAR.split("/")[1]) >= 7


def test_r5_13_point_inside_sentence():  # w art. 10 w ust. 1 w zdaniu drugim w pkt 5 kropkę zastępuje się średnikiem
    e = _at(_body(13), "w zdaniu drugim w pkt 5 kropkę zastępuje")
    assert e["targets"] == [[("art.", "10"), ("ust.", "1"), ("zdanie", "2"), ("pkt", "5")]]
    assert e["punctuation"] == {"old": ".", "new": ";"}


def test_r5_19_roman_title_heading():  # 53) nazwa tytułu VI otrzymuje brzmienie
    e = _at(_body(19), "nazwa tytułu VI otrzymuje")
    assert e["targets"] == [[("tytuł", "VI")]] and e.get("heading") is True
    assert "target_inherited" not in e


def test_r5_20_annex_then_paragraph():  # w załączniku ust. 1 otrzymuje brzmienie
    e = _at(_body(20), "w załączniku ust. 1 otrzymuje")
    assert e["targets"] == [[("załącznik", ""), ("ust.", "1")]]
    assert "target_inherited" not in e


def test_r5_25_words_used_in_the_act():  # 3) użyte w ustawie w różnych przypadkach wyrazy: b) „naczelnik gminy” zastępuje się
    b = _body(25)
    e = _at(b, "zastępuje się", 1) if b.count("zastępuje się") > 1 else _at(b, "zastępuje się")
    es = [x for x in extract(b)["effects"] if x["action"] == "substitute" and not x["targets"]]
    assert es and all(x.get("scope") == "act" for x in es)
    s0, s1 = es[0]["scope_span"]
    assert b[s0:s1].startswith("użyte w ustawie")


_ACT = "W ustawie z dnia 1 stycznia 2000 r. o czymś (Dz. U. poz. 1) "


def test_sentence_point_letter():
    e = extract(_ACT + "w art. 3 w ust. 2 w zdaniu pierwszym w pkt 1 w lit. a wyraz „x” zastępuje się wyrazem „y”.")["effects"][0]
    assert e["targets"] == [[("art.", "3"), ("ust.", "2"), ("zdanie", "1"), ("pkt", "1"), ("lit.", "a")]]


def test_sentence_then_new_article_starts_new_path():
    es = extract(_ACT + "w art. 3 w zdaniu drugim wyraz „x” zastępuje się wyrazem „y”, a w art. 4 pkt 2 otrzymuje brzmienie: „2) z”.")["effects"]
    assert es[0]["targets"] == [[("art.", "3"), ("zdanie", "2")]]
    assert es[1]["targets"] == [[("art.", "4"), ("pkt", "2")]]


def test_roman_division_and_chapter():
    es = extract(_ACT + "wprowadza się następujące zmiany:\n- 1) tytuł działu II otrzymuje brzmienie: „Nowy”;\n"
                 "- 2) w rozdziale 3 art. 5 otrzymuje brzmienie: „Art. 5. x”;\n- 3) po dziale IIa dodaje się dział IIb w brzmieniu: „Dział IIb”;\n")["effects"]
    assert es[0]["targets"] == [[("dział", "II")]] and es[0].get("heading") is True
    assert es[1]["targets"] == [[("rozdział", "3"), ("art.", "5")]] and not es[1].get("heading")
    assert es[2]["targets"] == [[("dział", "IIb")]] and es[2]["anchor"] == [("dział", "IIa")]


def test_two_rows_repealed():  # "uchyla się lp. 11 i lp. 17": lp. is a unit, never a letter label
    e = extract(_ACT + "w załączniku nr 2 w tabeli uchyla się lp. 11 i lp. 17;")["effects"][0]
    assert [p[-1] for p in e["targets"]] == [("lp.", "11"), ("lp.", "17")]


def test_scope_is_not_given_to_named_units():
    es = extract(_ACT + "wprowadza się następujące zmiany:\n- 1) użyte w ustawie wyrazy:\n- - a) w art. 2 wyraz „x” zastępuje się wyrazem „y”,\n")["effects"]
    assert es[0]["targets"] == [[("art.", "2")]] and "scope" not in es[0]


def test_adapter_carries_scope_and_heading():
    src = pathlib.Path(adapter.__file__).read_text()
    assert '"scope", "heading"' in src and '"scope_span"' in src


def test_division_inside_part():  # full pass 641 -> 7: "w części A: - w dziale I: - - w tabeli A uchyla się pkt 8"
    es = extract(_ACT + "wprowadza się następujące zmiany:\n- 1) w załączniku nr 2 do rozporządzenia: - a) w części A: "
                 "- w dziale I: - - w tabeli A uchyla się pkt 8;\n")["effects"]
    # pl-effect/11 reads the letter label of the table (r8 item 1), inside the part and division
    assert es[0]["targets"] == [[("załącznik", "2"), ("część", "A"), ("dział", "I"), ("tabela", "A"), ("pkt", "8")]]
