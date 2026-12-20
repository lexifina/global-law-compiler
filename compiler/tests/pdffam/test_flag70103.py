"""FLAG-70103: acquisition identity is the core key over source, holding, path and retrieval time; conflicts are rejected."""
import json
import pytest
from compiler.frontends.pdffam import adapter, run as R
from pdffam.test_adapter import make_pdf, rec, bundle_of, failed, DOC  # noqa: F401


def acq_ids(b):
    return sorted(r["acquisition_id"] for r in b.rows("acquisition"))


def test_same_path_two_holdings_distinct():
    pdf = make_pdf(DOC)
    r1 = rec(pdf, path="data/source/x.pdf", root="/hold/one")
    r2 = rec(pdf, path="data/source/x.pdf", root="/hold/two", act=None)
    b1, _ = bundle_of([(pdf, r1), (pdf, r2)])
    b2, _ = bundle_of([(pdf, r2), (pdf, r1)])
    assert len(set(acq_ids(b1))) == 2
    assert acq_ids(b1) == acq_ids(b2) and b1.digest() == b2.digest()
    assert failed(b1) == []


def test_core_acquisition_key():
    from compiler.frontends.pdffam import idkeys
    from compiler.ids import keys as K
    h = "ab" * 32
    a = adapter.acq_id(h, "p.pdf", "/hold/x", "2026-12-01T00:00:00Z")
    assert a == K.acquisition_key(h, "/hold/x", "p.pdf", "retrieved_at", "2026-12-01T00:00:00Z")
    assert a.startswith("q:") and a == idkeys.acquisition_id(h, "/hold/x", "p.pdf", "2026-12-01T00:00:00Z")
    assert len({a, adapter.acq_id(h, "p.pdf", "/hold/y", "2026-12-01T00:00:00Z"),
                adapter.acq_id(h, "p.pdf", "/hold/x", "2026-12-02T00:00:00Z"),
                adapter.acq_id(h, "q.pdf", "/hold/x", "2026-12-01T00:00:00Z")}) == 4


def test_conflicting_row_rejected():
    pdf = make_pdf(DOC)
    r1 = rec(pdf)
    out = {}
    adapter.emit(out, dict(work="w:xx-t", expression="e:xx-t@src", acquisitions=[dict(holding="/h", path="p.pdf", licence="A", retrieved_at="2026-12-01T00:00:00Z")]),
                 pdf, R.keys, "dev", "xx")
    with pytest.raises(adapter.AcquisitionConflict):
        adapter.emit(out, dict(work="w:xx-t", expression="e:xx-t@src", acquisitions=[dict(holding="/h", path="p.pdf", licence="B", retrieved_at="2026-12-01T00:00:00Z")]),
                     pdf, R.keys, "dev", "xx")


def test_family_wide_conflicts(tmp_path):
    row = dict(acquisition_id="acq:1", holding="/h", path="p", licence="A")
    for name, lic in (("s00", "A"), ("s01", "A"), ("s02", "B")):
        d = tmp_path / name / "tables"
        d.mkdir(parents=True)
        (d / "acquisition.jsonl").write_text(json.dumps(dict(row, licence=lic)) + "\n")
    assert R.acquisition_conflicts(str(tmp_path)) == [("acq:1", "s00", "s02")]
