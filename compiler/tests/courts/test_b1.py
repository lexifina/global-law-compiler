"""B1 bundle helpers: acquisition joined by the decision's own key; eligibility excludes rows without a
held file or a revision; mutators change what they claim to change."""
import pytest

b1 = pytest.importorskip("compiler.frontends.courts.b1")


class FakeBundle:
    def __init__(self, tables, blobs=None):
        self.tables, self.blobs = tables, blobs or {}

    def rows(self, t):
        return self.tables.get(t, [])


def _bundle(acq_paths):
    return FakeBundle({
        "tree": [{"tree_id": "t1", "rendition": "r1"}],
        "rendition": [{"rendition_id": "r1", "text": "x1"}],
        "text": [{"text_sha256": "x1", "source_sha256": "s1", "acquisition": "a%d" % i} for i in range(len(acq_paths))],
        "source": [{"source_sha256": "s1"}],
        "acquisition": [{"acquisition_id": "a%d" % i, "source_sha256": "s1", "path": p, "commit": "c"}
                        for i, p in enumerate(acq_paths)],
    }, {"s1": b"abcdef", "x1": b"uvwxyz"})


def test_acquisition_by_basename_key():
    b = _bundle(["a/K-1.html", "a/K-2.html"])
    d = {"decision_id": "court/K-2", "tree_id": "t1"}
    assert b1.decision_acquisition(b, d)["path"] == "a/K-2.html"


def test_acquisition_ambiguous_or_missing_raises():
    d = {"decision_id": "court/K-3", "tree_id": "t1"}
    with pytest.raises(ValueError):
        b1.decision_acquisition(_bundle(["a/K-1.html"]), d)
    with pytest.raises(ValueError):
        b1.decision_acquisition(_bundle(["a/K-3.html", "b/K-3.txt"]), d)


def test_acquisition_needs_its_own_text_row():
    b = _bundle(["a/K-1.html", "a/K-2.html"])
    b.tables["text"] = b.tables["text"][:1]          # K-2 has no text row of its own
    with pytest.raises(ValueError):
        b1.decision_acquisition(b, {"decision_id": "court/K-2", "tree_id": "t1"})


def test_eligible_excludes_no_file_and_no_revision(monkeypatch):
    rows = [{"decision_id": "B"}, {"decision_id": "A"}, {"decision_id": "C"}]
    monkeypatch.setattr(b1.R, "select", lambda rs: sorted(rs, key=lambda r: r["decision_id"]))
    monkeypatch.setattr(b1.inventory, "resolve", lambda c, r: None if r["decision_id"] == "C" else "/p/" + r["decision_id"])
    monkeypatch.setattr(b1, "revision_kind", lambda c, r: None if r["decision_id"] == "B" else "commit")
    out, n = b1.eligible_of("x", rows)
    assert [e[0] for e in out] == ["A"]
    assert n == dict(rows=3, no_held_file=1, no_revision=1, eligible=1)


def test_mutators_change_bytes_and_rows():
    b = _bundle(["a/K-1.html"])
    b1.m_flip_source(b); assert b.blobs["s1"] != b"abcdef"
    b1.m_flip_text(b); assert b.blobs["x1"] != b"uvwxyz"
    b1.m_drop_revision(b); assert "commit" not in b.tables["acquisition"][0]
    b1.m_drop_acq(b); assert b.tables["acquisition"] == []


def test_party_mutator_without_party_table_is_no_opportunity():
    with pytest.raises(b1.NoOpportunity):
        b1.m_role_span(_bundle(["a/K-1.html"]))


def test_excluded_rows_are_listed_with_reason(monkeypatch):
    rows = [{"decision_id": "B"}, {"decision_id": "A"}, {"decision_id": "C"}]
    monkeypatch.setattr(b1.R, "select", lambda rs: sorted(rs, key=lambda r: r["decision_id"]))
    monkeypatch.setattr(b1.inventory, "resolve", lambda c, r: None if r["decision_id"] == "C" else "/p/" + r["decision_id"])
    monkeypatch.setattr(b1, "revision_kind", lambda c, r: None if r["decision_id"] == "B" else "commit")
    ex = []
    out, n = b1.eligible_of("x", rows, ex)
    assert len(ex) == n["no_held_file"] + n["no_revision"] == n["rows"] - n["eligible"]
    assert ex == [("x", "B", "no revision: " + b1.adapter.GAP), ("x", "C", "no held file for row")]


def test_planted_slice_keeps_transitive_reference_targets():
    ids = [f't{i:02d}' for i in range(43)]
    b = FakeBundle({
        'tree': [{'tree_id': i} for i in ids],
        'node': [{'tree_id': i, 'node_key': 'node:' + i} for i in ids],
        'decision': [{'tree_id': i, 'decision_id': 'court/' + i} for i in ids],
        'reference': [{'from_key': 'node:' + a, 'target_decision': 'court/' + z}
                      for a, z in [('t40', 't41'), ('t02', 't40'), ('t41', 't02')]],
    })
    assert b1._slice_ids(b) == set(ids[:42])
