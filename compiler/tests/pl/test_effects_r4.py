"""Dev round 4 (fresh draw r4, seed 20261218, read strict 25/30 on pl-effect/4, now a development
set): the five items read as wrong, as regressions for pl-effect/5, plus small synthetic cases.
Texts are the provision bodies as the adapter passes them (heading line removed)."""
import json, pathlib
from compiler.frontends.pl_prov.effects import extract, GRAMMAR
from compiler.frontends.pl_prov import adapter

R4 = json.loads((pathlib.Path(__file__).resolve().parent / "fixtures" / "fresh30_r4.json").read_text())["items"]
BY_FILE = {it["file"]: it for it in R4}


def _body(f):
    t = BY_FILE[f]["text"]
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
    assert GRAMMAR.startswith("pl-effect/") and int(GRAMMAR.split("/")[1]) >= 5  # pl-effect/6 adds the cases at the end


def test_lit_capital_i_item12():  # "dodaje się lit. k oraz I w brzmieniu" (I written for l)
    b = _body("ustawa/2023/595/art-003.md")
    e = _at(b, "w lit. j średnik zastępuje się przecinkiem i dodaje")
    assert e["targets"] == [[("art.", "2a"), ("ust.", "3"), ("pkt", "1"), ("lit.", "k,l")]]
    assert e["position"] == "at_end"


def test_lit_i_label_item12():  # "w lit. i średnik zastępuje się": the letter i is a label here
    b = _body("ustawa/2023/595/art-003.md")
    e = _at(b, "w art. 2b w ust. 4 w pkt 1 w lit. i średnik zastępuje")
    assert e["targets"] == [[("art.", "2b"), ("ust.", "4"), ("pkt", "1"), ("lit.", "i")]]


def test_table_group_range_item16():  # "w II tabeli w części D „…” w grupie „…” dodaje się lp. 25-28 …"
    b = _body("rozporzadzenie/2021/791/par-001.md")
    e = _at(b, "w grupie \u201eStanowiska pomocnicze i obsługi\u201d dodaje")
    assert e["targets"] == [[("załącznik", "3"), ("tabela", "II"), ("część", "D"),
                             ("grupa", "Stanowiska pomocnicze i obsługi"), ("lp.", "25-28")]]
    assert e.get("new_text_unquoted") is True and not e.get("anchor")


def test_title_act_item18():  # "Art. 276 skreśla się w całości." names no act: the title does
    b = _body("ustawa/1930/43/art-066.md")
    e = _at(b, "Art. 276 skreśla")
    assert e["targets"] == [[("art.", "276")]] and not e.get("act")
    title = ("Rozporządzenie Prezydenta Rzeczypospolitej w sprawie zmiany rozporządzenia "
             "Prezydenta Rzeczypospolitej z dnia 6 lutego 1928 r. Prawo o ustroju sądów powszechnych")
    rows = adapter.effect_rows("t", "n", "h", 0, b, title)
    r = [x for x in rows if x["ext"].get("targets") == [[("art.", "276")]] or
         x["ext"].get("targets") == [["art.", "276"]]]
    assert r and r[0]["ext"]["act_basis"] == "title" and r[0]["ext"]["act"]["date"] == "1928-02-06"
    assert "act_unresolved" not in r[0]["ext"]


def test_named_part_and_letter_dotted_item23():  # część „Grupa U - …”: - w poz. U.01.01 kolumna 3 otrzymuje brzmienie: <text>
    b = _body("rozporzadzenie/2023/2819/par-001.md")
    e = _at(b, "- w poz. U.01.01 kolumna 3 otrzymuje")
    assert e["targets"] == [[("załącznik", ""), ("część", "Grupa U - Wyroby medyczne produkowane seryjnie wspomagające układ oddechowy"),
                             ("poz.", "U.01.01"), ("kolumna", "3")]]
    assert e.get("new_text_unquoted") is True
    nt = _txt(b, e["new_text_span"])
    assert nt == nt.strip() and nt.startswith("ANESTEZJO")


def test_dotted_rows_unquoted_item26():  # "- i) lp. 9.3.2 i 9.3.3 otrzymują brzmienie: 9.3.2 …"
    b = _body("rozporzadzenie/2015/1944/par-001.md")
    e = _at(b, "- i) lp. 9.3.2 i 9.3.3 otrzymują")
    # lead-in "w załączniku nr 1 w części II wprowadza się …: 1) w tabeli 1": the table lies in part II (pl-effect/11)
    assert e["targets"] == [[("załącznik", "1"), ("część", "II"), ("tabela", "1"), ("lp.", "9.3.2,9.3.3")]]
    assert e.get("new_text_unquoted") is True and _txt(b, e["new_text_span"]).startswith("9.3.2")


def test_synthetic_lit_i_list():
    e = extract("w pkt 1 w lit. i i j wyrazy \u201ea\u201d zastępuje się wyrazami \u201eb\u201d;")["effects"][0]
    assert e["targets"] == [[("pkt", "1"), ("lit.", "i,j")]]


def test_synthetic_lit_capital_i():
    e = extract("w ust. 2 dodaje się lit. k oraz I w brzmieniu: \u201ek) x; l) y\u201d;")["effects"][0]
    assert e["targets"][0][-1] == ("lit.", "k,l")


def test_synthetic_from_to():
    e = extract("w załączniku nr 2 dodaje się lp. od 25 do 28 w brzmieniu: \u201e25 a 26 b 27 c 28 d\u201d;")["effects"][0]
    assert e["targets"][0][-1] == ("lp.", "25-28")


def test_synthetic_unquoted_ends_at_clause():
    b = "w załączniku: - w poz. 3 kolumna 2 otrzymuje brzmienie: 12,50 - w poz. 4 kolumna 2 otrzymuje brzmienie: 13,00"
    es = extract(b)["effects"]
    assert [_txt(b, e["new_text_span"]) for e in es] == ["12,50", "13,00"]
    assert all(e.get("new_text_unquoted") for e in es)


def test_title_act_cases():
    a, basis = adapter.title_act("Rozporządzenie w sprawie zmiany rozporządzenia z dnia 6 lutego 1928 r. o x")
    assert basis == "title" and a["date"] == "1928-02-06"
    assert adapter.title_act("Ustawa o zmianie ustawy o podatku rolnym oraz niektórych innych ustaw") == (None, "unresolved")
    assert adapter.title_act("Rozporządzenie zmieniające rozporządzenie w sprawie egzaminu") == (None, "unresolved")
    assert adapter.title_act("Ustawa o podatku rolnym") == (None, None)


def test_effect_rows_unresolved_title():
    rows = adapter.effect_rows("t", "n", "h", 0, "Art. 5 skreśla się.", "Ustawa o zmianie niektórych ustaw")
    assert rows and rows[0]["ext"].get("act_unresolved") is True and "act" not in rows[0]["ext"]
    rows = adapter.effect_rows("t", "n", "h", 0, "Art. 5 skreśla się.", "Ustawa o podatku rolnym")
    assert "act_unresolved" not in rows[0]["ext"] and "act" not in rows[0]["ext"]


# pl-effect/6: regressions seen in the full-pass diff of pl-effect/5 against pl-effect/4

def _all(t):
    return [(t[e["action_span"][0]:e["action_span"][1]], e["targets"]) for e in extract(t)["effects"]]


def test_titled_part_inside_row_keeps_row():  # w lp. 32: - 1) w części „…” w kolumnie 4 w pkt 3 …
    t = ("W rozporządzeniu Ministra Zdrowia z dnia 22 listopada 2013 r. w sprawie świadczeń (Dz. U. z 2016 r. poz. 694) "
         "w załączniku nr 4 w lp. 32:\n- 1) w części „Organizacja udzielania świadczeń” w kolumnie 4 w pkt 3 kropkę "
         "zastępuje się średnikiem i dodaje się pkt 4 w brzmieniu: „4) zapewnienie.”;\n- 2) w części „Pozostałe "
         "wymagania” w kolumnie 4 pkt 1-4 otrzymują brzmienie: „1) tekst”.")
    r = _all(t)
    assert r[0][1] == [[("załącznik", "4"), ("lp.", "32"), ("część", "Organizacja udzielania świadczeń"),
                        ("kolumna", "4"), ("pkt", "3")]]
    assert r[2][1] == [[("załącznik", "4"), ("lp.", "32"), ("część", "Pozostałe wymagania"), ("kolumna", "4"),
                        ("pkt", "1-4")]]


def test_titled_part_in_cell_and_sibling_letter():  # w lp. 26 w kolumnie 3: - b) w części „…” w pkt 1 w lit. e … dodaje się lit. f
    t = ("W rozporządzeniu Ministra Zdrowia z dnia 22 listopada 2013 r. w sprawie świadczeń (Dz. U. z 2016 r. poz. 694) "
         "w załączniku nr 3 w części I wprowadza się następujące zmiany:\n- 1) w lp. 26 w kolumnie 3:\n  - a) część "
         "„Organizacja udzielania świadczeń” otrzymuje brzmienie: „1) tekst”,\n  - b) w części „Wyposażenie w sprzęt” "
         "w pkt 1 w lit. e średnik zastępuje się przecinkiem i dodaje się lit. f w brzmieniu: „f) stanowisko”;")
    r = _all(t)
    row = [("załącznik", "3"), ("część", "I"), ("lp.", "26"), ("kolumna", "3")]
    assert r[0][1] == [row + [("część", "Organizacja udzielania świadczeń")]]
    assert r[2][1] == [row + [("część", "Wyposażenie w sprzęt"), ("pkt", "1"), ("lit.", "f")]]


def test_titled_part_under_paragraph():  # w § 1: - 1) część „18. …” otrzymuje brzmienie
    t = ("W rozporządzeniu Ministra Finansów z dnia 4 grudnia 2009 r. w sprawie klasyfikacji (Dz. U. z 2014 r. poz. 413) "
         "w § 1:\n- 1) część „18. Budownictwo” otrzymuje brzmienie: „18. Budownictwo i mieszkalnictwo”;")
    assert _all(t)[0][1] == [[("§", "1"), ("część", "18. Budownictwo")]]


def test_part_above_row_unchanged():  # w części „Grupa A” w tabeli uchyla się lp. 6
    t = ("W rozporządzeniu Ministra Zdrowia z dnia 1 lipca 2013 r. w sprawie X (Dz. U. poz. 1) w załączniku nr 2 "
         "w części „Grupa A” w tabeli uchyla się lp. 6.")
    assert _all(t)[0][1] == [[("załącznik", "2"), ("część", "Grupa A"), ("lp.", "6")]]


def test_unquoted_text_ends_at_next_list_item():  # "b) lp. 243 otrzymuje brzmienie: 243 …\n\nc) lp. 256 otrzymuje"
    t = ("W rozporządzeniu Rady Ministrów z dnia 27 grudnia 2013 r. w sprawie Tablicy (Dz. U. z 2022 r. poz. 1988) "
         "wprowadza się następujące zmiany:\n- 1) w załączniku nr 1 do rozporządzenia:\n  - a) lp. 237 i 238 otrzymują "
         "brzmienie:\n\na) lp. 237 i 238 otrzymują brzmienie: 237 147,975 STAŁA 238 148,00 RUCHOMA\n\nb) lp. 243 "
         "otrzymuje brzmienie: 243 151,775 STAŁA\n\nc) lp. 256 otrzymuje brzmienie: 256 157,950 STAŁA\n")
    r = _all(t)
    assert [x[1][0][-1] for x in r[-2:]] == [("lp.", "243"), ("lp.", "256")]
    e = extract(t)["effects"][-2]
    assert t[e["new_text_span"][0]:e["new_text_span"][1]] == "243 151,775 STAŁA"
