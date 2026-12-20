"""Literature test: version order against legal time (EXP-30222).

Bitemporal model (Snodgrass, "Developing Time-Oriented Database
Applications in SQL", 1999: valid time vs transaction time); Akoma Ntoso
1.0 FRBR expression dates and lifecycle/eventRef (OASIS, 2018); Palmirani
and Governatori, temporal model of legislation (in force, efficacy,
application intervals).  Legal time (valid_from) comes from the publisher;
the time a repository recorded a text is a separate axis.  Report, AST
design, version.date_basis: "Where valid_from and valid_to come from ...
commit_time only as a fallback, marked".

Self-contained reference model over literal commit fixtures (no branch
import), so any git adapter can be checked against the same rules.
"""
import re

SUFFIX = r"(?:[a-z]|bis|ter|quater|quinquies|sexies|septies|octies|novies|decies)"
LABEL = re.compile(r"^(?:§+|Art\.?|Artikel|Článek|Čl\.)\s*\d+\s*(?:" + SUFFIX + r")?\.?$")


def is_label(s):
    """A heading label, not an in-text reference ("Článek 8 stanoví ...")."""
    return bool(LABEL.match(s.strip()))


def build(commits):
    """commits: dicts sha, at (commit time), kind, in_force, corrects, files
    {path: blob}, renames {old: new}.  Returns expressions and versions."""
    expr, vers, last = [], [], {}
    for c in commits:
        if c.get("kind") in ("documentation", "layout"):
            for old, new in c.get("renames", {}).items():
                last[new] = last.pop(old)
            continue  # observations only: no expression, no version
        vf = c.get("in_force")
        for path, blob in c["files"].items():
            if last.get(path) == blob:
                continue  # per-path equality, never a global blob rule
            last[path] = blob
            expr.append({"path": path, "blob": blob, "sha": c["sha"],
                         "variant": "correction" if c.get("corrects") else None})
            vers.append({"path": path, "valid_from": vf, "recorded_on": c["at"],
                         "date_basis": "publisher_metadata" if vf else "commit_time",
                         "supersedes_record": c.get("corrects"), "sha": c["sha"]})
            if not vf:
                vers[-1]["valid_from"] = c["at"][:10]
    return expr, vers


def C(sha, at, files, **kw):
    return dict(sha=sha, at=at, files=files, **kw)


def test_correction_keeps_both_observations():
    e, v = build([C("a", "2026-11-01T00:00Z", {"x/p1.md": "b1"}, in_force="2020-01-01"),
                  C("b", "2026-12-01T00:00Z", {"x/p1.md": "b2"}, in_force="2020-01-01",
                    corrects="a", kind="correction")])
    assert [x["blob"] for x in e] == ["b1", "b2"]
    assert v[1]["supersedes_record"] == "a" and v[1]["valid_from"] == v[0]["valid_from"]
    assert v[1]["recorded_on"] != v[0]["recorded_on"]


def test_blob_identical_move_creates_no_expression():
    e, _ = build([C("a", "2026-11-01T00:00Z", {"vos/p1.md": "b1"}, in_force="2010-05-01"),
                  C("d", "2026-11-17T00:00Z", {}, kind="documentation",
                    in_force="2026-11-17", renames={"vos/p1.md": "seadused/p1.md"}),
                  C("c", "2026-11-20T00:00Z", {"seadused/p1.md": "b1"}, in_force="2010-05-01")])
    assert len(e) == 1


def test_documentation_in_force_is_not_a_validity_date():
    _, v = build([C("a", "2026-11-01T00:00Z", {"p.md": "b1"}, in_force="2010-05-01"),
                  C("d", "2026-11-17T00:00Z", {"p.md": "b9"}, kind="documentation",
                    in_force="2026-11-17")])
    assert all(x["valid_from"] != "2026-11-17" for x in v)


def test_shared_placeholder_blob_is_not_a_move():
    e, _ = build([C("a", "2026-11-01T00:00Z", {"a/sisukord.md": "toc", "b/sisukord.md": "toc"},
                    in_force="2010-01-01")])
    assert len(e) == 2  # EE: 251 blobs recur in unrelated files


def test_same_day_versions_kept_as_alternatives():
    _, v = build([C("a", "2026-11-01T00:00Z", {"oos/para-018.md": "b1"}, in_force="2004-09-01"),
                  C("b", "2026-11-02T00:00Z", {"oos/para-018.md": "b2"}, in_force="2004-09-01")])
    assert len(v) == 2 and {x["valid_from"] for x in v} == {"2004-09-01"}


def test_commit_order_is_not_legal_order():
    _, v = build([C("a", "2026-11-01T00:00Z", {"p.md": "b2"}, in_force="2020-01-01"),
                  C("b", "2026-11-02T00:00Z", {"p.md": "b1"}, in_force="2015-01-01")])
    legal = sorted(v, key=lambda x: x["valid_from"])
    assert [x["sha"] for x in legal] == ["b", "a"]


def test_published_after_in_force_is_allowed():
    # RT 1992, 26, 349: published after its in-force date; retroactive start is legal.
    _, v = build([C("a", "2026-11-01T00:00Z", {"p.md": "b1"}, in_force="1992-07-03",
                    published="1992-07-28")])
    assert v[0]["valid_from"] == "1992-07-03"


def test_date_basis_names_valid_from_source():
    _, v = build([C("a", "2026-11-20T09:00Z", {"p.md": "b1"}, in_force="2016-04-01",
                    corrects="z", kind="correction"),
                  C("b", "2026-11-21T09:00Z", {"q.md": "b2"})])
    assert v[0]["date_basis"] == "publisher_metadata"  # FLAG-30125: JP says commit_time
    assert v[1]["date_basis"] == "commit_time" and v[1]["valid_from"] == "2026-11-21"


def test_suffix_labels_are_labels():
    for s in ("§ 42 d", "Art. 33 bis", "Art.28 c", "§ 10", "Artikel 5"):
        assert is_label(s), s
    for s in ("Článek 8 stanoví", "§ 10 lõike", "artikel 5 van de wet"):
        assert not is_label(s), s
