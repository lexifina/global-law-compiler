import gzip
import json
import os
import sys

import pyarrow as pa
import pyarrow.parquet as pq

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, ".."))
sys.path.insert(0, os.path.join(ROOT, "tests"))

from compiler.frontends.scripts import b1, gen1  # noqa: E402

KO = ("## 제1조(목적)\n\n제1조(목적) 이 조례는 정한다.\n\n## 제2조(정의)\n\n제2조(정의) 뜻은 다음과 같다.\n")
FIELDS = {"id", "nodes", "provisions", "stated", "sha_ok", "unparsed", "references", "tree_id"}


def _unit(tmp_path, n=3):
    root = tmp_path / "corpus"
    idx = tmp_path / "idx"
    (root / "k").mkdir(parents=True)
    idx.mkdir()
    (idx / "META.json").write_text(json.dumps({"corpus_commit": "c"}), encoding="utf-8")
    files, acts, paths, heads = [], [], [], []
    for i in range(n):
        f = "k/%02d.md" % i
        (root / f).write_bytes(KO.encode("utf-8") if i != 1 else b"\xff\xfe")
        for a in (1, 2):
            files.append(f); acts.append("act%d" % i); paths.append(["art:%d" % a]); heads.append("")
    pq.write_table(pa.table({"file": files, "act_id": acts, "path": paths, "heading": heads}),
                   str(idx / "provisions.parquet"))
    return [("l:kr-test", "ko-Kore/1", str(root), str(idx), {})]


def test_shards_and_procs():
    p = ["u\t%05d" % i for i in range(4001)]
    s = gen1.shards(reversed(p))
    assert [len(x) for x in s] == [2000, 2000, 1] and s[0][0] == p[0] and sum(s, []) == p
    assert gen1.max_procs(5) == 16 and gen1.max_procs(6) == 8 and gen1.max_procs(21) == 8
    assert gen1.max_procs(22) == 16


def test_one_shard_writes_and_resumes(tmp_path, monkeypatch):
    monkeypatch.setattr(b1, "claimed", lambda *a, **k: ({}, {}))
    monkeypatch.setattr(b1, "tax_shas", lambda *a, **k: set())
    monkeypatch.setattr(b1, "unit_meta", lambda idx, rec: dict(commit="c", licence="l", print_derived=False))
    paths, gaps, _ = gen1.prepare(None, "deadbeef", units=_unit(tmp_path))
    assert paths == ["l:kr-test\tk/%02d.md" % i for i in range(3)] and gaps == []
    out = str(tmp_path / "out")
    r = gen1.one_shard((0, paths, out))
    assert (r["files"], r["trees"], r["held"]) == (3, 2, 1)
    assert r["stated_trees"] == 2 and r["stated_equal"] == 2 and r["sha_ok"] == 2
    d = os.path.join(out, "s00")
    assert not os.path.exists(d + ".tmp")
    for f in ("manifest.json", "stats.jsonl", "held.jsonl", "shard.json"):
        assert os.path.exists(os.path.join(d, f)), f
    assert os.path.isdir(os.path.join(d, "tables")) and os.path.isdir(os.path.join(d, "blobs"))
    st = [json.loads(l) for l in open(os.path.join(d, "stats.jsonl"), encoding="utf-8")]
    assert len(st) == 2 and all(FIELDS <= set(s) for s in st)
    assert all(s["provisions"] == 2 and s["stated"] == 2 and s["sha_ok"] and s["nodes"] > 0 for s in st)
    held = [json.loads(l) for l in open(os.path.join(d, "held.jsonl"), encoding="utf-8")]
    assert [h["reason"] for h in held] == ["not utf-8"]
    man = json.load(open(os.path.join(d, "manifest.json"), encoding="utf-8"))
    assert man["run"] == "gen1-scripts" and man["shard"]["files"] == 3
    # resumable: an existing shard is skipped
    assert gen1.one_shard((0, paths, out)) == {"shard": 0, "skipped": True}
    # deterministic: a second build of the same list gives the same digest
    r2 = gen1.one_shard((0, paths, str(tmp_path / "out2")))
    assert r2["digest"] == r["digest"]


def test_files_of_an_interrupted_run_do_not_enter_the_shard(tmp_path, monkeypatch):
    monkeypatch.setattr(b1, "claimed", lambda *a, **k: ({}, {}))
    monkeypatch.setattr(b1, "tax_shas", lambda *a, **k: set())
    monkeypatch.setattr(b1, "unit_meta", lambda idx, rec: dict(commit="c", licence="l", print_derived=False))
    paths, _, _ = gen1.prepare(None, "deadbeef", units=_unit(tmp_path))
    out = str(tmp_path / "out")
    for rel in ("tables/stale.jsonl", "blobs/" + "0" * 64):
        p = os.path.join(out, "s00.tmp", rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write("left over")
    gen1.one_shard((0, paths, out))
    assert not os.path.exists(os.path.join(out, "s00", "tables", "stale.jsonl"))
    assert "0" * 64 not in os.listdir(os.path.join(out, "s00", "blobs"))


def test_main_limit(tmp_path, monkeypatch):
    us = _unit(tmp_path)
    monkeypatch.setattr(b1, "claimed", lambda *a, **k: ({}, {}))
    monkeypatch.setattr(b1, "tax_shas", lambda *a, **k: set())
    monkeypatch.setattr(b1, "units", lambda *a, **k: us)
    monkeypatch.setattr(b1, "unit_meta", lambda idx, rec: dict(commit="c", licence="l", print_derived=False))
    out = str(tmp_path / "o")
    run = gen1.main(["--out", out, "--procs", "1", "--no-keys", "--limit", "1"])
    assert run["eligible_n"] == 3 and run["shards_total"] == 1 and len(run["shards"]) == 1
    el = gzip.decompress(open(os.path.join(out, "eligible.txt.gz"), "rb").read()).decode().split("\n")
    assert el[:3] == ["l:kr-test\tk/%02d.md" % i for i in range(3)]


def test_main_pool_matches_inline(tmp_path, monkeypatch):
    us = _unit(tmp_path)
    for f, v in (("claimed", lambda *a, **k: ({}, {})), ("tax_shas", lambda *a, **k: set()),
                 ("units", lambda *a, **k: us)):
        monkeypatch.setattr(b1, f, v)
    monkeypatch.setattr(gen1, "max_procs", lambda hour=None: 2)
    monkeypatch.setattr(gen1, "shards", lambda p, size=2: [sorted(p)[i:i + 2] for i in range(0, len(p), 2)])
    a = gen1.main(["--out", str(tmp_path / "a"), "--procs", "1", "--no-keys"])
    b = gen1.main(["--out", str(tmp_path / "b"), "--procs", "2", "--no-keys"])
    # the workers see the same unit metadata (META.json), not a patched function
    assert [r["digest"] for r in a["shards"]] == [r["digest"] for r in b["shards"]] and len(a["shards"]) == 2


def test_owned_units_are_gaps(tmp_path, monkeypatch):
    monkeypatch.setattr(b1, "claimed", lambda *a, **k: ({}, {}))
    us = _unit(tmp_path)
    jp = [("n:jp",) + tuple(us[0][1:])]
    paths, gaps, _ = gen1.prepare(None, "deadbeef", units=us + jp)
    assert not any(p.startswith("n:jp\t") for p in paths)
    assert {"unit": "n:jp", "reason": "claimed by glc-p5-jp"} in gaps
    assert gen1.OWNED == {"n:jp": "glc-p5-jp"}
