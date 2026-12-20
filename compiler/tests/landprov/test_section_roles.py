"""Segment roles on a section with a heading child (C02_roles, b1-2fa7bcb: 82 us-cfr/us-tx trees).

A section whose first line prints its heading ("# § 1.1 Definitions.") holds the heading as a child; its own
words around that child (the label line before it, the section text after it) are role-marked pieces, so the
validator's C02_roles passes and the section's extent (the hull of its pieces) is still the whole file."""
from compiler.frontends.landprov.adapter import mark_roles
from compiler.tests.landprov._lp_util import build, kind, text
from compiler.tests.landprov.test_us_section_sign import CFR, TX


def test_section_with_heading_child_marks_its_own_words():
    for files, unit in ((CFR, "2:test-cfr"), (TX, "s:test-tx")):
        out = build(files, 3, unit=unit)
        by = {n["node_key"]: n for n in out["node"]}
        for p in kind(out, "provision"):
            heads = [h for h in out["node"] if h["parent_key"] == p["node_key"]]
            if not heads:
                continue
            h = heads[0]["segments"][0]
            roles = [s[3] for s in p["segments"]]
            assert set(roles) <= {"lead_in", "between", "closing"} and None not in roles
            for t, a, b, r in p["segments"]:
                assert t == h[0] and (b <= h[1] or a >= h[2])          # no own piece overlaps the heading
                assert (r == "lead_in") == (b <= h[1])


def test_section_extent_is_unchanged():
    out = build(CFR, 3, unit="2:test-cfr")
    p = kind(out, "provision")[0]
    assert all(text(out, q) == CFR[f].decode().strip()
               for q, f in zip(kind(out, "provision"), ["sec-0001.md", "sec-0002.md", "sec-0003.md"]))


def test_label_only_own_words_keep_plain_segment():
    A = b"(a) words of the point"
    nodes = [{"node_key": "n1", "parent_key": None, "kind": "paragraph", "label_raw": "(a)",
              "segments": [["t", 0, len(A), None]]},
             {"node_key": "n2", "parent_key": "n1", "kind": "note", "segments": [["t", 4, len(A), None]]}]
    mark_roles(nodes, {"t": A})
    assert nodes[0]["segments"] == [["t", 0, len(A), None]]


def test_glcv_c02_roles_passes_on_cfr_tree():
    from compiler.tests.glcv import checks
    out = build(CFR, 3, unit="2:test-cfr")

    class B:
        blobs = out["_blobs"]

        def rows(self, name):
            return out.get(name) or []
    r = checks.c02_roles(checks.Index(B()))
    assert r["den"] > 0 and r["num"] == r["den"], r["examples"]
