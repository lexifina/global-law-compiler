"""A complete ECLI remains a decision citation regardless of the citing court."""
from compiler.frontends.courts.families import jx, family


def test_explicit_ecli():
    for court in ('de-bgh','br-stj'):
        s='ECLI:EU:C:2020:1'
        rows=jx.extract('é — '+s,family(court))['citations']
        assert [(x['type'],x['raw']) for x in rows]==[('case',s)]


def test_ecli_terminal_dot_and_internal_dot():
    s = "ECLI:NL:RVS:2019:1234"
    t = "Zie " + s + ". En ECLI:DE:BGH:2020:010120UIIZR1.19.0 verder."
    for court in ("nl-rvs", "de-bgh", "br-stj", "pt-stj", "ch-bger"):
        rows = jx.extract(t, family(court) or {"rules": []})["citations"]
        raws = [x["raw"] for x in rows if x["type"] == "case" and x["raw"].startswith("ECLI")]
        assert raws == [s, "ECLI:DE:BGH:2020:010120UIIZR1.19.0"], (court, raws)


def test_no_ecli_negative_control():
    rows = jx.extract("ECLI ist nicht genannt; ECLI:X:1 ist unvollständig.", family("de-bgh"))["citations"]
    assert not [x for x in rows if x["raw"].startswith("ECLI")]


def test_exact_duplicates_once():
    s = "ECLI:DE:BGH:2020:010120UIIZR1.19.0"
    rows = jx.extract("Vgl. " + s + " (Rn. 3)", family("de-bgh"))["citations"]
    assert len([x for x in rows if (x["start"], x["end"]) == (5, 5 + len(s))]) == 1
