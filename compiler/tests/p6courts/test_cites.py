"""Citation finder regressions (FLAG-20145, FLAG-20146)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from compiler.frontends.p6courts import cites

COURTS = ("fr-cass", "pl-nsa", "de-bverwg", "nl-hr")


def test_party_mention_is_plain_citation():
    for court, text in [("fr-cass", "Le demandeur mentionne l’article 2 du code civil."),
                        ("pl-nsa", "Strona powołuje art. 2 k.c."),
                        ("de-bverwg", "Die Partei erwähnt § 2 BGB."),
                        ("nl-hr", "De partij noemt artikel 6:162 BW.")]:
        assert [r[2] for r in cites.find(court, text)] == ["citation"], court


def test_no_legal_basis_role_in_gen1():
    for court in COURTS:
        for t in ("art. 2", "§ 2 BGB", "article 2 du code civil", "artikel 2 BW"):
            assert all(r[2] == "citation" for r in cites.find(court, t))


def test_ecli_terminal_stop_dropped_internal_kept():
    for court in COURTS:
        text = "ECLI:EU:C:2024:AB.CD."
        assert cites.find(court, text) == [(0, len(text) - 1, "citation", "decision", "ecli")], court
        text = "zie ECLI:NL:HR:2020:1234."
        r = cites.find(court, text)
        assert r and text[r[0][0]:r[0][1]] == "ECLI:NL:HR:2020:1234", court


def test_reporter_abbreviation_kept():
    r = cites.find("pl-nsa", "art. 145 § 1 pkt 1 lit. c p.p.s.a.")
    assert r and r[0][1] == len("art. 145 § 1 pkt 1 lit. c p.p.s.a.")


def test_ecli_mixed_case_court_code():
    t = "ECLI:DE:BVerwG:2021:120321U3C1.20.0."
    for court in COURTS:
        r = cites.find(court, t)
        assert r and t[r[0][0]:r[0][1]] == t[:-1] and r[0][3:] == ("decision", "ecli"), court
