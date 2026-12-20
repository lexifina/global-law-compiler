"""Core identity keys (compiler.ids.keys at CORE_PIN) in courts2 output: root at the empty path,
children at [ord, ...]; tree key from the four build-spec digests; minted work and expression
keys; a rerun on the same input gives the same keys."""
import hashlib, json
from compiler.ids import keys as K
from compiler.ids.canon import is_key, is_minted
from compiler.frontends.courts2 import common, run as R
from compiler.tests.courts2.test_courts2 import TEXTS, rec
from glcv.checks import Index, run_all

h = lambda s: hashlib.sha256(s.encode()).hexdigest()


def test_verify4_vector():
    t = "t:5b46f3e8c4ee1d7cbdf3cf999a23bf1214c77d635f463642464d9f2f3727ca88"
    assert K.node_key(t, []) == "n:c1fef704f3f5332c1748db22ceefce207d6c429c82e1bcd00f4a5fc9406ce333"
    assert K.node_key(t, [1]) == "n:a3e008ee25c763c08356d8a0136d59654f6ce888f3bc6b4e01f6e6a00441da2d"


def test_tlacc_vector():
    r = K.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = K.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert K.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"


def built():
    recs = [rec(c, "%s-%d" % (c, i), TEXTS[c]) for c in sorted(TEXTS) for i in (1, 2)]
    out = []
    for c in sorted(TEXTS):
        b, stats = R.build_shard(c, [r for r in recs if r["court_id"] == c], "run-ids")
        out.append((b, stats))
    return out


def test_keys_recompute():
    for b, stats in built():
        ix = Index(b)
        assert b.manifest["key_spec"] == "identity/1@" + common.CORE_PIN
        rend = {r["rendition_id"]: r for r in b.rows("rendition")}
        for t in b.rows("tree"):
            r = rend[t["rendition"]]
            assert is_minted(t["work"], "work") and is_minted(r["expression"], "expression")
            bs = {k: v for k, v in t["build_spec"].items() if k != "expression"}
            assert K.rendition_key(r["expression"], "plain_text", [(r["text"], common.RECIPE)]) == t["rendition"]
            assert K.tree_key(t["work"], t["build_spec"]["expression"], t["rendition"], bs) == t["tree_id"]
            assert t["root_key"] == K.node_key(t["tree_id"], [])
        for n in ix.nodes:
            path = ix.ord_path(n)[1:]  # the root's ord is not part of any occurrence path
            assert n["node_key"] == K.node_key(n["tree_id"], path)
            assert n["content_key"] == K.content_key(ix.own_words(n))
            kids = [(c["kind"], c["subtree_key"]) for c in ix.children.get(n["node_key"], [])]
            unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
            assert n["subtree_key"] == K.subtree_key(n["content_key"], n["kind"], kids, not_read=unread)
        for a in b.rows("acquisition"):
            rk = a["revision_kind"]
            assert a["acquisition_id"] == K.acquisition_key(a["source_sha256"], a["holding"], a["path"], rk, a[rk])
        res, _ = run_all(b)
        assert all(x["ok"] for x in res if x["check"].startswith(("C01", "C03", "C04"))), \
            [x["check"] for x in res if not x["ok"]]


def snapshot(bs):
    keys = []
    for b, _ in bs:
        for tn in ("tree", "node", "rendition", "acquisition"):
            keys += [json.dumps(r, sort_keys=True, ensure_ascii=False) for r in b.rows(tn)]
    return sorted(keys)


def test_rerun_same_keys():
    assert snapshot(built()) == snapshot(built())


def test_no_revision_no_tree():
    r = rec("br-tst", "br-tst-x", TEXTS["br-tst"])
    r.pop("release")
    r["source"] = "Tribunal Superior do Trabalho, repositório oficial de jurisprudência, inteiro teor"
    b, stats = R.build_shard("br-tst", [r], "run-ids")
    assert "error" in stats[0] and not b.rows("tree")


def test_revision_from_source():
    s = "RepoJus snapshot d97049b5f380a4b42084638f613ce4211ee400fa; reproduces TST official inteiro teor"
    assert R.revision_of("br-tst", {"source": s}) == {"commit": "d97049b5f380a4b42084638f613ce4211ee400fa"}
    assert R.revision_of("tr-danistay", {"source": "Danıştay Karar Arama (privately held official extract)"}) \
        == {"commit": R.TR_COMMIT}
    assert R.revision_of("tr-danistay", {"source": "Official Resmî Gazete HTML, issue date 2013-04-16"}) == {}
    assert R.revision_of("hr-vsrh", {"source": ""}) == {"commit": "01d4bfe40563d6d3d62824605d4c56fcbfd79d41"}
