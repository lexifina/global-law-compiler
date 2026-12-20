"""FLAG-60111: references resolved where the build can say something (not_held with the act named), else
ambiguous with an explanation; never a target outside the held works; a coverage gap is never a fault."""
import json, pathlib, sys
import pytest
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "compiler" / "tests"))
sys.path.insert(0, str(ROOT / "compiler" / "frontends"))
from p6courts import resolve, run  # noqa: E402
import test_p6  # noqa: E402


@pytest.mark.parametrize("court,span,act", [
    ("pl-nsa", "art. 10 k.p.a.", "index pl ustawa/1960/168"),
    ("pl-nsa", "art. 145 § 1 pkt 1 lit. a p.p.s.a.", "index pl ustawa/2002/1270"),
    ("pl-nsa", "art. 56 § 2 k.k.s.", "index pl ustawa/1999/930"),
    ("pl-nsa", "art. 2 Konstytucji RP", "index pl konstytucja/1997/483"),
    ("fr-cass", "article 1147 du code civil", "index fr codes/code-civil"),
    ("fr-cass", "article L. 1234-1 du code du travail", "index fr codes/code-du-travail"),
    ("pl-nsa", "art. 15 o.p.", "index pl ustawa/1997/926"),
    ("fr-cass", "article 1014 du code de procédure civile", "index fr codes/code-de-procedure-civile"),
    ("fr-cass", "articles 1134\u00a0et 1147 du code\u00a0civil", "index fr codes/code-civil"),
    ("fr-cass", "article 1741 du code général des impôts", "index fr codes/code-general-des-impots-cgi"),
    ("de-bverwg", "§ 113 Abs. 1 Satz 1 VwGO", "index de bund/gesetze/vwgo"),
    ("de-bverwg", "§ 34 BauGB", "index de bund/gesetze/bbaug"),
])
def test_identified_act(court, span, act):
    res, why, work = resolve.resolve3(court, "legislation", span)
    assert act in why and "fault" not in why
    if work:    # a held tree: resolved to that work, which is in the corpus given to the validator
        assert res == "resolved" and work in resolve.held_works()
    else:
        assert res == "not_held"


@pytest.mark.parametrize("court,span,work", [
    ("pl-nsa", "art. 10 k.p.a.", "leg:pl/du/1960/168"),
    ("pl-nsa", "art. 145 § 1 pkt 1 lit. a p.p.s.a.", "leg:pl/du/2002/1270"),
    ("pl-nsa", "art. 2 Konstytucji RP", "leg:pl/du/1997/483"),
    ("fr-cass", "article 1147 du code civil", "w:n:fr/codes/code-civil"),
    ("fr-cass", "articles 1134\u00a0et 1147 du code\u00a0civil", "w:n:fr/codes/code-civil"),
    ("fr-cass", "article 1014 du code de procédure civile", "w:n:fr/codes/code-de-procedure-civile"),
])
def test_held_tree_resolved(court, span, work):
    """FLAG-60111: an act whose tree is held in the store is resolved to that work."""
    res, why, ti = resolve.resolve3(court, "legislation", span)
    assert (res, ti) == ("resolved", work) and "tree held in store" in why
    assert resolve.resolve(court, "legislation", span) == (res, why)


def test_no_tree_stays_not_held():
    for court, span in (("pl-nsa", "art. 15 o.p."), ("fr-cass", "article L. 1 du code du travail"),
                        ("fr-cass", "article 1741 du code général des impôts"), ("de-bverwg", "§ 34 BauGB"),
                        ("nl-hr", "artikel 3:40 BW")):
        res, why, ti = resolve.resolve3(court, "legislation", span)
        assert res == "not_held" and ti is None, (span, res, ti)


def test_held_works_are_store_works():
    w = resolve.held_works()
    assert len(w) == 66 + 12
    assert all(x.startswith(("w:n:fr/codes/", "leg:pl/du/")) for x in w)
    assert not any(x.endswith(t) for x in w for t in resolve.FR_NO_TREE)


@pytest.mark.parametrize("court,span", [
    ("pl-nsa", "art. 12"), ("pl-nsa", "art. 5 ustawy z dnia 3 lutego"), ("fr-cass", "article 12"),
    ("de-bverwg", "§ 4 Abs. 2"), ("nl-hr", "artikel 81 lid 1"),
])
def test_no_act_stays_ambiguous(court, span):
    assert resolve.resolve(court, "legislation", span) == ("ambiguous", resolve.NO_ACT)


def test_names_only_and_laws():
    assert resolve.resolve("nl-hr", "legislation", "artikel 3:40 BW")[0] == "not_held"
    assert "Burgerlijk Wetboek" in resolve.resolve("nl-hr", "legislation", "artikel 3:40 BW")[1]
    assert resolve.resolve("de-bverwg", "legislation", "Art. 3 GG")[0] == "not_held"
    r = resolve.resolve("fr-cass", "legislation", "loi n° 91-650 du 9 juillet 1991")
    assert r[0] == "not_held" and "91-650" in r[1]
    assert resolve.resolve("fr-cass", "legislation", "article 3 du code inconnu des choses")[0] == "not_held"


def test_decision_lookup_deferred_ambiguous():
    # no holdings lookup across bundles in this build: a cited decision is never asserted absent
    assert resolve.resolve("fr-cass", "decision", "pourvoi n° 12-34.567") == ("ambiguous", resolve.DECISION)
    assert resolve.resolve("nl-hr", "decision", "ECLI:NL:HR:1994:6") == ("ambiguous", resolve.DECISION)


def test_fr_territorial_code_not_national():
    for t in ("article 5 du code de procédure civile de la Polynésie française",
              "article 5 du code de procédure civile de Nouvelle-Calédonie",
              "article 5 du code de procédure civile de la Nouvelle-Calédonie"):
        r = resolve.resolve("fr-cass", "legislation", t)
        assert r[0] == "not_held", (t, r)
        assert "not in index fr" in r[1] and "codes/code-de-procedure-civile" not in r[1], (t, r)
    nat = resolve.resolve("fr-cass", "legislation", "article 5 du code de procédure civile")
    terr = resolve.resolve("fr-cass", "legislation", "article 5 du code des communes de la Nouvelle-Calédonie")
    assert "codes/code-de-procedure-civile;" in nat[1], nat
    assert "codes/code-des-communes-de-la-nouvelle-caledonie;" in terr[1], terr


CITES = {"fr-cass": "Vu l'article 1147 du code civil et l'article 12 ainsi que Cass. civ. 1, 12 mars 2003, n° 01-12.345 ;\n",
         "pl-nsa": "Zarzut naruszenia art. 145 § 1 pkt 1 lit. a p.p.s.a. oraz art. 12 jest chybiony, sygn. akt II FSK 12/19.\n",
         "de-bverwg": "Nach § 113 Abs. 1 Satz 1 VwGO und § 4 Abs. 2 (BVerwG 3 C 12.19) ist das so.\n",
         "nl-hr": "Het middel klaagt over artikel 3:40 BW en artikel 81 lid 1 (ECLI:NL:HR:2019:123).\n"}


def test_pipeline_resolutions_pass_harness(tmp_path, monkeypatch):
    record = run.record
    def fixture_record(court, row):
        rec = record(court, row)
        if not (rec.get("commit") or rec.get("release")):
            rec["release"] = "synthetic-fixture-v1"
        return rec
    monkeypatch.setattr(run, "record", fixture_record)
    items = []
    for court, text, mark in test_p6.CASES:
        i = text.index(mark) if mark in text else 0
        cut = text.rfind("\n\n", 0, i) + 2 if text.rfind("\n\n", 0, i) > 0 else 0
        text = text[:cut] + CITES[court] + "\n" + text[cut:]
        hd = tmp_path / court
        hd.mkdir(exist_ok=True)
        n = "%s-%d" % (court, len(items))
        (hd / (n + ".txt")).write_text(text, encoding="utf-8")
        typ = {"fr-cass": "ARRET", "nl-hr": "", "pl-nsa": "Wyrok NSA", "de-bverwg": "B"}[court]
        items.append((court, str(hd), test_p6._row(n, n + ".txt", typ, "2020-01-02")))
    d = tmp_path / "s00"
    outcome, checks = run.build_shard(items, "test", str(d))
    assert all(ok for _, _, ok in checks.values()), {k: v for k, v in checks.items() if not v[2]}
    refs = [json.loads(l) for l in open(d / "tables" / "reference.jsonl")]
    got = {r["resolution"] for r in refs}
    assert {"resolved", "not_held", "ambiguous"} <= got, got
    held = resolve.held_works()
    for r in refs:
        assert not r.get("target_decision") and not r.get("fault")
        assert r["explanation"].strip() and "no resolver" not in r["explanation"]
        if r["resolution"] == "resolved":
            assert r["target_instrument"] in held
        else:
            assert not r.get("target_instrument")
    assert {r.get("target_instrument") for r in refs} >= {"w:n:fr/codes/code-civil", "leg:pl/du/2002/1270"}
    # negative: the same bundle without the held corpus, or with a target outside it, fails C05
    from glcv.bundle import Bundle
    from glcv.checks import run_all
    b = Bundle.load(str(d))
    c05 = lambda res: [x for x in res if x["check"] == "C05_references"][0]["ok"]
    assert c05(run_all(b, run.held_corpus())[0]) is True
    assert c05(run_all(b)[0]) is False
    for r in b.tables["reference"]:
        if r["resolution"] == "resolved":
            r["target_instrument"] = "w:n:fr/codes/code-not-held"
            break
    assert c05(run_all(b, run.held_corpus())[0]) is False
