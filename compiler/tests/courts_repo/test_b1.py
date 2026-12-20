"""Tests for courts_repo/b1.py: eligible ids, front matter, the seeded draw (pytest or script)."""
import os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import b1 as B  # noqa: E402


def test_decision_id():
    assert B.decision_id("courts/high-courts/delhi/2024/a/b.md") == ("in-hc-delhi", "2024/a/b")
    assert B.decision_id("courts/supreme-court/2024/x.md") is None
    assert B.decision_id("courts/high-courts/delhi/2024/x.pdf") is None
    assert B.decision_id("courts/high-courts/nowhere/x.md") is None
    assert B.decision_id("courts/high-courts/delhi.md") is None


def test_front_matter():
    src = b"---\ncourt: \"Delhi High Court\"\npages: 3\nbench: \"a \\\"b\\\"\"\n---\n\nbody: x\n"
    fm = B.front_matter(src)
    assert fm == {"court": "Delhi High Court", "pages": "3", "bench": "a \"b\""}, fm
    assert B.front_matter(b"no block\n") == {}


def test_draw_is_harness_draw():
    el = sorted("in-hc-c/%05d" % i for i in range(5000))
    a = sorted(random.Random(B.CB.SEED).sample(el, 2000))
    b = sorted(random.Random(20261215).sample(list(el), 2000))
    assert a == b and len(set(a)) == 2000


def test_twin_sample_coverage():
    import tempfile
    from pathlib import Path
    from unittest.mock import patch
    with tempfile.TemporaryDirectory() as tmp, patch.object(B.CB, 'COURTS3', ('a', 'b')):
        o = Path(tmp)
        (o/'sample.txt').write_text('a/1/x\nb/1/x\nb/2\n')
        data = {}
        for d in ('trees', B.RERUN):
            for c, s, k in [('a','s00','a/1/x'), ('b','s00','b/2'), ('b','s01','b/1/x')]:
                p = o/d/c/s
                p.mkdir(parents=True)
                data[str(p)] = [k]
        B.sample_coverage(tmp, data.__getitem__)
        def reject():
            try:
                B.sample_coverage(tmp, data.__getitem__)
            except SystemExit:
                return
            raise AssertionError('bad draw or twin accepted')
        p = str(o/B.RERUN/'a/s00')
        for bad in ([], ['a/1/x','a/1/x'], ['b/1/x'], ['a/x']):
            data[p] = bad
            reject()
        data[p] = ['a/1/x']
        (o/'trees/c/s00').mkdir(parents=True)
        reject()
        (o/'trees/c/s00').rmdir()
        (o/'trees/c').rmdir()
        (o/'sample.txt').write_text('a/1/x\nb/1/x\nb/2\na/1/x\n')
        reject()


if __name__ == "__main__":
    bad = 0
    for n, f in sorted(globals().items()):
        if n.startswith("test_"):
            try:
                f(); print("ok", n)
            except Exception as e:  # noqa: BLE001
                bad += 1; print("FAIL", n, repr(e))
    sys.exit(1 if bad else 0)
