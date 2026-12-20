"""FLAG-20203: a shard holding two courts must count each reference under the court
of the decision whose tree holds the reference, not the last decision row."""
import json, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "tluse"))
import courts_refs5, crsum5

def _w(p, rows):
    with open(p, "w") as f:
        for r in rows: f.write(json.dumps(r) + "\n")

def _shard():
    d = tempfile.mkdtemp(); os.makedirs(d + "/tables"); os.makedirs(d + "/blobs")
    open(d + "/blobs/b1", "wb").write(b"see 12345/2020 and 67890/2021")
    _w(d + "/tables/decision.jsonl", [
        {"tree_id": "t:A", "decision_id": "dA", "court_id": "fr-cass", "official_ids": [["n", "11111/2019"]]},
        {"tree_id": "t:B", "decision_id": "dB", "court_id": "nl-hr", "official_ids": [["n", "12345/2020"]]}])
    _w(d + "/tables/node.jsonl", [
        {"node_key": "n:" + "a" * 30, "tree_id": "t:A"},
        {"node_key": "n:" + "b" * 30, "tree_id": "t:B"}])
    _w(d + "/tables/reference.jsonl", [
        {"ref_id": "r1", "from_key": "n:" + "a" * 30, "resolution": "unresolved", "cited_as": "docket",
         "ext": {"type": "case"}, "span": ["b1", 4, 14]},
        {"ref_id": "r2", "from_key": "n:" + "a" * 30, "resolution": "unresolved", "cited_as": "docket",
         "ext": {"type": "case"}, "span": ["b1", 19, 29]},
        {"ref_id": "r3", "from_key": "n:" + "b" * 30, "resolution": "unresolved", "cited_as": "docket",
         "ext": {"type": "case"}, "span": ["b1", 4, 14]},
        {"ref_id": "r4", "from_key": "n:" + "z" * 30, "resolution": "unresolved", "span": ["b1", 0, 3]}])
    return d

def test_per_court_counts():
    o = courts_refs5.run(_shard(), "j", "s0")
    bc = o["by_court"]
    assert bc["fr-cass"]["refs"] == 2 and bc["nl-hr"]["refs"] == 1
    assert bc["fr-cass"]["decisions"] == 1 and bc["nl-hr"]["decisions"] == 1
    assert bc["?unmapped"]["counts"]["bad:from_key_not_in_tree"] == 1

def test_same_court_matching_not_crossed():
    s = crsum5.summarise([courts_refs5.run(_shard(), "j", "s0")])
    # 12345/2020 is held by nl-hr: matches when cited from nl-hr, not from fr-cass
    assert s["strict"]["nl-hr"].get("strict_same_court_match") == 1
    assert s["strict"]["fr-cass"].get("strict_same_court_match", 0) == 0
    assert s["by_court"]["j|fr-cass"]["refs"] == 2

def test_shared_suffix_keys_not_merged():
    """FLAG-20208: two node keys with the same last 20 characters must stay apart."""
    d = tempfile.mkdtemp(); os.makedirs(d + "/tables"); os.makedirs(d + "/blobs")
    open(d + "/blobs/b1", "wb").write(b"see 12345/2020")
    suf = "s" * 20
    _w(d + "/tables/decision.jsonl", [
        {"tree_id": "t:A", "decision_id": "dA", "court_id": "fr-cass", "official_ids": []},
        {"tree_id": "t:B", "decision_id": "dB", "court_id": "nl-hr", "official_ids": []}])
    _w(d + "/tables/node.jsonl", [
        {"node_key": "n:AAAA" + suf, "tree_id": "t:A"},
        {"node_key": "n:BBBB" + suf, "tree_id": "t:B"}])
    _w(d + "/tables/reference.jsonl", [
        {"ref_id": "r1", "from_key": "n:AAAA" + suf, "resolution": "unresolved", "span": ["b1", 4, 14]},
        {"ref_id": "r2", "from_key": "n:CCCC" + suf, "resolution": "unresolved", "span": ["b1", 4, 14]}])
    bc = courts_refs5.run(d, "j", "s0")["by_court"]
    assert bc["fr-cass"]["refs"] == 1
    assert "nl-hr" not in bc or bc["nl-hr"]["refs"] == 0
    assert bc["?unmapped"]["counts"]["bad:from_key_not_in_tree"] == 1
