"""The bundle carries the list fields glcv.baseline reads: eligible and sample ids, store shard paths, source map file."""
import gzip, json, os, random

from compiler.frontends.courts import b1
from glcv import baseline


def _dir(tmp_path, n_elig, n):
    rows = [("ch-bger", "d%03d" % i) for i in range(n_elig)]
    with gzip.GzipFile(tmp_path / "eligible.txt.gz", "wb", mtime=0) as g:
        g.write("".join("%s\t%s\n" % r for r in rows).encode())
    draw = sorted(rows[j] for j in random.Random(b1.SEED).sample(range(len(rows)), n))
    (tmp_path / "sample.txt").write_text("".join("%s\t%s\n" % r for r in draw))
    return ["%s/%s" % r for r in draw]


def test_shape_redraws_and_lists_shards(tmp_path, monkeypatch):
    monkeypatch.setattr(b1, "N", 5)
    monkeypatch.setattr(baseline, "SAMPLE", 5)
    ids = _dir(tmp_path, 40, 5)
    out = [dict(id=i, tree_id="t:%d" % k, shard="trees/ch-bger/s00") for k, i in enumerate(ids)]
    el, sa, store = b1.harness_shape(str(tmp_path), out)
    assert sa == ids and len(el) == 40 and store == ["trees/ch-bger/s00"]
    assert os.readlink(tmp_path / "rerun_view" / "trees") == os.path.join("..", "rerun")
    man = dict(branch="glc-f-courts", commit="a" * 40, harness="b" * 40, identity="c" * 40,
               eligible=el, sample=sa, seed=b1.SEED, store=store, source_map="sources.jsonl")
    r = baseline.bundle_row(json.loads(json.dumps(man)), out, {}, None)
    assert r["exceptions"] == ["at least one store path"], r["exceptions"]


def test_shape_rejects_a_sample_that_is_not_the_draw(tmp_path, monkeypatch):
    monkeypatch.setattr(b1, "N", 5)
    ids = _dir(tmp_path, 40, 5)
    (tmp_path / "sample.txt").write_text("ch-bger\td039\n" + "".join(i.replace("/", "\t") + "\n" for i in ids[1:]))
    try:
        b1.harness_shape(str(tmp_path), [])
    except AssertionError as e:
        assert "seeded draw" in str(e)
    else:
        raise AssertionError("accepted a sample that is not the draw")
