"""FLAG-10223: two holdings may reuse a relative path and the same words; each tree names its own work and
each rendition is its own (never one rendition shared by two works)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.publisher import adapter, profiles, idkeys

DATA = (b"<courtRules xmlns=\"http://xml.house.gov/schemas/uslm/1.0\"><courtRule>"
        b"<num>Rule 1.</num><content>Scope.</content></courtRule></courtRules>")


def _emit(second):
    out = {}
    for name, rel in (("a", "same.xml"), ("b", second)):
        rec = dict(id=name, work="w:us/" + name, expression="2024", original_url="https://example.invalid/" + name,
                   holding=name, path=rel, licence="test", retrieved_at=None, revision="0" * 40,
                   stated=None, ref_fn=lambda *args: None)
        adapter.emit(out, rec, DATA, profiles.USLM, set(), idkeys, "dev")
    return out


def test_same_and_other_path():
    for second in ("same.xml", "other.xml"):
        out = _emit(second)
        trees, rends = out["tree"], out["rendition"]
        assert len({t["tree_id"] for t in trees}) == 2
        assert len({r["rendition_id"] for r in rends}) == 2, second
        for t, w in zip(trees, ("w:us/a", "w:us/b")):
            assert t["work"] == w
            assert {r["work"] for r in rends if r["rendition_id"] == t["rendition"]} == {w}
        assert len({a["acquisition_id"] for a in out["acquisition"]}) == 2


def test_tree_id_from_its_own_work():
    out = _emit("same.xml")
    for t in out["tree"]:
        r = [x for x in out["rendition"] if x["rendition_id"] == t["rendition"]][0]
        assert t["tree_id"] == idkeys.tree_id(t["work"], r["expression"], r["rendition_id"], t["build_spec"]["digests"])
        assert r["rendition_id"] == idkeys.rendition_id(r["expression"], r["text"], t["build_spec"].get("parser") or
                                                        adapter.parser_name(profiles.USLM), t["work"])
