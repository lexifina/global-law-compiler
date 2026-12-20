"""FLAG-60105 second part: the two CAML addresses that were 'not recognised' are Statutes chapters of
an extraordinary session (urn:caml:statutes1952x1:CHP195210017 = Chapter 17 of the First Extraordinary
Session of the Statutes of 1952, held in united-states-california-law 2026-chapter-0509 source text).
Every CAML statutes address is now read with its session; no address is left unrecognised."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.publisher import sources

CA = "united-states-california-law"
XS = "urn:caml:statutes1952x1:CHP195210017:caml#xpointer(%2Fcaml%3AMeasureDoc)"


def r(u, held=(), own="w:us-ca/CA-2026-0-CHP-509"):
    return sources.resolve(CA, u, set(held), own)


def test_extraordinary_session_recognised_not_held():
    x = r(XS)
    assert x["resolution"] == "not_held", x
    assert "not recognised" not in x.get("explanation", "")


def test_extraordinary_session_resolves_to_its_own_work():
    x = r(XS, held={"w:us-ca/CA-1952-1-CHP-17"})
    assert x == dict(resolution="resolved", target_instrument="w:us-ca/CA-1952-1-CHP-17")
    # the regular-session chapter of the same number is a different work
    assert r(XS, held={"w:us-ca/CA-1952-0-CHP-17"})["resolution"] == "not_held"


def test_regular_session_unchanged():
    u = "urn:caml:statutes2026:CHP202600019:caml#xpointer(x)"
    assert r(u, held={"w:us-ca/CA-2026-0-CHP-19"}) == dict(resolution="resolved", target_instrument="w:us-ca/CA-2026-0-CHP-19")
    assert r("urn:caml:statutes2026:CHP202600509:caml")["resolution"] == "self"
    assert r("urn:caml:statutes2001:CHP200100171:caml")["resolution"] == "not_held"


def test_inconsistent_forms_stay_unrecognised():
    # year in the chapter differs from the volume, or session digit differs from x<n>: never guessed
    assert r("urn:caml:statutes1952x1:CHP195200017:caml")["resolution"] == "ambiguous"
    assert r("urn:caml:statutes1953:CHP195200017:caml")["resolution"] == "ambiguous"
    assert r("urn:caml:statutes1952:CHP195210017:caml")["resolution"] == "ambiguous"
