"""The fresh-sample draw is seeded, excludes the prototype acts and decodes spans."""
import hashlib
import json

from compiler.frontends.pl_prov import sample_effects as se


def _shard(root, name, file, text, action_rng, target_rng):
    sha = hashlib.sha256(text.encode()).hexdigest()
    sh = root / name
    (sh / "tables").mkdir(parents=True)
    (sh / "blobs").mkdir()
    (sh / "blobs" / sha).write_bytes(text.encode())
    (sh / "tables" / "tree.jsonl").write_text(json.dumps(
        {"build_spec": {"digests": {"file": file, "text": sha}}}) + "\n")
    e = {"effect_id": "e:" + sha[:8], "action": "substitute",
         "action_span": [sha, *action_rng], "target_raw": [sha, *target_rng],
         "anchor_raw": None, "position": None, "within": None,
         "ext": {"act": {"date": "2013-03-08"}, "acting_span": [sha, 0, len(text.encode())]}}
    (sh / "tables" / "effect.jsonl").write_text(json.dumps(e) + "\n")


def test_draw(tmp_path):
    gen = tmp_path / "gen1"
    t1 = "W ustawie § 28 otrzymuje brzmienie: x"
    _shard(gen, "s00", "rozporzadzenie/2014/1/par-001.md", t1, (16, 35), (10, 15))
    _shard(gen, "s01", "rozporzadzenie/2012/1542/par-002.md", t1 + " y", (16, 35), (10, 15))
    (gen / "s02.tmp").mkdir()
    proto = tmp_path / "p.json"
    proto.write_text(json.dumps([{"file": "rozporzadzenie/2012/1542/par-001.md",
                                  "act_id": "rozporzadzenie/2012/1542", "prov_id": "x"}]))
    out = tmp_path / "o.json"
    se.main(["--gen", str(gen), "--exclude", str(proto), "--n", "1", "--out", str(out)])
    d = json.loads(out.read_text())
    assert d["meta"]["pool"] == 1 and d["meta"]["rows_total"] == 2
    it = d["items"][0]
    assert it["file"] == "rozporzadzenie/2014/1/par-001.md"
    assert it["action_words"] == "otrzymuje brzmienie"
    assert it["target_words"] == "§ 28"
    assert it["text_sha_ok"] is True
    out2 = tmp_path / "o2.json"
    se.main(["--gen", str(gen), "--exclude", str(proto), "--n", "1", "--out", str(out2)])
    assert out2.read_text() == out.read_text()


def test_draw_excludes_several_fixtures(tmp_path):
    """--exclude may repeat; a {"meta", "items"} fixture without act_id excludes the act of each file."""
    gen = tmp_path / "gen1"
    t1 = "W ustawie § 28 otrzymuje brzmienie: x"
    _shard(gen, "s00", "rozporzadzenie/2014/1/par-001.md", t1, (16, 35), (10, 15))
    _shard(gen, "s01", "rozporzadzenie/2012/1542/par-002.md", t1 + " y", (16, 35), (10, 15))
    _shard(gen, "s02", "ustawa/2001/7/art-003.md", t1 + " z", (16, 35), (10, 15))
    p1 = tmp_path / "p.json"
    p1.write_text(json.dumps([{"file": "rozporzadzenie/2012/1542/par-001.md",
                               "act_id": "rozporzadzenie/2012/1542", "prov_id": "x"}]))
    p2 = tmp_path / "d.json"
    p2.write_text(json.dumps({"meta": {}, "items": [{"file": "ustawa/2001/7/art-009.md"}]}))
    out = tmp_path / "o.json"
    se.main(["--gen", str(gen), "--exclude", str(p1), "--exclude", str(p2), "--n", "1",
             "--seed", "20261216", "--out", str(out)])
    d = json.loads(out.read_text())
    assert d["meta"]["pool"] == 1 and d["meta"]["rows_total"] == 3
    assert d["meta"]["excluded_acts"] == 2 and d["meta"]["seed"] == 20261216
    assert d["items"][0]["file"] == "rozporzadzenie/2014/1/par-001.md"


def _shard_v2(root, name, file, text, action_rng, target_rng, other_file=None):
    """Current layout: tree rows carry expression (x:...#file), effects join via acting_node."""
    sha = hashlib.sha256(text.encode()).hexdigest()
    sh = root / name
    (sh / "tables").mkdir(parents=True)
    (sh / "blobs").mkdir()
    (sh / "blobs" / sha).write_bytes(text.encode())
    trees = [{"tree_id": "t:1", "build_spec": {"digests": {"adapter": "a"},
              "expression": "x:pl:corpus:abc#" + file}}]
    nodes = [{"node_key": "n:1", "tree_id": "t:1", "kind": "instrument"}]
    if other_file:  # a second file with identical bytes, listed first
        trees.insert(0, {"tree_id": "t:0", "build_spec": {"digests": {"adapter": "a"},
                         "expression": "x:pl:corpus:abc#" + other_file}})
        nodes.insert(0, {"node_key": "n:0", "tree_id": "t:0", "kind": "instrument"})
    (sh / "tables" / "tree.jsonl").write_text("".join(json.dumps(t) + "\n" for t in trees))
    (sh / "tables" / "node.jsonl").write_text("".join(json.dumps(n) + "\n" for n in nodes))
    e = {"effect_id": "e:" + sha[:8], "action": "substitute", "acting_node": "n:1",
         "action_span": [sha, *action_rng], "target_raw": [sha, *target_rng],
         "anchor_raw": None, "position": None, "within": None,
         "ext": {"act": {"date": "2013-03-08"}, "acting_span": [sha, 0, len(text.encode())]}}
    (sh / "tables" / "effect.jsonl").write_text(json.dumps(e) + "\n")


def test_draw_current_layout_joins_by_acting_node(tmp_path):
    """Trees without digests.file: the file comes from the acting node's tree, never from equal bytes."""
    gen = tmp_path / "gen1"
    t1 = "W ustawie § 28 otrzymuje brzmienie: x"
    _shard_v2(gen, "s00", "ustawa/2014/1/art-001.md", t1, (16, 35), (10, 15),
              other_file="ustawa/2014/9/art-001.md")
    proto = tmp_path / "p.json"
    proto.write_text(json.dumps([{"file": "ustawa/2012/1/art-001.md"}]))
    out = tmp_path / "o.json"
    se.main(["--gen", str(gen), "--exclude", str(proto), "--n", "1", "--out", str(out)])
    d = json.loads(out.read_text())
    assert d["meta"]["pool"] == 1 and d["meta"]["rows_total"] == 1
    it = d["items"][0]
    assert it["file"] == "ustawa/2014/1/art-001.md"
    assert it["target_words"] == "§ 28"
    assert it["text_sha_ok"] is True
