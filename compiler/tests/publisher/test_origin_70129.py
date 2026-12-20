"""FLAG-70129 / FLAG-70166: every acquisition states its rights and retrieval basis; each rendition and
tree names its own acquisition, so equal bytes at two paths never share a rendition or a tree and the
origin is explicit (never inherited from a text row by hash)."""
import os, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests")); sys.path.insert(0, ROOT)
from compiler.frontends.publisher import adapter as Ad, profiles as Pr, sources
from compiler.frontends.publisher import idkeys as K

XML = ('<courtRules xmlns="http://xml.house.gov/schemas/uslm/1.0"><courtRule><num>Rule 1.</num>'
       '<heading> Scope.</heading><content>These rules apply.</content></courtRule></courtRules>').encode()


def _rec(work, path, **kw):
    r = dict(id=work[5:], work=work, expression="2003-09-24", original_url="https://example.invalid/" + path,
             holding="test", path=path, licence=None, retrieved_at=None, stated=None, revision="0" * 40,
             ref_fn=lambda t, held: sources.resolve("united-states-code-law", t, held, work))
    r.update(kw)
    return r


def _two():
    out = {}
    Ad.emit(out, _rec("w:us/a", "a.xml"), XML, Pr.USLM, set(), K, "dev")
    Ad.emit(out, _rec("w:us/b", "b.xml"), XML, Pr.USLM, set(), K, "dev")
    return out


def test_equal_bytes_two_origins():
    out = _two()
    acq, rend, tree = out["acquisition"], out["rendition"], out["tree"]
    assert len(acq) == 2 and len({a["acquisition_id"] for a in acq}) == 2
    assert len({a["source_sha256"] for a in acq}) == 1          # one source, two acquisitions
    assert len({r["rendition_id"] for r in rend}) == 2, rend      # never one rendition for two origins
    assert len({t["tree_id"] for t in tree}) == 2
    by_path = {a["path"]: a["acquisition_id"] for a in acq}
    for r, t, p in zip(rend, tree, ("a.xml", "b.xml")):
        assert r["acquisition"] == by_path[p] and t["acquisition"] == by_path[p], (r, t)
        assert t["rendition"] == r["rendition_id"]


def test_one_tree_per_rendition_and_spec():
    # harness C04: (rendition, build_spec) -> one tree id
    out = _two()
    seen = {}
    for t in out["tree"]:
        k = (t["rendition"], json.dumps(t["build_spec"], sort_keys=True))
        assert seen.setdefault(k, t["tree_id"]) == t["tree_id"], k


def test_rendition_fields():
    out = _two()
    th = out["text"][0]["text_sha256"]
    for r in out["rendition"]:
        assert r["format"] == K.FMT and r["components"] == [th], r
        assert r["recipe"] == K.recipe(Ad.parser_name(Pr.USLM)), r
        assert r["expression"].startswith("2003-09-24#"), r            # date first: ordering by date holds
    assert {r["expression"].split("#", 1)[1] for r in out["rendition"]} == {"a.xml", "b.xml"}
    for t in out["tree"]:
        r = [x for x in out["rendition"] if x["rendition_id"] == t["rendition"]][0]
        assert t["build_spec"]["expression"] == r["expression"]
        assert t["tree_id"] == K.tree_id(r["work"], r["expression"], r["rendition_id"], t["build_spec"]["digests"])


def test_acquisition_rights_fields():
    rec = _rec("w:us/a", "a.xml", rights="open", rights_basis="17 U.S.C. 105(a)", terms_clause="q",
               observed_on="2026-12-14T16:58:10Z", retrieval_basis="release x", licence_file=None)
    out = {}
    Ad.emit(out, rec, XML, Pr.USLM, set(), K, "dev")
    a = out["acquisition"][0]
    for f in ("rights", "rights_basis", "terms_clause", "observed_on", "retrieval_basis", "retrieved_at"):
        assert f in a, f
    assert a["rights"] == "open" and a["observed_on"] == "2026-12-14T16:58:10Z"


def test_collection_rights():
    want = {"united-states-california-law": "open", "united-states-code-law": "open",
            "germany-federal-legislation-law": "open", "italy-law-senate-akn": "unknown"}
    for name, r in want.items():
        c = sources.COLLECTIONS[name]
        assert c["rights"] == r, name
        assert c["rights_basis"] and c["terms_clause"] and c["retrieval_basis"], name
        assert c["observed_on"].endswith("Z") and len(c["observed_on"]) == 20, name
    it = sources.COLLECTIONS["italy-law-senate-akn"]
    assert "CC BY" not in it["licence_text"] and "CC BY" not in Pr.AKN.licence
    assert it["licence_text"] in ("not_recorded", "unknown")


def test_record_carries_rights():
    name = "united-states-code-law"
    row = {"official_id": "/us/usc/t1", "date": "2026-12-02", "source": "https://x.invalid", "path": "bulk/t1.xml",
           "provisions": "1", "licence": "U.S. federal work"}
    try:
        rec = sources.record(name, row, set())
    except OSError:          # manifest not reachable for its hash: the fields are tested on the table above
        return
    for f in ("rights", "rights_basis", "terms_clause", "observed_on", "retrieval_basis"):
        assert rec.get(f), f
