"""B1 bundle for P5 Japan: draw, stated counts, README text, identity binding (synthetic)."""
import hashlib

import pytest

from jp_git import b1 as B
from jp_git import run_bundle as R

LAW = "act/1999/001"
LAWS = {LAW: "411AC0000000001"}
ART = "# 第一条\n\nこの法律は、公布の日から施行する。\n\n２　前項の規定は、適用しない。\n".encode()
SUPPL = "# 附　則\n\nこの法律は、公布の日から施行する。\n".encode()
GONE = "# 第三条から第五条まで\n\n削除\n".encode()
README = ("# 試験法\n\n[e-Gov](https://laws.e-gov.go.jp/law/411AC0000000001)\n\n| 規定 | ファイル |\n"
          "|---|---|\n| 第一条 | [art-001.md](art-001.md) |\n| 第二条 | [art-002.md](art-002.md) |\n"
          "| 第三条から第五条まで | [art-003-to-005.md](art-003-to-005.md) |\n"
          "| 附則 | [suppl/original.md](suppl/original.md) |\n")
FILES = [(LAW + "/art-001.md", ART), (LAW + "/art-002.md", ART),   # equal bytes, two members
         (LAW + "/art-003-to-005.md", GONE), (LAW + "/suppl/original.md", SUPPL)]


def test_readme_text_skips_header():
    lid, g = R.readme_text(README)
    assert lid == "411AC0000000001"
    assert "ファイル" not in g and g["art-001.md"] == "第一条" and len(g) == 4


def test_draw_deterministic_order_free():
    ps = ["a/%04d.md" % i for i in range(50)]
    d = B.draw(ps, n=10)
    assert d == B.draw(list(reversed(ps)), n=10) == sorted(d) and len(d) == 10
    assert B.draw(ps, n=10, seed="other") != d
    assert B.draw(ps[:5], n=10) == sorted(ps[:5])


def test_blob_id_is_git_sha1():
    assert B.blob_id(b"") == "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"


def test_stated_of_0_1_none():
    assert R.stated_of(LAW + "/art-001.md", "第一条") == 1
    assert R.stated_of(LAW + "/art-001.md", None) is None          # unlisted: no count, not 0
    assert R.stated_of(LAW + "/suppl/original.md", "附則") is None  # supplementary: no count
    assert R.stated_basis_of(LAW + "/art-003-to-005.md", "x") == "readme_row_range"
    assert R.stated_basis_of(LAW + "/art-001.md", "x") == "readme_row"


@pytest.fixture(scope="module")
def built():
    golds = {LAW: R.readme_text(README)[1]}
    b, stats = B.build(FILES, golds, LAWS)
    return b, stats, golds


def test_stated_counts_basis(built):
    b, _, golds = built
    rows, sc = B.stated_counts(b, golds)
    assert sc["trees"] == 4 and sc["stated"] == 3
    assert sorted(r["basis"].split(":")[0] for r in rows) == ["readme_row", "readme_row", "readme_row_range"]
    assert all(r["count"] == 1 for r in rows)
    assert sc["no_stated_count_by_role"] == {"suppl:listed": 1}


def test_stats_sha_and_blob(built):
    _, stats, _ = built
    assert all(s["sha_ok"] and s["blob"] == B.blob_id(d) for s, (_, d) in zip(stats, FILES))


@pytest.fixture(scope="module")
def bound(built):
    ids = B._ids()
    return ids, built[0], B.bind_keys(built[0], ids)


def test_kinds_and_no_errors(bound):
    ids, b, k = bound
    assert k.errors == {}
    for v in k.tree.values():
        assert [v[c][:2] for c in "qmtwx"] == ["q:", "m:", "t:", "w:", "x:"]
    for v in k.node.values():
        assert v["n"][:2] == "n:" and v["c"][:2] == "c:" and v["b"][:2] == "b:"


def test_twins_distinct_trees_unique_nodes(bound):
    ids, b, k = bound
    assert len({v["t"] for v in k.tree.values()}) == len(k.tree) == 4
    assert len({v["n"] for v in k.node.values()}) == len(k.node)
    assert set(k.node) == {n["node_key"] for n in b.rows("node")}


def test_parent_walk_recomputes(bound):
    ids, b, k = bound
    links = B.canonical_links(b, k)
    rc = B.recompute(ids, links)
    assert rc["n_recomputed"] == rc["rows"] == rc["unique_n"] == len(k.node)
    assert rc["roots"] == rc["unique_t"] == 4
    assert all(r["path"] == [] for r in links if r["parent_key"] is None)


def test_reversed_input_same_keys(built, bound):
    ids, _, k = bound
    b2, _ = B.build(list(reversed(FILES)), built[2], LAWS)
    k2 = B.bind_keys(b2, ids)
    assert k2.tree == k.tree and k2.node == k.node


def test_tlacc_vector():
    import compiler.ids.keys as K
    h = lambda s: hashlib.sha256(s.encode()).hexdigest()
    r = K.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = K.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert K.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"


def test_stats_stated_by_role(built):
    _, stats, _ = built
    assert [s["stated"] for s in stats] == [1, 1, 1, None]
    assert [s["stated_basis"] for s in stats][2:] == ["readme_row_range", None]


def test_native_draw_is_the_harness_draw():
    import random
    paths = ["act/%04d/x.md" % i for i in range(5000)]
    got = B.draw_native(paths, n=2000, seed="s")
    assert got == sorted(got) and len(set(got)) == 2000
    assert sorted(got) == sorted(random.Random("s").sample(paths, 2000))
    assert B.draw_native(paths[:10], n=2000, seed="s") == paths[:10]
