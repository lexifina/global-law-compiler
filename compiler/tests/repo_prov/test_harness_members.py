"""repo_prov folder acts judged by the glcv harness (H1, 18 Dec 2026, F11 TWINS.md): the rendition carries the member
binding the harness reads (folder = unit/act, files = each member's path inside the act folder, components), and a
repeated file is read again at its own position, so a flat act or one with members in a sub-folder (the Taiwan
layout article/N.md) passes exact_source, nothing_lost, C03_sibling_overlap, the census and the Rule 6 physical check
(absorb_census), each copy on its own."""
import os
import sys
from types import SimpleNamespace as NS

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))

from compiler.frontends.common import absorb_census as AC   # noqa: E402
from compiler.frontends.repo_prov import folder, run   # noqa: E402
from compiler.frontends.repo_prov import ids as keys   # noqa: E402
from glcv import baseline as b                         # noqa: E402
from glcv import census_v3 as V                        # noqa: E402
from glcv import checks as C                           # noqa: E402

ART = "# Artículo %d\n\nRige a partir de su publicación.\n"
A = lambda i: (ART % i).encode()


def build(tmp, files, name="leyes/2004/K0000107"):
    d = tmp / "corpus" / name
    for k, v in files.items():
        (d / k).parent.mkdir(parents=True, exist_ok=True)
        (d / k).write_bytes(v)
    root = str(tmp / "corpus")
    rec = dict(unit="t:xx", act=name, path=name, root=root, title="Ley", work="w:t:xx/" + name, expression="current",
               holding="t:xx", retrieved_from="file:" + root + "/" + name, licence="test", official_url=None,
               commit="0" * 40, print_derived=None)
    one = {}
    tid, st = folder.emit_act(one, rec, keys, "dev", {})
    assert "_held" not in one
    ix = C.Index(NS(blobs=one["_blobs"], rows=lambda k: one.get(k, [])))
    t = ix.trees[tid]
    rows = [dict(m, id="t:xx/" + name, shard="s", path=os.path.join(root, m["path"])) for m in one["_member_map"]]
    return NS(one=one, ix=ix, tree=t, root=ix.by_key[t["root_key"]], rows=rows, name=name, st=st)


@pytest.mark.parametrize("files", [
    {"001.md": A(1), "002.md": A(2), "003.md": A(1)},
    {"article/1.md": A(1), "article/2.md": A(2), "article/3.md": A(1)},
    {"article/1.md": A(1), "article/2.md": A(2)},
])
def test_emitted_act_passes_the_harness(tmp_path, files):
    f = build(tmp_path, files)
    rend = next(r for r in f.one["rendition"] if r["rendition_id"] == f.tree["rendition"])
    assert rend["ext"]["folder"] == "t:xx/" + f.name
    assert rend["ext"]["files"] == [m["path"][len(f.name) + 1:] for m in f.one["_member_map"]]
    assert [c[0] for c in rend["ext"]["components"]] == [s[0] for s in f.root["segments"]]
    assert [b._member(f.ix, f.tree, f.root, r, f.rows) for r in f.rows] == ["read"] * len(files)
    assert [w for r in f.rows for w in b._exact(f.ix, f.tree, f.root, r, f.rows)] == []
    got = b.loss_row(NS(items=[(f.rows[0]["id"], f.rows)], tree=lambda _: (f.ix, f.tree, f.root)))
    assert got["status"] == "pass", got
    assert C.c03_sibling_overlap(f.ix)["ok"]
    nodes = [n for n in f.one["node"] if n["tree_id"] == f.tree["tree_id"]]
    _, leads = V.check_tree(nodes, f.one["_blobs"].get)
    assert not [x for x in leads if x[0] in ("lost", "dup")], leads
    texts = {s[0]: f.one["_blobs"][s[0]] for s in f.root["segments"]}
    assert AC.physical(nodes, texts, None, AC.HULLS, "extent", True) == [] == AC.physical(nodes, texts, members=True)
    v = run.verify_one(f.one, "dev")
    assert v["validator"] == "pass" and v["replay"] == "pass", v


def test_emitted_twin_with_a_copy_unread_is_caught(tmp_path):
    """Planted: drop every node of the repeated copy but its division and make that division zero-length."""
    f = build(tmp_path, {"article/1.md": A(1), "article/2.md": A(2), "article/3.md": A(1)})
    nodes = f.one["node"]
    top = next(n for n in nodes if n.get("parent_key") == f.root["node_key"] and n["ext"]["member"] == 3)
    nodes[:] = [n for n in nodes if n is top or n is f.root or n["ext"].get("member") != 3]
    top["segments"] = [[top["segments"][0][0], 0, 0, None]]
    mine = [n for n in nodes if n["tree_id"] == f.tree["tree_id"]]
    _, leads = V.check_tree(mine, f.one["_blobs"].get)
    assert "lost" in {x[0] for x in leads}
    texts = {s[0]: f.one["_blobs"][s[0]] for s in f.root["segments"]}
    assert "gap" in AC.physical(mine, texts, None, AC.HULLS, "extent", True)
