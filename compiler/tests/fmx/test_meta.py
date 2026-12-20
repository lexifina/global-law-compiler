"""run.meta reads both a flat zip list and the canonical nested corpus metadata. Synthetic rows."""
import json
from compiler.frontends.fmx import run


def _write(tmp_path, rows):
    p = tmp_path / "m.jsonl"
    p.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    return str(p)


def test_flat_rows_kept(tmp_path):
    rows = [{"celex": "32020R0001", "path": "manifestations/a.fmx4.zip", "sha256": "x"},
            {"celex": "32020R0002", "path": "manifestations/b.pdf"}]
    got = run.meta(_write(tmp_path, rows))
    assert [r["celex"] for r in got] == ["32020R0001"]


def test_nested_manifestations_flattened(tmp_path):
    rows = [{"celex": "12016E/TXT", "title": "t", "manifestations": [
                {"celex": "12016ME/TXT", "path": "manifestations/c.fmx4.zip", "format": "fmx4.zip",
                 "sha256": "y", "members_sha256": "{'A.xml': 'aa'}"},
                {"celex": "12016ME/TXT", "path": "manifestations/c.html", "format": "html"}]},
            {"celex": "32019L0001"}]
    got = run.meta(_write(tmp_path, rows))
    assert len(got) == 1
    z = got[0]
    assert z["celex"] == "12016ME/TXT" and z["record_celex"] == "12016E/TXT"
    assert z["members_sha256"] == {"A.xml": "aa"}
