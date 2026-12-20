"""Amendment effect records (pl-effect/1): operation, acting act, target path, anchor.
Effects are records only: extract() never changes any text."""
import json, pathlib
import pytest
from pl_prov import effects as E

FIX = pathlib.Path(__file__).resolve().parent / "fixtures"
PROTO = json.loads((FIX / "prototype30.json").read_text())


def _fmt(e):
    t = " | ".join(" ".join(f"{k} {l}" for k, l in p) for p in e["targets"])
    a = " ".join(f"{k} {l}" for k, l in (e.get("anchor") or []))
    return [e["action"], t, a]


@pytest.mark.parametrize("row", PROTO, ids=[str(r["n"]) for r in PROTO])
def test_prototype30(row):
    r = E.extract(row["text"])
    exp = row["expect"]
    assert r["effects"], "no effect found"
    first = r["effects"][0]
    assert (first["act"] or {}).get("date") == exp["act_date"]
    assert bool(first.get("whole_act")) == exp["whole_act"]
    got = [_fmt(e) for e in r["effects"][:len(exp["effects"])]]
    assert got == exp["effects"]


def test_never_applies():
    for row in PROTO[:10]:
        before = row["text"]
        r = E.extract(before)
        assert row["text"] == before
        for e in r["effects"]:
            assert "new_text" not in e and "applied" not in e
            a, b = e["action_span"]
            assert 0 <= a < b <= len(before)
            if e.get("new_text_span"):
                s, t = e["new_text_span"]
                if e.get("punctuation"):
                    # punctuation substitution: the span is the mark word (e.g. "średnikiem")
                    assert before[s].isalpha() and e["punctuation"]["new"] in ".,;:"
                elif e.get("new_text_unquoted"):
                    # wording written without quotes after "brzmienie:" / "dodaje się": flagged, trimmed
                    assert not before[s].isspace() and not before[t - 1].isspace() and s < t
                else:
                    assert before[s] == E.OPEN


def test_mask_quotes_nested_and_unclosed():
    s = "a „x „y” z” b „open"
    m, spans = E.mask_quotes(s)
    assert len(m) == len(s)
    assert spans == [(2, 11), (14, len(s))]
    assert m[:2] == "a " and m[11:14] == " b "


def test_chapter_plural_and_ranges():
    t = ("W ustawie z dnia 6 czerwca 1997 r. - Kodeks karny (Dz. U. Nr 88, poz. 553) "
         "po rozdziale 66 dodaje się rozdziały 66a i 66b w brzmieniu: „Rozdział 66a …”.")
    e = E.extract(t)["effects"][0]
    assert _fmt(e) == ["insert", "rozdział 66a,66b", "rozdział 66"]
    assert e["act"]["date"] == "1997-06-06"
    t2 = ("W ustawie z dnia 21 sierpnia 1997 r. o ochronie zwierząt (Dz. U. Nr 111, poz. 724) "
          "po art. 24 dodaje się art. 24a–24g w brzmieniu: „Art. 24a. …”.")
    assert _fmt(E.extract(t2)["effects"][0]) == ["insert", "art. 24a-24g", "art. 24"]


def test_preposition_is_not_label():
    t = ("W ustawie z dnia 10 maja 2018 r. o Porcie (Dz. U. poz. 1) w art. 5 w ust. 2 "
         "uchyla się pkt 3.")
    e = E.extract(t)["effects"][0]
    assert _fmt(e) == ["repeal", "art. 5 ust. 2 pkt 3", ""]


def test_whole_act_repeal():
    t = "Traci moc ustawa z dnia 15 marca 1933 r. o zbiórkach publicznych (Dz. U. Nr 22, poz. 162)."
    e = E.extract(t)["effects"][0]
    assert e["action"] == "repeal" and e["whole_act"] and e["act"]["date"] == "1933-03-15"
