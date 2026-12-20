"""measure.py on a synthetic shard: read rate and potential on a flat tree, unknown units skipped."""
import hashlib
import json
import os

from scripts import measure as M

TXT = "---\ntitle: x\n---\n第一条 この法律は目的とする。\n第二条 定義。\n第三条 施行。\n"


def _shard(tmp, unit="n:jp-x", label_source="counted"):
    sd = tmp / "gen" / "s00"
    (sd / "tables").mkdir(parents=True)
    (sd / "blobs").mkdir()
    raw = TXT.encode("utf-8")
    sha = hashlib.sha256(raw).hexdigest()
    (sd / "blobs" / sha).write_bytes(raw)
    a = raw.index("第一条".encode("utf-8"))
    rows = [
        {"kind": "instrument", "tree_id": "t1", "ext": {"unit": unit}, "segments": [[sha, 0, len(raw)]]},
        {"kind": "provision", "tree_id": "t1", "label_source": label_source, "segments": [[sha, a, len(raw)]]},
        {"kind": "instrument", "tree_id": "t2", "ext": {"unit": "n:other"}, "segments": [[sha, 0, len(raw)]]},
        {"kind": "provision", "tree_id": "t2", "label_source": "text", "segments": [[sha, a, len(raw)]]},
    ]
    (sd / "tables" / "node.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    (sd / "manifest.json").write_text("{}")
    cov = tmp / "cov.tsv"
    cov.write_text("unit\tlanguages\tscript\tgrammar\n%s\tja\tJpan\tja-Jpan/1\n" % unit, encoding="utf-8")
    return str(tmp / "gen"), str(cov)


def test_read_rate_flat_tree(tmp_path):
    gen, cov = _shard(tmp_path)
    out = tmp_path / "o.json"
    M.main(gen, cov, str(out))
    r = json.loads(out.read_text())["rows"]
    assert list(r) == ["Jpan/provision"]
    assert r["Jpan/provision"]["nodes"] == 1
    assert r["Jpan/provision"]["lane_text"] == 0
    assert r["Jpan/provision"]["hook_read"] == 1
    assert r["Jpan/provision"]["units"] == 1


def test_potential_counts_hook_provisions(tmp_path):
    gen, cov = _shard(tmp_path)
    out = tmp_path / "p.json"
    M.potential(gen, cov, str(out))
    p = json.loads(out.read_text())["potential"]["Jpan"]
    assert p["trees"] == 1 and p["lane_prov"] == 1 and p["lane_text"] == 0
    assert p["hook_prov"] == 3 and p["trees_hook_gt1"] == 1


def test_cap_and_incomplete_shard(tmp_path):
    gen, cov = _shard(tmp_path)
    os.mkdir(os.path.join(gen, "s01"))          # no tables: skipped
    out = tmp_path / "o.json"
    M.main(gen, cov, str(out), cap=0)
    assert json.loads(out.read_text())["rows"] == {}
