"""tools/fmx_instruments_meta.py: instrument Formex rows mapped from the canonical metadata. Synthetic rows."""
import importlib.util, json, os

_P = os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools", "fmx_instruments_meta.py")
_s = importlib.util.spec_from_file_location("fim", _P)
fim = importlib.util.module_from_spec(_s)
_s.loader.exec_module(fim)


def _w(tmp_path, rows):
    p = tmp_path / "m.jsonl"
    p.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return str(p)


def test_instrument_and_manifestation_rows(tmp_path):
    rows = [{"celex": "32005R0005", "text_file": "instruments/32005R0005.fmx4.zip", "sha256": "a" * 64,
             "retrieval_url": "https://x/zip", "archive_retrieved_utc": "2026-12-14T16:26:42+00:00",
             "archive_sha256": "b" * 64, "members_sha256": {"A.xml": "c"}, "acquisition": {"method": "m"},
             "text_representation": "official_native_formex_members"},
            {"celex": "32005D0395", "text_file": "instruments/32005D0395.fmx4.zip", "sha256": "d" * 64,
             "acquisition": {"source_url": "https://y/zip", "retrieved_utc": "2026-12-14T16:05:10Z"}},
            {"celex": "32019L0001", "text_file": "instruments/32019L0001.md"},
            {"celex": "12016E/TXT", "text_file": "instruments/x.md", "manifestations": [
                {"celex": "12016ME/TXT", "path": "manifestations/c.fmx4.zip", "format": "fmx4.zip"},
                {"celex": "12016ME/TXT", "path": "manifestations/c.html", "format": "html"}]}]
    inst, man = fim.rows(_w(tmp_path, rows))
    assert [z["celex"] for z in inst] == ["32005R0005", "32005D0395"]
    a, b = inst
    assert a["path"] == "instruments/32005R0005.fmx4.zip" and a["source_url"] == "https://x/zip"
    assert a["retrieved_utc"] == "2026-12-14T16:26:42+00:00" and a["version_date"] is None
    assert "source_archive_sha256=" + "b" * 64 in a["note"] and a["members_sha256"] == {"A.xml": "c"}
    assert b["source_url"] == "https://y/zip" and b["retrieved_utc"] == "2026-12-14T16:05:10Z"
    assert "source_archive_sha256" not in b["note"]
    assert [(z["celex"], z["record_celex"]) for z in man] == [("12016ME/TXT", "12016E/TXT")]


def test_rows_read_by_run_meta(tmp_path):
    from compiler.frontends.fmx import run
    rows = [{"celex": "32005R0005", "text_file": "instruments/32005R0005.fmx4.zip", "sha256": "a" * 64,
             "retrieval_url": "https://x/zip", "archive_retrieved_utc": "2026-12-14T16:26:42+00:00",
             "members_sha256": "{\x27A.xml\x27: \x27c\x27}"}]
    inst, man = fim.rows(_w(tmp_path, rows))
    p = tmp_path / "flat.jsonl"
    p.write_text("".join(json.dumps(z) + "\n" for z in inst + man), encoding="utf-8")
    got = run.meta(str(p))
    assert len(got) == 1 and got[0]["members_sha256"] == {"A.xml": "c"}
