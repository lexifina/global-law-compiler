"""inventory.units: coverage-map rows marked eligible join the family list; gaps and barred roots never do."""
import json, os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import inventory as I


def test_extra_rows(tmp_path):
    cen = tmp_path / "c.jsonl"; fam = tmp_path / "f.txt"; ex = tmp_path / "x.tsv"
    sealed = tmp_path / "sealed"; sealed.mkdir(); (sealed / "SEALED.md").write_text("x")
    cen.write_text(json.dumps({"u": "n:aa", "root": "/r/aa"}) + "\n")
    fam.write_text("n:aa\t1\n")
    ex.write_text("# head\n" + "\n".join([
        "2:bb\t/r/bb\t9\teligible", "l:cc\t/r/cc\t5\tno_pdf_bytes_held", "l:dd\t/r/dd\t4\tpath_not_held",
        "i:ee\t/r/coe-ecthr-x\t1\teligible", "s:ff\t%s\t1\teligible" % sealed, "n:aa\t/r/other\t1\teligible"]) + "\n")
    got = I.units(str(cen), str(fam), str(ex))
    assert got == [("n:aa", "/r/aa"), ("2:bb", "/r/bb")]


def test_shipped_extra_list_is_well_formed():
    rows = I.extra_units()
    assert rows, "covmap_extra.tsv holds the coverage-map assignment"
    assert all(u[:2] in ("n:", "s:", "l:", "2:", "i:") and r.startswith("/data/lint/") for u, r in rows)
    assert not any(I.barred(r) for _, r in rows)


def test_payload_hash_links_only_a_held_pdf(tmp_path):
    import hashlib
    (tmp_path / "facsimiles").mkdir(); (tmp_path / "acts").mkdir()
    (tmp_path / "facsimiles" / "a.pdf").write_bytes(b"%PDF-a")
    h = hashlib.sha256(b"%PDF-a").hexdigest()
    (tmp_path / "acts" / "a.md").write_text('---\ntitle: "A"\nsource_url: "https://x.invalid/a.pdf"\nsource_payload_sha256: "%s"\n---\nx\n' % h)
    (tmp_path / "acts" / "b.md").write_text('---\ntitle: "B"\nsource_payload_sha256: "%s"\n---\nx\n' % ("0" * 64))
    recs, s = I.unit_records("2:t", str(tmp_path))
    assert s["unlinked"] == 0 and recs[0]["act"] == "acts/a.md"
    assert recs[0]["stated_sha_note"] == "match" and recs[0]["retrieved_from"] == "https://x.invalid/a.pdf"
    assert I.stated_sha({"source_payload_sha256": "0" * 64}, h, {h}) == (None, "none")
