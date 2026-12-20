"""Regression tests for FLAG-60105 (USLM note calls are anchors, never citations) and coach 50154
(AKN Senate amendment closing designation <p><art><numart>Art. N</numart></art></p>)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests")); sys.path.insert(0, ROOT)
from compiler.frontends.publisher import adapter as Ad, profiles as Pr, sources, run as R
from compiler.tests.publisher.test_adapter import _akn_kinds, AKN_NS, _reachable


def _uslm_rows(body):
    from compiler.ids import keys as K
    xml = ('<courtRules xmlns="http://xml.house.gov/schemas/uslm/1.0"><courtRule><num>Rule 1.</num>'
           '<heading> Scope.</heading><content>%s</content></courtRule></courtRules>' % body).encode()
    out = {}
    rec = dict(id="t/1", work="w:us/t1", expression="w:us/t1@2024", original_url="https://example.invalid/t1",
               holding="test", path="t1.xml", licence=None, retrieved_at=None, stated=None, revision="0" * 40,
               ref_fn=lambda t, held: sources.resolve("united-states-code-law", t, held, "w:us/t1"))
    tid, st = Ad.emit(out, rec, xml, Pr.USLM, set(), _keys(), "dev")
    return out, st


def _keys():
    return R.keys if hasattr(R, "keys") else __import__("compiler.frontends.publisher.idkeys", fromlist=["x"])


FN = ('In these rules <ref class="footnoteRef" idref="fn1">1</ref><note type="footnote" id="fn1"><num>1</num> So in '
      'original.</note> a state includes a district.')


def test_uslm_footnote_call_is_anchor_not_citation():
    out, st = _uslm_rows(FN)
    assert not out.get("reference"), out.get("reference")
    an = out.get("anchor", [])
    assert len(an) == 1, an
    a = an[0]
    nodes = {n["node_key"]: n for n in out["node"]}
    assert nodes[a["note"]]["kind"] == "editorial" and nodes[a["note"]]["ext"]["element"] == "note", nodes[a["note"]]
    assert a["host"] in nodes and a["mark_raw"] == "1", a
    th, s, e = a["span"]
    assert out["_blobs"][th][s:e] == b"1"


def test_uslm_href_ref_still_citation():
    out, st = _uslm_rows('See <ref href="/us/pl/118/34">Public Law 118-34</ref>.' )
    assert len(out.get("reference", [])) == 1 and not out.get("anchor"), out.get("reference")


def test_uslm_idref_without_target_not_cited():
    # an idref naming no element of the file: neither a citation nor an anchor, counted in the stats
    out, st = _uslm_rows('x <ref class="footnoteRef" idref="fn9">9</ref> y')
    assert not out.get("reference") and not out.get("anchor") and st.get("anchor_unresolved") == 1, st


def test_akn_amendment_art_designation():
    k = _akn_kinds('<akomaNtoso %s><amendment><amendmentBody><amendmentContent><p>Sopprimere il comma 3.</p>'
                   '<p align="center"><art><numart>Art. 3</numart></art></p></amendmentContent></amendmentBody>'
                   '</amendment></akomaNtoso>' % AKN_NS)
    assert not any(x == "unparsed" for x, _ in k), k
    assert ("heading", None) in k, k


def test_akn_art_negative_controls():
    # same element in other shapes stays unparsed (no global alias of art to article)
    cases = ['<bill><body><article><num>Art. 1</num><content><p>a <art><numart>Art. 2</numart></art></p></content>'
             '</article></body></bill>',                                   # outside amendment text
             '<amendment><amendmentBody><amendmentContent><p><art>Art. 2</art></p></amendmentContent>'
             '</amendmentBody></amendment>',                               # no numart child
             '<amendment><amendmentBody><amendmentContent><art><numart>Art. 2</numart></art>'
             '</amendmentContent></amendmentBody></amendment>']            # not under a p
    for c in cases:
        k = _akn_kinds('<akomaNtoso %s>%s</akomaNtoso>' % (AKN_NS, c))
        assert any(x == "unparsed" for x, _ in k), (c, k)


def test_akn_senato_17_00992700_held():
    name = "italy-law-senate-akn"
    if not _reachable(name):
        print("skip", name); return
    rows = sources.manifest(name)
    i = [j for j, r in enumerate(rows) if r["path"].endswith("/00992700-em.akn.xml")]
    assert len(i) == 1
    b, stats, att, _ = R.build(name, 0, "dev", rows=[rows[i[0]]])
    assert stats[0]["unparsed"] == 0 and stats[0]["sha_ok"], stats
    heads = [n for n in b.rows("node") if n["kind"] == "heading" and n.get("ext", {}).get("element") == "art"]
    assert len(heads) == 1, heads


def test_uslm_rules_held_no_noaddr():
    name = "united-states-code-law"
    if not _reachable(name):
        print("skip", name); return
    b, stats, att, _ = R.build(name, 0, "dev", rows=sources.manifest(name))
    refs = b.rows("reference")
    assert not [r for r in refs if not r.get("uri")], "reference without address"
    # 31 footnote calls in the five rules files. Their notes sit next to the call, also inside a leaf
    # (heading 5, editorial note 5): a note inside a leaf is lifted out into an editorial sibling
    # (FLAG-10219), so 30 tie to a note node. One note sits inside a num label (a designation, no
    # node): counted as unresolved by kind "label", never cited.
    na = len(b.rows("anchor"))
    nu = sum(s.get("anchor_unresolved", 0) for s in stats)
    assert (na, nu) == (30, 1), (na, nu)
    by = {}
    for s in stats:
        for k, v in (s.get("anchor_unresolved_by") or {}).items():
            by[k] = by.get(k, 0) + v
    assert by == {"label": 1}, by
    assert all(a["note"].startswith("n:") for a in b.rows("anchor"))
