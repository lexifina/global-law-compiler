"""FLAG-70128: a parser never mints a provision key (IDENTITY.md, KEYS_PIN keys/1: only the resolver does).
Provision-like nodes carry an address-derived candidate in ext with an explicit pending status; no node
row has a top-level provision_key."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests")); sys.path.insert(0, ROOT)
from compiler.frontends.publisher import adapter as Ad, profiles as Pr, sources
from compiler.frontends.publisher import idkeys as K

XML = ('<courtRules xmlns="http://xml.house.gov/schemas/uslm/1.0"><courtRule><num>Rule 1.</num>'
       '<heading> Scope.</heading><content>These rules apply.</content></courtRule>'
       '<courtRule><num>Rule 2.</num><heading> Terms.</heading><content>A word.</content></courtRule>'
       '<courtRule><num>Rule 2.</num><heading> Terms.</heading><content>Again.</content></courtRule>'
       '</courtRules>').encode()
RESOLVER_SHAPE = re.compile(r"^p:[a-z2-7]{9,}$")


def _rows():
    out = {}
    rec = dict(id="t/1", work="w:us/t1", expression="2024-01-01", original_url="https://example.invalid/t1",
               holding="test", path="t1.xml", licence=None, retrieved_at=None, stated=None, revision="0" * 40,
               ref_fn=lambda t, held: sources.resolve("united-states-code-law", t, held, "w:us/t1"))
    Ad.emit(out, rec, XML, Pr.USLM, set(), K, "dev")
    return out


def test_no_parser_minted_provision_key():
    nodes = _rows()["node"]
    assert all("provision_key" not in n for n in nodes), [n["node_key"] for n in nodes if "provision_key" in n]


def test_candidates_pending():
    nodes = _rows()["node"]
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert len(prov) == 3, [n["kind"] for n in nodes]
    for n in prov:
        x = n.get("ext", {})
        assert x.get("provision_candidate", "").startswith("p:us-"), x
        assert not RESOLVER_SHAPE.match(x["provision_candidate"])
        assert x.get("identity_pending") in ("resolver_not_run", "address_collision"), x
    # the two "Rule 2." rules share an address: both are marked, the first is not silently preferred
    coll = [n for n in prov if n["ext"]["identity_pending"] == "address_collision"]
    assert len(coll) == 2, [n["ext"] for n in prov]


def test_candidate_only_on_provision_like_nodes():
    for n in _rows()["node"]:
        if "provision_candidate" in n.get("ext", {}):
            assert n["kind"] in ("provision", "paragraph", "point"), n["kind"]
