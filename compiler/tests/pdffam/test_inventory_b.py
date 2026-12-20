"""inventory: retrieval details from unit manifests (facsimile manifest.json lists, MANIFEST.json acts[],
manifest.tsv, corpus.json source), source_pdf links, UTC normalisation of retrieved_at, licence
not_recorded with a note."""
import hashlib, json, os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import inventory as I

H = lambda b: hashlib.sha256(b).hexdigest()


def put(d, rel, data):
    p = os.path.join(d, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(data if isinstance(data, bytes) else data.encode())


def recs(d):
    r, s = I.unit_records("2:t", d)
    return {x["path"]: x for x in r}, s


def test_facsimile_manifest_list_links_unlinked_pdf():
    with tempfile.TemporaryDirectory() as d:
        put(d, "facsimiles-x-bulk/aa.pdf", b"%PDF-1 aa")
        put(d, "facsimiles-x-bulk/bb.pdf", b"%PDF-1 bb")
        put(d, "acts/s/2024/k-bb.md", "---\ntitle: B\n---\nbody\n")
        put(d, "facsimiles-x-bulk/manifest.json", json.dumps([
            dict(url="https://ex.gov/aa.pdf", sha256=H(b"%PDF-1 aa"), retrieved_at="2026-12-14T17:16:31Z",
                 facsimile_path="facsimiles-x-bulk/aa.pdf", corpus_paths=[]),
            dict(url="https://ex.gov/bb.pdf", source_sha256=H(b"%PDF-1 bb"),
                 facsimile_path="facsimiles-x-bulk/bb.pdf", corpus_path="acts/s/2024/k-bb.md")]))
        by, s = recs(d)
        a, b = by["facsimiles-x-bulk/aa.pdf"], by["facsimiles-x-bulk/bb.pdf"]
        assert a["retrieved_from"] == "https://ex.gov/aa.pdf" and a["retrieved_at"] == "2026-12-14T17:16:31Z"
        assert a["act"] is None and a["linked_by"] == "manifest.json" and a["stated_sha_ok"] is True
        assert b["act"] == "acts/s/2024/k-bb.md" and b["retrieved_from"] == "https://ex.gov/bb.pdf"
        assert s["unlinked"] == 1          # aa has retrieval details but no act file: still counted


def test_manifest_hash_mismatch_is_false():
    with tempfile.TemporaryDirectory() as d:
        put(d, "facsimiles-x/aa.pdf", b"%PDF-1 aa")
        put(d, "facsimiles-x/manifest.json", json.dumps([dict(url="https://ex.gov/aa.pdf", sha256=H(b"other"),
                                                               facsimile_path="facsimiles-x/aa.pdf")]))
        by, _ = recs(d)
        assert by["facsimiles-x/aa.pdf"]["stated_sha_ok"] is False


def test_MANIFEST_acts_and_bare_source_pdf():
    with tempfile.TemporaryDirectory() as d:
        put(d, "acts/2026/lc-227.pdf", b"%PDF-1 lc")
        put(d, "acts/2026/lc-227.md", "---\ntitle: \"LC 227\"\nsource: \"https://ex.br/lc.pdf\nsource_pdf: \"lc-227.pdf\"\n"
            "source_pdf_sha256: \"%s\"\n---\nbody\n" % H(b"%PDF-1 lc"))
        put(d, "MANIFEST.json", json.dumps({"acts": [dict(file="acts/2026/lc-227.pdf", source_url="https://ex.br/lc.pdf",
                                                           sha256=H(b"%PDF-1 lc"))]}))
        r = recs(d)[0]["acts/2026/lc-227.pdf"]
        assert r["act"] == "acts/2026/lc-227.md" and r["retrieved_from"] == "https://ex.br/lc.pdf"
        assert r["stated_sha_ok"] is True


def test_manifest_tsv_file_and_path_stem():
    with tempfile.TemporaryDirectory() as d:
        put(d, "witnesses/loi/2025/a-fr.pdf", b"%PDF-1 a")
        put(d, "witnesses/regulation/1997/re-12-en.pdf", b"%PDF-1 r")
        put(d, "acts/regulation/1997/re-12-en.md", "---\ntitle: R\n---\nbody\n")
        put(d, "manifest.tsv", "number\tpayload_url\tsha256\tfile\ttext_file\n1\thttps://ex.bf/a.pdf\t%s\t"
            "witnesses/loi/2025/a-fr.pdf\tacts/loi/2025/a-fr.md\n" % H(b"%PDF-1 a"))
        by = recs(d)[0]
        assert by["witnesses/loi/2025/a-fr.pdf"]["retrieved_from"] == "https://ex.bf/a.pdf"
        put(d, "manifest.tsv", "slug\tsource_url\tsha256\tpath_stem\nre\thttps://ex.et/re.pdf\t%s\t"
            "regulation/1997/re-12-en\n" % H(b"%PDF-1 r"))
        r = recs(d)[0]["witnesses/regulation/1997/re-12-en.pdf"]
        assert r["retrieved_from"] == "https://ex.et/re.pdf" and r["act"] == "acts/regulation/1997/re-12-en.md"


def test_corpus_json_source_for_matching_hash_only():
    with tempfile.TemporaryDirectory() as d:
        put(d, "sources/g.pdf", b"%PDF-1 g")
        put(d, "sources/other.pdf", b"%PDF-1 o")
        put(d, "corpus.json", json.dumps(dict(source="https://ex.in/g.pdf", source_sha256=H(b"%PDF-1 g"))))
        by = recs(d)[0]
        assert by["sources/g.pdf"]["retrieved_from"] == "https://ex.in/g.pdf"
        assert by["sources/other.pdf"]["retrieved_from"] is None


def test_retrieved_at_utc_normalised():
    assert I.utc_norm("2026-12-01T10:00:00+00:00") == ("2026-12-01T10:00:00Z", None)
    assert I.utc_norm("2026-12-01T10:00:00Z") == ("2026-12-01T10:00:00Z", None)
    assert I.utc_norm("2026-12-01T10:00:00.5+00:00") == ("2026-12-01T10:00:00.5Z", None)
    assert I.utc_norm("2026-12-01T10:00:00+01:00") == (None, "2026-12-01T10:00:00+01:00")
    assert I.utc_norm("2026-12-01") == (None, "2026-12-01")
    assert I.utc_norm(None) == (None, None)


def test_licence_not_recorded_has_note():
    with tempfile.TemporaryDirectory() as d:
        put(d, "x.pdf", b"%PDF-1 x")
        r = recs(d)[0]["x.pdf"]
        assert r["licence"] == "not_recorded" and r["ext"]["licence_note"]
        put(d, "LICENSE", "Public domain (official text)\n")
        r = recs(d)[0]["x.pdf"]
        assert r["licence"].startswith("Public domain") and "licence_note" not in r["ext"]


def test_source_pdf_url_and_source_file_link():
    with tempfile.TemporaryDirectory() as d:
        put(d, "sources/gh-a.pdf", b"%PDF-1 g")
        put(d, "acts/a.md", "---\ntitle: A\nsource_pdf: \"https://rep.gh/b/download\"\nsource_file: \"sources/gh-a.pdf\"\n"
            "retrieved_at: \"2026-12-01T10:00:00+00:00\"\n---\nbody\n")
        r = recs(d)[0]["sources/gh-a.pdf"]
        assert r["act"] == "acts/a.md" and r["retrieved_from"] == "https://rep.gh/b/download"
        assert r["retrieved_at"] == "2026-12-01T10:00:00Z"


def test_retrieved_at_mtime_fallback():
    with tempfile.TemporaryDirectory() as d:
        put(d, "x.pdf", b"%PDF-1 x")
        os.utime(os.path.join(d, "x.pdf"), (1797334058, 1797334058))
        r = recs(d)[0]["x.pdf"]
        assert r["retrieved_at"] == "2026-12-15T11:27:38Z" and r["ext"]["retrieval_basis"] == "held_copy_mtime"
        put(d, "acts/a.md", "---\ntitle: A\nsource_file: \"y.pdf\"\nretrieved_at: \"2026-12-01T10:00:00+01:00\"\n---\nb\n")
        put(d, "acts/y.pdf", b"%PDF-1 y")
        os.utime(os.path.join(d, "acts/y.pdf"), (1797334058, 1797334058))
        r = recs(d)[0]["acts/y.pdf"]
        assert r["retrieved_at"] == "2026-12-15T11:27:38Z" and r["ext"]["retrieved_at_raw"] == "2026-12-01T10:00:00+01:00"
        put(d, "acts/b.md", "---\ntitle: B\nsource_file: \"z.pdf\"\nretrieved_at: \"2026-12-01T10:00:00Z\"\n---\nb\n")
        put(d, "acts/z.pdf", b"%PDF-1 z")
        r = recs(d)[0]["acts/z.pdf"]
        assert r["retrieved_at"] == "2026-12-01T10:00:00Z" and r["ext"]["retrieval_basis"] == "stated"
