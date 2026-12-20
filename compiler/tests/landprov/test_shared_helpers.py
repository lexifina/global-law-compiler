"""The shared helpers wired into landprov give the same results as the local copies they replaced."""
import random

from compiler.frontends.landprov import adapter, labels, mint


def _old_line_offsets(lines):
    off, p = [], 0
    for ln in lines:
        off.append(p)
        p += len(ln.encode("utf-8")) + 1
    return off


def _old_roman(s):
    v = [{"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}[c] for c in s.lower()]
    return sum(-a if i + 1 < len(v) and a < v[i + 1] else a for i, a in enumerate(v))


def test_line_offsets_equal_local_copy():
    rnd = random.Random(7)
    alphabet = "ab é\u4e00\u3000§\n\n"
    for _ in range(500):
        s = "".join(rnd.choice(alphabet) for _ in range(rnd.randrange(0, 40)))
        lines = s.split("\n")
        assert adapter.line_offsets(lines) == _old_line_offsets(lines)


def test_roman_equals_local_copy():
    rnd = random.Random(11)
    for _ in range(2000):
        s = "".join(rnd.choice("ivxlcIVXLC") for _ in range(rnd.randrange(1, 7)))
        assert labels.roman(s) == _old_roman(s)


class _T:
    def __init__(self):
        self.c = {}

    def inc(self, k, n=1):
        self.c[k] = self.c.get(k, 0) + n


def test_cjk_label_without_space_is_located():
    for line, lab in (("一、本法所称", "一、"), ("第三条本法", "第三条")):
        d = (line + "\nbody").encode()
        t = _T()
        sp = mint._enacted_spans(d, "h", ("h", 0, len(d)), lab, t)
        assert sp[0][1] == len(lab.encode()) and "label_not_located" not in t.c


def test_lead_is_shared_lead_end():
    d = "# H\n（見出し）\n\n本文\n".encode()
    assert mint._lead(d, 0, len(d)) == d.index("本文".encode())
