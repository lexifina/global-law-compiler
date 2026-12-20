"""Repeated member files and members in sub-folders of the act folder (H1, 18 Dec 2026).

Review ruling on F11's TWINS.md: every byte of every member file, each repeated copy separately, is owned
exactly once by that file's own nodes; equal text in two distinct files is not double ownership; members in
sub-folders of the act folder are accepted and each is checked in full. Every planted failure below must still be
caught: by nothing_lost and exact_source (glcv baseline), C03_sibling_overlap (glcv checks), the census (lost/dup)
and the Rule 6 screen's physical check (common/absorb_census).
"""
import os
import sys
from hashlib import sha256
from types import SimpleNamespace as NS

import pytest
from glcv import baseline as b
from glcv import census_v3 as V
from glcv import checks as C

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from compiler.frontends.common import absorb_census as AC   # noqa: E402

A = b"Article 1\nThe same words in two files.\n"
B = b"Article 2\nOther words.\n"
T3 = b"Article 3\nThird words.\n"
HA, HB = sha256(A).hexdigest(), sha256(B).hexdigest()
DATA = {HA: A, HB: B, sha256(T3).hexdigest(): T3}
CUT = A.index(b"\n") + 1


def act(tmp, names=("1.md", "2.md", "3.md"), texts=(A, B, A), files=None, folder="law/act"):
    """holding/act/<name> read as members 1..n: per member a division over its whole text holding two provisions
    (its two lines); every node names its position (ext.member) and file (ext.file)."""
    hs = [sha256(x).hexdigest() for x in texts]
    root = dict(tree_id="t", node_key="r", parent_key=None, kind="instrument", ord=1,
                ext=dict(members=list(range(1, len(names) + 1))),
                segments=[[h, 0, len(x), None] for h, x in zip(hs, texts)])
    nodes, rows, acqs = [root], [], []
    for pos, (name, x, h) in enumerate(zip(names, texts, hs), 1):
        path = "act/" + name
        full = os.path.join(tmp, "law", *path.split("/"))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "wb") as fh:
            fh.write(x)
        base = os.path.basename(name)
        acqs.append(dict(acquisition_id="a%d" % pos, holding="law", path=path, source_sha256=h))
        rows.append(dict(id="law/act", position=pos, tree_id="t", shard="s", acquisition="a%d" % pos,
                         path=full.replace(os.sep, "/"), file=base, source_sha256=h, text_sha256=h))
        d = "d%d" % pos
        nodes.append(dict(tree_id="t", node_key=d, parent_key="r", ord=pos, kind="division",
                          ext=dict(member=pos, file=base), segments=[[h, 0, len(x), None]]))
        cut = x.index(b"\n") + 1
        for j, (s, e) in enumerate(((0, cut), (cut, len(x))), 1):
            nodes.append(dict(tree_id="t", node_key="%s.p%d" % (d, j), parent_key=d, ord=j, kind="provision",
                              ext=dict(member=pos, file=base), segments=[[h, s, e, None]]))
    rend = dict(rendition_id="rend", ext=dict(folder=folder, files=list(files or names), components=[[h] for h in hs]))
    tables = dict(tree=[dict(tree_id="t", root_key="r", rendition="rend")], node=nodes, acquisition=acqs,
                  rendition=[rend], text=[dict(text_sha256=h, source_sha256=h) for h in sorted(set(hs))])
    return NS(tree=tables["tree"][0], root=root, nodes=nodes, rows=rows, tables=tables, acqs=acqs, rend=rend,
              node=lambda k: next(n for n in nodes if n["node_key"] == k))


def index(f):
    return C.Index(NS(blobs=dict(DATA), rows=lambda k: f.tables.get(k, [])))


def lost(f):
    ix = index(f)
    return b.loss_row(NS(items=[("law/act", f.rows)], tree=lambda _: (ix, f.tree, f.root)))


def exact(f):
    ix = index(f)
    return [w for r in f.rows for w in b._exact(ix, f.tree, f.root, r, f.rows)]


def overlap(f):
    return C.c03_sibling_overlap(index(f))


def census(f):
    _, leads = V.check_tree(f.nodes, DATA.get)
    return sorted({x[0] for x in leads if x[0] in ("lost", "dup")})


def rule6(f, owners="extent"):
    return AC.physical(f.nodes, {s[0]: DATA[s[0]] for s in f.root["segments"]}, None, AC.HULLS, owners, members=True)


def clean(f):
    got = lost(f)
    assert got["status"] == "pass", got
    assert exact(f) == []
    assert overlap(f)["ok"], overlap(f)
    assert census(f) == []
    assert rule6(f) == [] and rule6(f, "own") == []


# ---- accepted -----------------------------------------------------------------------------------------------------

def test_repeated_file_each_copy_read_with_its_own_nodes(tmp_path):
    clean(act(str(tmp_path)))                       # 1.md and 3.md hold the same text


def test_members_in_a_sub_folder_with_a_repeated_file(tmp_path):
    clean(act(str(tmp_path), names=("article/1.md", "article/2.md", "article/3.md")))


def test_same_file_name_in_two_sub_folders(tmp_path):
    f = act(str(tmp_path), names=("article/1.md", "annex/1.md"), texts=(A, A))
    clean(f)
    ix = index(f)
    assert [b._member(ix, f.tree, f.root, r, f.rows) for r in f.rows] == ["read", "read"]


def test_distinct_members_in_sub_folders_bind(tmp_path):
    f = act(str(tmp_path), names=("article/1.md", "article/2.md"), texts=(A, B))
    clean(f)
    ix = index(f)
    assert [b._member(ix, f.tree, f.root, r, f.rows) for r in f.rows] == ["read", "read"]


def test_inside_the_act_folder():
    assert b._inside("law/act", "law/act/1.md", "1.md") == "1.md"
    assert b._inside("law/act", "law/act/article/1.md", "1.md") == "article/1.md"
    assert b._inside("law/act", "law/act/a/b/1.md", "1.md") == "a/b/1.md"
    for whole, name in (("law/act/../act/1.md", "1.md"), ("law/act/./1.md", "1.md"), ("law/act//1.md", "1.md"),
                        ("law/actx/1.md", "1.md"), ("law/1.md", "1.md"), ("law/act/1.md", "2.md"),
                        ("law/act/", "")):
        assert b._inside("law/act", whole, name) is None, whole
    assert b._inside("", "/1.md", "1.md") is None and b._inside(None, "law/act/1.md", "1.md") is None


# ---- planted failures that must still be caught -------------------------------------------------------------------

def single(f, pos):
    """The same nodes of one member as a one-file act (the check a file read once gets)."""
    keep = [n for n in f.nodes if n is not f.root and n["ext"]["member"] == pos]
    seg = f.root["segments"][pos - 1]
    g = NS(**vars(f))
    g.root = dict(f.root, ext=dict(members=[pos]), segments=[seg])
    g.nodes = [g.root] + keep
    g.rows = [f.rows[pos - 1]]
    g.tables = dict(f.tables, node=g.nodes, rendition=[dict(f.rend, ext=dict(
        f.rend["ext"], files=[f.rend["ext"]["files"][pos - 1]], components=[f.rend["ext"]["components"][pos - 1]]))])
    return g


@pytest.mark.parametrize("names", [("1.md", "2.md", "3.md"), ("article/1.md", "article/2.md", "article/3.md")])
def test_planted_repeated_copy_not_read(tmp_path, names):
    """The repeated copy has only a zero-length division (the old dup_of form): its bytes are owned by no node below
    the root. The census counts them lost in that copy (v3.11 let copy 1's nodes hide them); nothing_lost judges the
    copy exactly as the same file read once (the root owns a file's remainder, harness 23627460)."""
    f = act(str(tmp_path), names=names)
    f.nodes[:] = [n for n in f.nodes if not n["node_key"].startswith("d3.")]
    f.node("d3")["segments"] = [[HA, 0, 0, None]]
    assert census(f) == ["lost"]
    assert census(single(f, 3)) == ["lost"]
    assert lost(f)["status"] == lost(single(f, 3))["status"]


def test_planted_gap_in_the_repeated_copy_only(tmp_path):
    """Copy 3 leaves its second line under no node but the root; copy 1 owns the same bytes, which must not hide it."""
    f = act(str(tmp_path))
    f.nodes[:] = [n for n in f.nodes if n["node_key"] != "d3.p2"]
    f.node("d3")["segments"] = [[HA, 0, CUT, None]]
    assert census(f) == ["lost"]
    assert lost(f)["status"] == lost(single(f, 3))["status"]


def test_planted_gap_under_a_role_marked_node_in_the_repeated_copy(tmp_path):
    """A division of copy 3 owning only its first line and last byte (role-marked) leaves the line between in no
    node: nothing_lost faults that copy although copy 1 holds the same bytes, and the census counts it lost."""
    f = act(str(tmp_path))
    f.nodes[:] = [n for n in f.nodes if not n["node_key"].startswith("d3.")]
    f.node("d3")["segments"] = [[HA, 0, CUT, "lead_in"], [HA, len(A) - 1, len(A), "closing"]]
    got = lost(f)
    assert got["status"] == "fail" and any("text in no node" in str(x) for x in got["exceptions"]), got
    assert lost(single(f, 3))["status"] == "fail"
    assert census(f) == ["lost"]


@pytest.mark.parametrize("parent", ["d3", "r"])
def test_planted_overlap_inside_one_copy(tmp_path, parent):
    f = act(str(tmp_path))
    f.nodes.append(dict(tree_id="t", node_key="x", parent_key=parent, ord=9, kind="provision",
                        ext=dict(member=3, file="3.md"), segments=[[HA, 0, CUT + 2, None]]))
    assert lost(f)["status"] == "fail"
    assert not overlap(f)["ok"]
    assert "dup" in census(f)


@pytest.mark.parametrize("mutation", ["no_member", "member_not_listed", "member_of_other_text", "bool_member",
                                      "cross_parent"])
def test_planted_unbound_node_keeps_one_space(tmp_path, mutation):
    """A node that cannot be bound to one copy: the tree stays one coordinate space, so the two copies overlap."""
    f = act(str(tmp_path))
    if mutation == "no_member":
        f.node("d3")["ext"].pop("member")
    elif mutation == "member_not_listed":
        f.node("d3")["ext"]["member"] = 4
    elif mutation == "member_of_other_text":
        f.node("d3")["ext"]["member"] = 2
    elif mutation == "bool_member":
        f.node("d3")["ext"]["member"] = True
    elif mutation == "cross_parent":
        f.node("d3.p1")["parent_key"] = "d1"
    assert lost(f)["status"] == "fail"
    assert "dup" in census(f)
    if mutation != "cross_parent":          # cross_parent: d3.p1 now overlaps d1.p1 under d1 (one space below a root)
        assert not overlap(f)["ok"]
    else:
        assert not overlap(f)["ok"] and any("d3.p1" in x for x in overlap(f)["examples"])


def test_planted_overlap_between_distinct_texts_is_one_space(tmp_path):
    """No repeated text: nothing changes, an intruding node over member 2's text is an overlap."""
    f = act(str(tmp_path), texts=(A, B, T3))
    f.nodes.append(dict(tree_id="t", node_key="x", parent_key="r", ord=9, kind="provision",
                        ext=dict(member=1, file="1.md"), segments=[[HB, 0, 4, None]]))
    assert not overlap(f)["ok"]
    assert "dup" in census(f)


@pytest.mark.parametrize("bad", ["basename", "swapped", "outside", "folder_not_id"])
def test_planted_sub_folder_binding(tmp_path, bad):
    names = ("article/1.md", "annex/1.md")
    files = {"basename": ["1.md", "1.md"], "swapped": ["annex/1.md", "article/1.md"]}.get(bad)
    f = act(str(tmp_path), names=names, texts=(A, A), files=files,
            folder={"outside": "law/act/annex", "folder_not_id": "law"}.get(bad, "law/act"))
    if bad == "outside":                    # the act is the annex folder; member 1 lies outside it
        for r in f.rows:
            r["id"] = "law/act/annex"
    ix = index(f)
    assert any(b._member(ix, f.tree, f.root, r, f.rows) == "fault" for r in f.rows)
    assert exact(f) != []
    assert lost(f)["status"] == "fail"


def test_two_acts_with_the_same_texts_share_a_rendition_id(tmp_path):
    """A rendition id is keyed on its texts: another act with the same files writes its own row under the same id,
    here first. Each act binds to its own row; with only the other act's row it does not bind."""
    f = act(str(tmp_path))
    f.tables["rendition"].insert(0, dict(f.rend, ext=dict(f.rend["ext"], folder="law/other")))
    clean(f)
    f.tables["rendition"].remove(f.rend)
    ix = index(f)
    assert all(b._member(ix, f.tree, f.root, r, f.rows) == "fault" for r in f.rows)
    assert lost(f)["status"] == "fail" and exact(f) != []


def test_two_rows_of_one_act_that_disagree_bind_nothing(tmp_path):
    f = act(str(tmp_path))
    f.tables["rendition"].append(dict(f.rend, ext=dict(f.rend["ext"], files=["3.md", "2.md", "1.md"])))
    ix = index(f)
    assert all(b._member(ix, f.tree, f.root, r, f.rows) == "fault" for r in f.rows)


@pytest.mark.parametrize("owners", ["own", "extent"])
@pytest.mark.parametrize("plant,want", [("unread", "gap"), ("gap", "gap"), ("overlap", "overlap"),
                                        ("no_member", "overlap"), ("member_of_other_text", "overlap"),
                                        ("cross_parent", "overlap")])
def test_rule6_physical_per_copy(tmp_path, owners, plant, want):
    """Rule 6 (absorb_census.physical, the screen's lost): each copy against its own nodes; planted defects caught."""
    f = act(str(tmp_path))
    assert rule6(f, owners) == []
    if plant == "unread":
        f.nodes[:] = [n for n in f.nodes if not n["node_key"].startswith("d3.")]
        f.node("d3")["segments"] = [[HA, 0, 0, None]]
    elif plant == "gap":
        f.nodes[:] = [n for n in f.nodes if n["node_key"] != "d3.p2"]
        f.node("d3")["segments"] = [[HA, 0, CUT, "lead_in"], [HA, len(A) - 1, len(A), "closing"]]
    elif plant == "overlap":
        f.nodes.append(dict(tree_id="t", node_key="x", parent_key="d3", ord=9, kind="provision",
                            ext=dict(member=3, file="3.md"), segments=[[HA, 0, CUT + 2, None]]))
    elif plant == "no_member":
        f.node("d3")["ext"].pop("member")
    elif plant == "member_of_other_text":
        f.node("d3")["ext"]["member"] = 2
    elif plant == "cross_parent":
        f.node("d3.p1")["parent_key"] = "d1"
    assert want in rule6(f, owners), rule6(f, owners)
