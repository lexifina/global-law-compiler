"""gen1 shard on disk: files left in sNN.tmp by a stopped run do not enter the finished shard."""
from compiler.frontends.multilang import adapter, gen1, run_bundle as RB


def test_leftover_of_a_stopped_run_is_dropped(tmp_path, monkeypatch):
    act = "arrete/2001/2001000001"
    path = act + "/text.md"
    out = {}
    tid, st = adapter.emit(out, "BE", path, b"Art. 1. Exemple.", RB.keys, "test", act)
    blobs = out.pop("_blobs")
    out.pop("_seen", None)
    b = RB.finish(RB.Bundle(tables=out, blobs=blobs))
    monkeypatch.setattr(RB, "build", lambda *a, **k: (b, [dict(st, tree_id=tid)]))
    monkeypatch.setitem(gen1._G, "BE", {"hist": None, "pin": None, "listing": ([], {}), "ids": None,
                                        "act_of": {path: act}, "pin_paths": [path], "elig_hash": "h", "elig_n": 1})
    old = tmp_path / "be" / "s00.tmp" / "blobs"
    old.mkdir(parents=True)
    (old / ("0" * 64)).write_bytes(b"left by a stopped run")
    got = gen1.one_shard(("BE", 0, [path], str(tmp_path)))
    assert RB.Bundle.load(str(tmp_path / "be" / "s00")).digest() == got["digest"]
