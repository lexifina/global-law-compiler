"""goldsample.py on a synthetic corpus: the sample is blind (no hook answer in it), the key is kept
apart and matches the sample one to one, table-of-contents items are read by their heading text,
and the per-file grammar is chosen from the file's whole text."""
import json

from scripts import goldsample as G

TW = "中華民國八十年罪犯減刑條例\n公布日期：民國 79 年 12 月 29 日\n\n" + "".join(
    "- 第 %d 條: article/%d.md\n" % (i, i) for i in range(1, 30)) + "- 第 15-1 條: article/15-1.md\n" + "".join(
    "本條例所稱罪犯，係指受有期徒刑之宣告者，其刑期依本條例減輕之%d。\n" % i for i in range(30))
COV = "unit\tscript\tlanguages\tgrammar\nn:tw\tHant\tzh\tper-file\n"


def test_blind_sample_and_key(tmp_path, monkeypatch):
    d = tmp_path / "law" / "1990" / "C1"
    d.mkdir(parents=True)
    (d / "structure.md").write_text(TW, encoding="utf-8")
    cov = tmp_path / "cov.tsv"
    cov.write_text(COV, encoding="utf-8")
    monkeypatch.setattr(G, "LANES", [])
    monkeypatch.setattr(G, "CORPUS", {"Hant": [("n:tw", str(tmp_path / "law" / "19[5-9]?" / "*" / "structure.md"))]})
    out = tmp_path / "out"
    n = G.main(str(cov), str(out), per=20, seed=1)
    assert n == {"Hant": 20}
    sample = [json.loads(l) for l in open(out / "sample.jsonl", encoding="utf-8")]
    key = [json.loads(l) for l in open(out / "hook-key.jsonl", encoding="utf-8")]
    assert len(sample) == len(key) == 20
    assert [s["gold_id"] for s in sample] == [k["gold_id"] for k in key]
    for s in sample:
        assert set(s) == {"unit", "source", "line_no", "line", "gold_id", "script"}
    hits = {s["line"]: k for s, k in zip(sample, key) if k["label"] is not None}
    assert len(hits) == 10
    assert all(k["grammar"] == "zh-Hant/1" and k["kind"] == "provision" for k in hits.values())
    assert all(not l.endswith(".md") for l in hits)
    if "第 15-1 條" in hits:
        assert hits["第 15-1 條"]["label"] == "15-1"


def test_fresh_round_excludes_earlier_ids(tmp_path, monkeypatch):
    d = tmp_path / "law" / "1990" / "C1"
    d.mkdir(parents=True)
    (d / "structure.md").write_text(TW, encoding="utf-8")
    cov = tmp_path / "cov.tsv"
    cov.write_text(COV, encoding="utf-8")
    monkeypatch.setattr(G, "LANES", [])
    monkeypatch.setattr(G, "CORPUS", {"Hant": [("n:tw", str(tmp_path / "law" / "19[5-9]?" / "*" / "structure.md"))]})
    G.main(str(cov), str(tmp_path / "a"), per=10, seed=1)
    G.main(str(cov), str(tmp_path / "b"), per=10, seed=2, exclude=[str(tmp_path / "a" / "sample.jsonl")])
    ids = [{json.loads(l)["gold_id"] for l in open(tmp_path / r / "sample.jsonl", encoding="utf-8")} for r in "ab"]
    assert len(ids[0]) == len(ids[1]) == 10 and not ids[0] & ids[1]
