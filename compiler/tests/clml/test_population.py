"""Population summary: counts, works equality and legacy-shortfall explanations from bundle tables."""
import json, os
from frontends.clml import population


def _w(p, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def test_summary(tmp_path):
    g = str(tmp_path / "gen"); m = str(tmp_path / "manifest.tsv")
    open(m, "w").write("id\tversion\nuksi/2020/1\tmade\nuksi/2020/2\tmade\n")
    _w(g + "/s00/stats.jsonl", [
        {"id": "uksi/2020/1", "stated": 3, "provisions": 3, "sha_ok": True, "nodes": 10, "references": 2, "unparsed": 0},
        {"id": "uksi/2020/2", "stated": 2, "provisions": 1, "sha_ok": True, "nodes": 5, "references": 0, "unparsed": 0}])
    _w(g + "/s00/tables/rendition.jsonl", [{"work": "w:gb/uksi/2020/1"}, {"work": "w:gb/uksi/2020/2"}])
    _w(g + "/s00/tables/index_act.jsonl", [
        {"act": "uksi/2020/1", "provisions": 4, "explanation": "x", "crosswalk": {"unit_basis": {"a": "Number in P"}}},
        {"act": "uksi/2020/2", "provisions": 2}])
    s = population.summarise(g, m)
    assert (s["files"], s["errors"], s["count_equal"], s["text_exact"]) == (2, 0, 1, 2)
    assert s["works_equal"] and s["manifest_works"] == 2  # header row is not a work
    assert (s["legacy_shortfall"], s["legacy_explained"], s["legacy_unexplained"]) == (2, 1, 1)
    assert s["unexplained_examples"] == ["uksi/2020/2"]


def test_shards_and_tree_verdicts(tmp_path):
    """Per shard: attempts, emitted complete trees, held, errors and the process exit kept apart
    (verdicts.shard_outcome); per tree: replay verdicts with a denominator of one as-received text."""
    g = str(tmp_path / "gen"); lists = str(tmp_path / "shards")
    os.makedirs(lists)
    open(lists + "/s00.txt", "w").write("a\nb\n")
    open(lists + "/s01.txt", "w").write("c\nd\n")
    _w(g + "/s00/stats.jsonl", [
        {"id": "a", "stated": 2, "provisions": 2, "sha_ok": True, "tree_id": "t:1"},
        {"id": "b", "stated": None, "provisions": 1, "sha_ok": True, "tree_id": "t:2"}])
    _w(g + "/s01/stats.jsonl", [
        {"id": "c", "stated": 2, "provisions": 1, "sha_ok": False, "tree_id": "t:3"},
        {"id": "d", "error": "ScanError: x"}])
    os.makedirs(g + "/run")
    json.dump({"shard": "s00", "exit_code": 0}, open(g + "/run/s00.json", "w"))
    json.dump({"shard": "s01", "exit_code": 0}, open(g + "/run/s01.json", "w"))
    r = population.shards(g, lists)
    assert r["shards"] == 2 and r["publishable"] == 1
    s0, s1 = r["by_shard"]["s00"], r["by_shard"]["s01"]
    assert (s0["attempted"], s0["emitted"], s0["complete_trees"], s0["error"], s0["publish"]) == (2, 2, 2, 0, True)
    assert (s1["emitted"], s1["error"], s1["publish"]) == (1, 1, False) and "error" in s1["reasons"]
    assert r["trees"] == {"pass": 2, "fail": 1}
    assert r["tree_checks"]["stated_count"] == {"applicable": 2, "pass": 1}
    assert r["tree_checks"]["text_rebuilt_exact"] == {"applicable": 3, "pass": 2}


def test_shard_without_run_record(tmp_path):
    g = str(tmp_path / "gen"); lists = str(tmp_path / "shards")
    os.makedirs(lists); open(lists + "/s00.txt", "w").write("a\n")
    _w(g + "/s00/stats.jsonl", [{"id": "a", "stated": 1, "provisions": 1, "sha_ok": True, "tree_id": "t:1"}])
    r = population.shards(g, lists)
    assert r["publishable"] == 0 and "exit" in r["by_shard"]["s00"]["reasons"]
