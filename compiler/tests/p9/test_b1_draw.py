"""The B1 draw is the harness rule of glcv.baseline (Coach 0238b)."""
import random

from compiler.frontends.multilang import b1


def test_draw_is_harness_rule():
    el = ["a/%04d.md" % i for i in range(5000)]
    assert sorted(b1.draw(el, 2000, 7)) == sorted(random.Random(7).sample(el, 2000))


def test_draw_all_when_fewer():
    el = ["x", "y"]
    assert b1.draw(el, 2000, 7) == el


def test_seed_is_int():
    assert isinstance(b1.SEED, int)


def test_remote_build_reads_mirror_but_records_holding(tmp_path, monkeypatch):
    import hashlib
    monkeypatch.setenv("GLC_B1_CORPORA", str(tmp_path))
    for jur, name in [("CH", "switzerland-law"), ("BE", "belgium-law")]:
        f = tmp_path / name / "code" / "art-1.md"
        f.parent.mkdir(parents=True)
        f.write_bytes(b"sample")
        assert b1.source_hash(jur, "code/art-1.md") == (
            "/data/lint/corpora/" + name + "/code/art-1.md", hashlib.sha256(b"sample").hexdigest())
