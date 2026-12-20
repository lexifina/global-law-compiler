"""FLAG-30119: a USLM absolute identifier need not select one occurrence. Every occurrence is kept as an
identifier row (document, expression, element, role, node and source intervals); a value seen more than once is
marked needs_disambiguation on every row and node; lookups return all rows; no first-hit or leaf fallback."""
import os, sys
import pytest
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests")); sys.path.insert(0, ROOT)
from compiler.frontends.publisher import adapter as Ad, profiles as Pr, sources
from compiler.tests.publisher.test_flags import _keys

NS = "http://xml.house.gov/schemas/uslm/1.0"
CIVIL = "/us/usc/t28a/courtRules/Civil/rule1"


def _emit(xml, path="t1.xml"):
    out = {}
    rec = dict(id="t/1", work="w:us/t1", expression="w:us/t1@2024", original_url="https://example.invalid/t1",
               holding="test", path=path, licence=None, retrieved_at=None, stated=None, revision="0" * 40,
               ref_fn=lambda t, held: sources.resolve("united-states-code-law", t, held, "w:us/t1"))
    tid, st = Ad.emit(out, rec, xml, Pr.USLM, set(), _keys(), "dev")
    return out, st


def _rule(n, ident):
    return ('<courtRule identifier="%s"><num>Rule %d.</num><heading> Scope.</heading><content>Text %d.</content>'
            '</courtRule>' % (ident, n, n))


SYN = ('<courtRules xmlns="%s" identifier="/us/usc/t28a/courtRules">%s%s%s</courtRules>'
       % (NS, _rule(1, CIVIL), _rule(2, "/us/usc/t28a/courtRules/Civil/rule2"), _rule(1, CIVIL))).encode()


def test_repeated_identifier_keeps_every_occurrence():
    out, st = _emit(SYN)
    rows = out["identifier"]
    hit = Ad.identifier_lookup(rows, CIVIL)
    assert len(hit) == 2
    assert {r["status"] for r in hit} == {"needs_disambiguation"} and {r["occurrences"] for r in hit} == {2}
    assert len({r["node_key"] for r in hit}) == 2 and len({tuple(r["source"]) for r in hit}) == 2
    assert all(r["kind"] == "provision" and r["element"] == "courtRule" for r in hit)
    tid = out["tree"][0]["tree_id"]
    exp = out["rendition"][0]["expression"]
    assert all(r["tree_id"] == tid and r["work"] == "w:us/t1" and r["expression"] == exp for r in hit)
    nodes = {n["node_key"]: n for n in out["node"]}
    for r in hit:
        x = nodes[r["node_key"]]["ext"]
        assert x["official_identifier"] == CIVIL and x["identifier_ambiguous"] == 2
        # the identifier is never the provision key or candidate
        assert "provision_key" not in nodes[r["node_key"]] and x["provision_candidate"] != CIVIL
    # source intervals point at the two elements' bytes
    for r in hit:
        assert SYN[r["source"][0]:r["source"][1]].startswith(b'<courtRule identifier="%s"' % CIVIL.encode())
    one = Ad.identifier_lookup(rows, "/us/usc/t28a/courtRules/Civil/rule2")
    assert len(one) == 1 and one[0]["status"] == "unique" and one[0]["occurrences"] == 1
    assert "identifier_ambiguous" not in nodes[one[0]["node_key"]]["ext"]
    assert st["identifiers"] == 4 and st["identifiers_ambiguous"] == 1


def test_unknown_identifier_has_no_fallback():
    out, _ = _emit(SYN)
    assert Ad.identifier_lookup(out["identifier"], CIVIL + "/a") == []
    assert Ad.identifier_lookup(out["identifier"], "/us/usc/t28a/courtRules/Civil") == []


def test_foreign_identifier_gets_no_row():
    xml = ('<courtRules xmlns="%s">%s<x:courtRule xmlns:x="urn:other" identifier="%s"><num>Rule 9.</num>'
           '</x:courtRule></courtRules>' % (NS, _rule(1, CIVIL), CIVIL)).encode()
    out, _ = _emit(xml)
    hit = Ad.identifier_lookup(out["identifier"], CIVIL)
    assert len(hit) == 1 and hit[0]["status"] == "unique"


def test_profiles_without_identifier_emit_no_rows():
    assert Pr.USLM.IDENT == "identifier"
    assert all(getattr(p, "IDENT", None) is None for k, p in Ad.PROFILES.items() if p is not Pr.USLM)


def _civil_path():
    root = sources.COLLECTIONS["united-states-code-law"]["root"]
    for p in (os.path.join(root, "bulk", "federal-rules-of-civil-procedure.xml"),):
        if os.path.exists(p):
            return p
    return None


@pytest.mark.skipif(_civil_path() is None, reason="held Civil rules file not on this host")
def test_held_civil_rule1_two_occurrences():
    data = open(_civil_path(), "rb").read()
    out, st = _emit(data, path="bulk/federal-rules-of-civil-procedure.xml")
    hit = Ad.identifier_lookup(out["identifier"], CIVIL)
    assert len(hit) >= 2, [(r["element"], r["source"]) for r in hit]
    assert all(r["status"] == "needs_disambiguation" and r["occurrences"] == len(hit) for r in hit)
    assert len({tuple(r["source"]) for r in hit}) == len(hit)
    print("civil rule1 occurrences", [(r["element"], r["kind"], r["source"][0]) for r in hit],
          "ambiguous values", st.get("identifiers_ambiguous"), "of", len({r["identifier"] for r in out["identifier"]}))
