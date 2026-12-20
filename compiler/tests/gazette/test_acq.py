"""C01 acquisition basis (table 31): commit only for bytes equal to the held git blob, release from a named
dataset or archive revision, retrieval time only from a UTC instant in the held record; otherwise a recorded gap."""
import gzip
import subprocess

from compiler.tests.gazette.test_adapter import bundle, all_pass   # noqa: F401
from compiler.frontends.gazette import acq
from compiler.tests.glcv import checks  # noqa: F401

DOC = b"---\ntitle: Loi n 1 du 2 janvier 2000\n---\nArticle 1\n\nTexte un.\n\nArticle 2\n\nTexte deux.\n"
C = "684da9c0e5066de4575118b1f462ad235c5d6b4b"
UB = dict(commit=C, verify="blob", repo="france-law", blob_map="m.tsv.gz", prefix="")


def rec(name, **kw):
    r = dict(unit="2:t", act=name, path=name + ".md", work="w:2:t/" + name, expression="current", holding="2:t",
             retrieved_from="file:/fixture/" + name)
    r.update(kw)
    return r


def c01(b):
    res, _ = checks.run_all(b)
    return next(r for r in res if r["check"] == "C01_acquisition")


def test_git_blob_matches_git():
    for d in (b"", b"hello\n", DOC):
        g = subprocess.run(["git", "hash-object", "--stdin"], input=d, capture_output=True, check=True).stdout
        assert acq.git_blob(d) == g.decode().strip()


def test_commit_only_when_blob_equal():
    ok = acq.basis(UB, acq.git_blob(DOC), DOC)
    assert ok["commit"] == C and "retrieval_gap" not in ok
    assert "commit" not in acq.basis(UB, acq.git_blob(DOC + b" "), DOC)
    assert "commit" not in acq.basis(UB, None, DOC)
    assert acq.basis(UB, None, DOC)["retrieval_gap"] == acq.GAP


def test_meta_commit_and_release():
    assert acq.basis(dict(commit=C, verify="meta"), None, DOC)["commit"] == C
    r = acq.basis(dict(release=C, release_basis="corpus.json source_revision"), None, DOC)
    assert r["release"] == C and "commit" not in r


def test_front_matter_archive_revision_and_utc():
    d = b"---\ntitle: x\narchive_revision: " + C.encode() + b"\nretrieved_on: 2026-12-15T18:31:08Z\n---\nArt. 1\n"
    r = acq.basis({}, None, d)
    assert r["release"] == C and r["retrieved_at"] == "2026-12-15T18:31:08Z"
    d2 = b"---\nsource_retrieved_at: 2026-12-15T18:31:08.487386+00:00\n---\nArt. 1\n"
    assert acq.basis({}, None, d2)["retrieved_at"] == "2026-12-15T18:31:08.487386Z"
    for v in (b"2026-12-15", b"2026-12-15T18:31:08+01:00", b"15/12/2026", b"abc"):
        r = acq.basis({}, None, b"---\nretrieved: " + v + b"\n---\nArt. 1\n")
        assert "retrieved_at" not in r and r["retrieval_gap"] == acq.GAP
    assert "release" not in acq.basis({}, None, b"---\narchive_revision: 4230b8\n---\nx\n")


def test_blob_rows_prefix(tmp_path):
    p = tmp_path / "m.tsv.gz"
    with gzip.open(p, "wt") as f:
        f.write("2000/01/a.md\taaa\n2000/01/b.md\tbbb\n")
    assert acq.blob_rows(str(p), "", {"2000/01/b.md", "zz.md"}) == {"2000/01/b.md": "bbb"}


def test_rows_pass_c01_with_basis_and_fail_with_gap():
    b, _ = bundle([(rec("a1", **acq.basis(UB, acq.git_blob(DOC), DOC)), DOC)])
    a = b.rows("acquisition")[0]
    assert a["commit"] == C and "bytes equal git blob" in a["retrieval_basis"]
    all_pass(b)
    d = DOC.replace(b"title", b"retrieved_at: 2026-12-11T07:49:34Z\ntitle")
    b, _ = bundle([(rec("a2", **acq.basis({}, None, d)), d)])
    assert b.rows("acquisition")[0]["retrieved_at"] == "2026-12-11T07:49:34Z"
    all_pass(b)
    # no basis: the row records the gap and C01 counts it (never a default)
    out = {}
    from compiler.frontends.gazette import adapter
    r = rec("a3", **acq.basis({}, None, DOC))
    adapter.acquisition_rows(out, r, DOC)
    assert out["acquisition"][0]["retrieval_gap"] == acq.GAP
    assert not any(out["acquisition"][0].get(k) for k in ("commit", "release", "retrieved_at"))


def test_distinct_basis_distinct_row():
    o1, o2 = {}, {}
    from compiler.frontends.gazette import adapter
    adapter.acquisition_rows(o1, rec("a", retrieved_at="2026-12-11T07:49:34Z"), DOC)
    adapter.acquisition_rows(o2, rec("a", retrieved_at="2026-12-12T07:49:34Z"), DOC)
    assert o1["acquisition"][0]["acquisition_id"] != o2["acquisition"][0]["acquisition_id"]


def test_unit_crawl_time_when_front_matter_has_none():
    ua = dict(retrieved_at="2026-12-14T16:02:59Z", retrieved_at_basis="corpus.json crawl.updated")
    r = acq.basis(ua, None, DOC)
    assert r["retrieved_at"] == "2026-12-14T16:02:59Z" and "retrieval_gap" not in r
    assert r["retrieval_basis"] == "corpus.json crawl.updated"
    d = b"---\ntitle: x\nretrieved_on: 2026-12-15T18:31:08Z\n---\nArt. 1\n"
    assert acq.basis(ua, None, d)["retrieved_at"] == "2026-12-15T18:31:08Z"     # the file's own time first
    assert acq.basis(dict(retrieved_at="2026-12-14"), None, DOC)["retrieval_gap"] == acq.GAP   # a day is no instant


def test_index_release_unit():
    ua = dict(release="index /x built_at 2026-12-15T14:17:11Z (META.json)", release_basis="index META.json built_at")
    r = acq.basis(ua, None, DOC)
    assert r["release"].startswith("index /x") and "retrieval_gap" not in r
