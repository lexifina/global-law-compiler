"""P8 shard runner: frozen plan, blobs streamed to disk, stats one line per tree, attempts per file,
per-tree replay denominators, only complete green shards published. No PDF tool: extraction is faked."""
import hashlib, json, os
import pytest
from glcv import checks
from glcv.bundle import Bundle
from compiler.frontends.un_pdf import adapter, shards
from compiler.frontends.un_pdf import extract as X
from compiler.frontends.un_pdf import run as R

BODY = "The Parties agree that the provisions of this instrument apply to all of their territories.\n"


def _raw(n):
    return ("ARTICLE 1\n" + BODY + "\fARTICLE 2\n" + BODY + "\f").replace("Parties", "Parties %d" % n).encode()


@pytest.fixture
def corpus(tmp_path, monkeypatch):
    root = tmp_path / "corp"
    root.mkdir()
    man, ids = {}, ["t-a", "t-b", "t-c"]
    for k, i in enumerate(ids):
        data = b"%PDF-fake " + i.encode()
        (root / (i + ".pdf")).write_bytes(data)
        man[i] = {"id": i, "path": i + ".pdf", "sha256": hashlib.sha256(data).hexdigest(),
                  "identifiers": {"registered_on": "1960-01-01"},
                  "document_source": {"url": "https://example.invalid/" + i, "retrieved_date_utc": "2026-12-01",
                                   "retrieved_at_utc": "2026-12-01T09:00:00Z"}}
    monkeypatch.setattr(adapter, "READ_ROOT", str(root))
    monkeypatch.setattr(R, "rows", lambda meta=None: (man, "m" * 64))

    def fake(args):
        i, _ = args
        if i == "t-c":
            return i, None, "no usable layout", 0.0
        return i, X.split(_raw(ids.index(i))), None, 0.0
    monkeypatch.setattr(R, "_extract", fake)
    fz = tmp_path / "frozen.json"
    fz.write_text(json.dumps({"metadata": "meta.jsonl", "metadata_sha256": "m" * 64, "rows": 3,
                              "ids": [[i, man[i]["path"], man[i]["sha256"]] for i in ids]}))
    gen = tmp_path / "gen1"
    return str(fz), str(gen)


def test_plan_and_green_shard(corpus):
    fz, gen = corpus
    doc = shards.plan(fz, gen, size=2)
    assert [(s["shard"], s["n"]) for s in doc["shards"]] == [("s00", 2), ("s01", 1)]
    for s in doc["shards"]:
        raw = open(os.path.join(gen, "shards", s["shard"] + ".txt"), "rb").read()
        assert hashlib.sha256(raw).hexdigest() == s["sha256"]
    assert shards.run_shard(gen, "s00", "run-test") == 0
    d = os.path.join(gen, "s00")
    assert not os.path.exists(os.path.join(gen, "_work", "s00"))
    st = [json.loads(l) for l in open(os.path.join(d, "stats.jsonl"))]
    assert [s["id"] for s in st] == ["t-a", "t-b"] and all(s["tree_id"] for s in st)
    assert all(s["replay_den"] == 1 and s["replay_num"] == 1 and s["replay_ok"] for s in st)
    for f in ("id", "nodes", "provisions", "stated", "sha_ok", "unparsed", "references", "tree_id"):
        assert all(f in s for s in st)
    b = Bundle.load(d)
    assert len(b.blobs) == 4                      # two sources, two texts, all on disk
    res, _ = checks.run_all(b)
    assert all(r["ok"] for r in res), [r["check"] for r in res if not r["ok"]]
    assert "2 files 0 errors" in open(os.path.join(gen, "log", "s00.log")).read()


def test_notread_in_attempts_not_stats(corpus):
    fz, gen = corpus
    shards.plan(fz, gen, size=2)
    assert shards.run_shard(gen, "s01", "run-test") == 0
    d = os.path.join(gen, "s01")
    assert open(os.path.join(d, "stats.jsonl")).read() == ""
    at = [json.loads(l) for l in open(os.path.join(d, "attempts.jsonl"))]
    assert [(a["id"], a["outcome"]) for a in at] == [("t-c", "notread")]
    assert json.load(open(os.path.join(d, "manifest.json")))["counts"]["notread"] == 1


def test_red_shard_held_in_work(corpus, monkeypatch):
    fz, gen = corpus
    shards.plan(fz, gen, size=2)
    monkeypatch.setattr(R, "verdicts", lambda b: ({"pass": 0, "fail": 1, "failed": ["X"]},
                                                  {"pass": 1, "fail": 0, "failed": []}))
    assert shards.run_shard(gen, "s00", "run-test") == 1
    assert not os.path.exists(os.path.join(gen, "s00"))
    assert os.path.exists(os.path.join(gen, "_work", "s00", "stats.jsonl"))


def test_shard_list_hash_checked(corpus):
    fz, gen = corpus
    shards.plan(fz, gen, size=2)
    with open(os.path.join(gen, "shards", "s00.txt"), "a") as f:
        f.write("t-c\n")
    with pytest.raises(SystemExit):
        shards.run_shard(gen, "s00", "run-test")


def test_disk_blobs_append_only(tmp_path):
    m = shards.DiskBlobs(str(tmp_path / "b"))
    m["h1"] = b"one"
    m["h1"] = b"other"                             # first write wins: names are content hashes
    assert m["h1"] == b"one" and "h1" in m and list(m) == ["h1"] and m.get("x") is None
    assert shards.DiskBlobs(str(tmp_path / "b"))["h1"] == b"one"
