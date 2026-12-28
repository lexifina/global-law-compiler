"""The two K1 unit builders give the same rows, and done markers that k1_global accepts as describing the index."""
import json
import os
import sys

import pyarrow as pa
import pyarrow.parquet as pq

BIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/provenance_keys")


def test_both_builders_agree_and_describe_the_index_file(tmp_path, monkeypatch):
    monkeypatch.setenv("K1_GLC", os.path.join(BIN, "../.."))
    monkeypatch.setenv("K1_ROOT", str(tmp_path))
    monkeypatch.syspath_prepend(BIN)
    for m in ("k1_unit", "k1_unit_sql"):
        monkeypatch.delitem(sys.modules, m, raising=False)
    import k1_unit
    import k1_unit_sql
    d = tmp_path / "index" / "xx"
    d.mkdir(parents=True)
    (d / "META.json").write_text(json.dumps({"cc": "xx"}))
    rows = [("a#1", "a", 1, ["art:1"], "one"), ("a#2", "a", 2, ["art:1"], "two"), ("a#3", "a", 3, ["art:1"], "two"),
            ("b#1", "b", 1, ["art:1", None, "p:2"], "three"), ("c#1", None, None, None, "no act")]
    pq.write_table(pa.table({"prov_id": [r[0] for r in rows], "act_id": [r[1] for r in rows], "seq": [r[2] for r in rows],
                             "path": pa.array([r[3] for r in rows], pa.list_(pa.string())),
                             "text": [r[4] for r in rows]}), str(d / "provisions.parquet"))
    pq.write_table(pa.table({"act_id": ["a", "b"], "title": ["An act on the first subject of all", "Short"]}), str(d / "acts.parquet"))
    out, st = {}, os.stat(d / "provisions.parquet")
    for name, main in (("py", k1_unit.main), ("sql", k1_unit_sql.main)):
        main(str(tmp_path / name), "national", "xx", str(d))
        done = json.loads((tmp_path / name / "done/national/xx.json").read_text())
        assert (done["index_path"], done["index_bytes"], done["index_mtime"]) \
            == ("/index/xx/provisions.parquet", st.st_size, int(st.st_mtime))
        occ = pq.read_table(str(tmp_path / name / "occ/national/xx.parquet")).to_pylist()
        acts = pq.read_table(str(tmp_path / name / "acts/national/xx.parquet")).to_pylist()
        out[name] = sorted(occ, key=lambda r: r["prov_id"]), acts, {k: v for k, v in done.items() if k not in ("builder", "seconds")}
    assert out["py"] == out["sql"] and len(out["py"][0]) == len(rows)
