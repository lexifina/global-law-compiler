"""K15 (18 Dec 2026): corrected private copies (idx-fix) get occurrence rows under the key of the national provision they
restate, matched one to one by id, by unique words within the act, or by the layout table with the same words; never minted."""
import importlib.util
import os

import pytest

duckdb = pytest.importorskip("duckdb")
pa = pytest.importorskip("pyarrow")
pq = pytest.importorskip("pyarrow.parquet")

HERE = os.path.dirname(os.path.abspath(__file__))
K1 = os.path.join(HERE, "..", "..", "..", "tools", "provenance_keys", "k1_global.py")


def test_copy_rows_take_the_national_key(tmp_path, monkeypatch):
    monkeypatch.setenv("K1_ROOT", str(tmp_path))
    spec = importlib.util.spec_from_file_location("k1_global_copies", K1)
    k1 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(k1)
    d = tmp_path / "data/lint/work/accuracy/structure/idx-fix/xx"
    d.mkdir(parents=True)
    rows = [  # prov_id, act_id, path, text_sha256
        ("a#art:1", "a", ["art:1"], "t1"),            # same id
        ("a#doc:2/art:1", "a", ["doc:2", "art:1"], "t2"),   # renamed, words once in the act: national a#art:1~2
        ("a#doc:2/art:2", "a", ["doc:2", "art:2"], "t3"),   # renamed, words twice in the national act: no row
        ("b#x", "b", ["x"], "t9"),                    # words nowhere: no row
    ]
    pq.write_table(pa.table({"prov_id": [r[0] for r in rows], "act_id": [r[1] for r in rows], "seq": list(range(4)),
                             "path": [r[2] for r in rows], "text_sha256": [r[3] for r in rows], "file": ["f"] * 4,
                             "line_start": [1] * 4, "line_end": [1] * 4}), str(d / "provisions.parquet"))
    con = duckdb.connect()
    con.execute("CREATE TABLE prov (provision_key VARCHAR, address VARCHAR, level VARCHAR, unit VARCHAR, prov_id VARCHAR, "
                "act_id VARCHAR, text_sha256 VARCHAR, jurisdiction VARCHAR, country VARCHAR)")
    con.executemany("INSERT INTO prov VALUES (?, ?, 'national', 'xx', ?, ?, ?, 'xx', 'xx')", [
        ("p:1", "leg:xx/h:a#art:1", "a#art:1", "a", "t1"), ("p:2", "leg:xx/h:a#art:1~bt2", "a#art:1~2", "a", "t2"),
        ("p:3", "leg:xx/h:a#art:3", "a#art:3", "a", "t3"), ("p:4", "leg:xx/h:a#art:4", "a#art:4", "a", "t3")])
    st = {}
    assert k1.copy_occurrences(con, str(tmp_path), [], st) == ["idx-fix"]
    got = {r[0]: r[1:] for r in duckdb.connect().execute(
        f"SELECT prov_id, provision_key, address, level, unit, label_path, flags FROM read_parquet('{tmp_path}/provisions-idx-fix.parquet')").fetchall()}
    assert got == {"a#art:1": ("p:1", "leg:xx/h:a#art:1", "idx-fix", "xx", "art:1", "copy:id"),
                   "a#doc:2/art:1": ("p:2", "leg:xx/h:a#art:1~bt2", "idx-fix", "xx", "doc:2/art:1", "copy:act+words")}
    assert st["copy_rows"] == {"idx-fix/xx": {"rows": 4, "keyed": 2}}
