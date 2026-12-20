"""The held side bundle (held/ beside a shard) carries the shard pins: commit, branch, run, parser and
implementation, so a store list that names it is checked against the bundle commit like any shard."""
import json
import os

from compiler.frontends.landprov import run


def test_held_manifest_carries_shard_pins(tmp_path):
    held = {"tree": [{"tree_id": "t:1"}], "source": [{"source_sha256": "ab" * 32}], "_blobs": {}}
    sm = {"commit": "c" * 40, "branch": "b", "run": "r", "parser": "landprov/0", "implementation": "i",
          "shard": 0, "pins": {"commit": "c" * 40}, "host": "h", "verdicts": {}}
    run.write_members(str(tmp_path), [{"id": "x"}], held, sm)
    m = json.load(open(os.path.join(tmp_path, "held", "manifest.json")))
    assert m["commit"] == "c" * 40 and m["held"] is True and m["shard"] == 0
    assert m["inventory"] == ["ab" * 32] and "verdicts" not in m
    assert open(os.path.join(tmp_path, "member_map.jsonl")).read() == "{\"id\": \"x\"}\n"


def test_no_held_no_side_bundle(tmp_path):
    run.write_members(str(tmp_path), [], {"tree": []}, {"commit": "c" * 40})
    assert not os.path.exists(os.path.join(tmp_path, "held"))
