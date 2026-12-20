"""Parser-change key retention (decisions S1, S2; compiler/IDENTITY.md "Across a rebuild").

Two builds of the same source files that differ only in the parser revision label: every
rendition records the new parser, the occurrence keys change, and every occurrence keeps its
expression key (content_key), subtree key and provision key. The acceptance harness's
retention_row needs the same sorted source list, the same rendition ids and a different
build_spec.digests.parser on every rendition; this test checks those preconditions and runs
glcv.retention on invented records."""
from compiler.frontends.ee_git.run_bundle import build
from glcv import retention as ret

FILES = [("seadused/demo/para-001.md", "# § 1. Reguleerimisala\n\n(1) Seadus sätestab korra.\n".encode()),
         ("seadused/demo/para-002.md", "# § 2. Mõisted\n\n[Kehtetu - RT I 2020, 1, 1 - jõust. 01.01.2021]\n".encode()),
         ("seadused/demo/para-003.md", "# § 3. \n".encode()),
         ("seadused/other/preambul.md", "# Preambul\n\nEesti rahvas.\n".encode()),
         ("seadused/other/para-001.md", "# § 1. Reguleerimisala\n\n(1) Seadus sätestab korra.\n".encode())]


def _pair():
    a, _ = build(FILES, "t-a", parser="ee_git-1")
    b, _ = build(FILES, "t-b", parser="ee_git-2")
    return a, b


def _parsers(b):
    return {t["rendition"]: t["build_spec"]["digests"]["parser"] for t in b.rows("tree")}


def test_preconditions_of_retention_row():
    a, b = _pair()
    assert sorted(s["source_sha256"] for s in a.rows("source")) == sorted(s["source_sha256"] for s in b.rows("source"))
    pa, pb = _parsers(a), _parsers(b)
    assert pa.keys() == pb.keys() and len(pa) == len(a.rows("tree"))
    assert all(pb[k] != v for k, v in pa.items())
    assert a.manifest["parser"] == "ee_git-1" and b.manifest["parser"] == "ee_git-2"
    assert {t["extractor"] for t in b.rows("text")} == {"ee_git-2"}


def test_keys_kept_occurrence_keys_changed():
    a, b = _pair()
    r = ret.retention(a, b)
    assert r["ok"], r["examples"][:3]
    assert r["num"] == r["den"] == len(a.rows("node"))
    assert r["provision_keys_compared"] == sum(1 for n in a.rows("node") if n.get("provision_key"))
    assert r["occurrence_keys_changed"] == len(a.rows("node"))
    assert {t["tree_id"] for t in a.rows("tree")}.isdisjoint({t["tree_id"] for t in b.rows("tree")})


def test_unchanged_parser_is_no_parser_change():
    a, _ = build(FILES, "t-a")
    c, _ = build(FILES, "t-c")
    pa, pc = _parsers(a), _parsers(c)
    assert all(pc[k] == v for k, v in pa.items())    # the harness refuses this pair (FLAG-10143)


def test_one_tree_per_rendition_with_identical_texts():
    files = [("seadused/demo/para-001.md", "# § 1. Kehtetu\n\n[Kehtetu]\n".encode()),
             ("seadused/demo/para-002.md", "# § 1. Kehtetu\n\n[Kehtetu]\n".encode())]
    b, _ = build(files, "t")
    rends = [t["rendition"] for t in b.rows("tree")]
    assert len(rends) == len(set(rends)) == 2
    assert len({r["rendition_id"] for r in b.rows("rendition")}) == len(b.rows("rendition")) == 2
