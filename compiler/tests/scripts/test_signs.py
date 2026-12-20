"""signs.py: index label rate, sibling-shared-label rate (FLAG-10175 negative) and the four signs."""
import hashlib
import json

import pyarrow as pa
import pyarrow.parquet as pq

from scripts import signs as S


def test_index_row_agree_and_disagree():
    assert S.index_row("ko-Kore/1", ["art:1-2"], None, "\uc81c1\uc870\uc7582(x) y") == (False, True, True, ("art", "1_2"))
    # hook reads 5 but the path says art:6: read, not agreeing
    assert S.index_row("ar-Arab/1", ["art:6"], "\u0627\u0644\u0645\u0627\u062f\u0629 5", "") [:3] == (True, True, False)
    # a Latin word the Arabic grammar has no rule for is not read (Art./Article are read: Maghreb
    # files print French article headings, B1.3 i289)
    assert S.index_row("ar-Arab/1", ["art:1"], "Section 1", "x")[:2] == (True, False)
    # no grammar: abstain
    assert S.index_row(None, ["art:1"], "\u0627\u0644\u0645\u0627\u062f\u0629 1", "")[1] is False


def test_shared_rate_same_parent_only():
    # FLAG-10175 negative: equal numerals under different parents never count as shared
    assert S.shared_rate({"p1": ["1", "2"], "p2": ["1", "2"]}) == (0, 4)
    # same-parent positive
    assert S.shared_rate({"p1": ["1", "1", "2", None]}) == (2, 3)


def test_signs_thresholds():
    s = S.signs(10, 3, 100, 79, 1000, 499, 21, 100)
    assert (s["a_trip"], s["b_trip"], s["c_trip"], s["d_trip"]) == (True, True, True, True)
    s = S.signs(10, 2, 100, 80, 1000, 500, 20, 100)
    assert (s["a_trip"], s["b_trip"], s["c_trip"], s["d_trip"]) == (False, False, False, False)
    assert S.signs(0, 0, 0, 0, 0, 0, 0, 0)["a"] is None


def test_measure_index(tmp_path):
    d = tmp_path / "kr"
    d.mkdir()
    rows = {"act_id": ["a", "a", "a", "b"], "path": [["art:1"], ["art:2"], ["art:2"], ["text"]],
            "label_raw": [None, None, None, None],
            "text": ["\uc81c1\uc870(x) y", "\uc81c2\uc870 z", "\uc81c2\uc870 w", "\ubcf8\ubb38"],
            "context": [[], [], [], []]}
    pq.write_table(pa.table(rows), d / "provisions.parquet")
    r = S.measure_index("kr", "ko-Kore/1", str(d / "provisions.parquet"))
    assert r["prov"] == 4 and r["base"] == 0 and r["hook_read"] == 3 and r["hook_agree"] == 3
    assert r["sib_hook_shared"] == 2 and r["sib_hook_labelled"] == 3
    assert r["acts"] == 2 and r["acts_no_prov"] == 1
    assert r["signs"]["a"] == 0.5 and r["signs"]["b"] == 1.0


TXT = "\u7b2c\u4e00\u6761 \u76ee\u7684\u3002\n\u7b2c\u4e8c\u6761 \u5b9a\u7fa9\u3002\n"


def test_measure_trees_flat_lane(tmp_path):
    sd = tmp_path / "s00"
    (sd / "tables").mkdir(parents=True)
    (sd / "blobs").mkdir()
    raw = TXT.encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()
    (sd / "blobs" / sha).write_bytes(raw)
    cut = raw.index("\u7b2c\u4e8c".encode("utf-8"))
    nodes = [
        {"kind": "instrument", "tree_id": "t1", "ext": {"unit": "n:jp", "act": "x"}, "segments": [[sha, 0, len(raw)]]},
        {"kind": "provision", "tree_id": "t1", "parent_key": "p", "label_source": "counted",
         "ext": {"file": "f", "path": ["text"]}, "segments": [[sha, 0, cut]]},
        {"kind": "provision", "tree_id": "t1", "parent_key": "p", "label_source": "counted",
         "ext": {"file": "f", "path": ["text"]}, "segments": [[sha, cut, len(raw)]]},
    ]
    (sd / "tables" / "node.jsonl").write_text("".join(json.dumps(n, ensure_ascii=True) + "\n" for n in nodes))
    idx = tmp_path / "idx" / "jp"
    idx.mkdir(parents=True)
    pq.write_table(pa.table({"act_id": ["x", "x"], "path": [["art:1"], ["art:2"]]}), idx / "provisions.parquet")
    cov = {"n:jp": {"grammar": "ja-Jpan/1", "languages": "ja", "script": "Jpan"}}
    rows = S.summarise(S.measure_trees(str(sd), cov), str(tmp_path / "idx"))
    (r,) = rows
    assert r["provisions"] == 2 and r["hook_read"] == 2 and r["lane_text"] == 0
    assert r["index_labels"] == 2 and r["lane_found"] == 0 and r["hook_found"] == 2
    assert r["lane"]["b_trip"] is True and r["hook"]["b_trip"] is False
    assert r["sib_hook"] == [0, 2]


def test_norm_num_zero_padding_and_suppl_suffix():
    from scripts.signs import norm_num, num_agree
    assert norm_num("015") == "15"
    assert norm_num("0") == "0"
    assert norm_num("8.2") == norm_num("8_2") == "8_2"
    assert num_agree("buchik", norm_num("20131211-24963"), "24963")
    assert not num_agree("art", norm_num("20131211-24963"), "24963")
    assert not num_agree("art", "15", None)


def test_tables_render():
    from scripts.signs import tables, signs
    r = {"cc": "xx", "grammar": "ru-Cyrl/1", "prov": 10, "base": 5, "hook_read": 8, "hook_agree": 8,
         "signs": signs(4, 1, 10, 8, 100, 90, 0, 8)}
    t = tables([r, dict(r, cc="yy", grammar=None)])
    assert "| Cyrl | 1 | 10 | 50.0 | 80.0 | 100.0 |" in t
    assert "| yy | none |" in t
    assert "Signs tripped over 2 units: a 2, b 0, c 0, d 0" in t
