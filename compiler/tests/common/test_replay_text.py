import os
import random
import tempfile
import unicodedata
import unittest

from frontends.common.line_coordinates import line_coordinates
from frontends.common.replay_text import (INDEX_BLANK, LF_BLANK, as_text,
                                          atomic_write_text, trim_span)


# Reference copies, verbatim from the frontends (glc-f-gazette fdcb4dd
# gazette/adapter.py:65,71,79; glc-f-repo-act 011455a repoact/adapter.py:96,109;
# glc-p5-jp c995b72 jp_git/adapter.py:59).
def ref_as_text_gazette(data):
    s = data.decode("utf-8")
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")


def ref_as_text_jp(data):
    s = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return unicodedata.normalize("NFC", s).encode("utf-8")


def ref_trim_lf(A, s, e):
    while s < e and A[s:s + 1] in (b" ", b"\n", b"\t"):
        s += 1
    while e > s and A[e - 1:e] in (b" ", b"\n", b"\t"):
        e -= 1
    return (s, e) if s < e else None


BLANK = (b" ", b"\n", b"\t", b"\v", b"\f", b"\x1c", b"\x1d", b"\x1e")


def ref_trim_index(A, s, e):
    while s < e and A[s:s + 1] in BLANK:
        s += 1
    while e > s and A[e - 1:e] in BLANK:
        e -= 1
    return (s, e) if s < e else None


def ref_line_offsets(lines, seps=None):
    off, p = [], 0
    for i, ln in enumerate(lines):
        off.append(p)
        p += len(ln.encode("utf-8")) + (len(seps[i].encode("utf-8")) if seps is not None and i < len(seps) else 1)
    return off


ALPHABET = ["a", " ", "\n", "\r", "\r\n", "\t", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85",
            "\u2028", "e\u0301", "\u00e9", "\u6c34", "\U0001f6a2", "\u00a0", "\ufeff", "\u212b"]


def rand_text(rng):
    return "".join(rng.choice(ALPHABET) for _ in range(rng.randrange(0, 40)))


class ReplayText(unittest.TestCase):
    def test_as_text_matches_both_copies(self):
        rng = random.Random(50185)
        for _ in range(3000):
            b = rand_text(rng).encode("utf-8")
            self.assertEqual(as_text(b), ref_as_text_gazette(b))
            self.assertEqual(as_text(b), ref_as_text_jp(b))

    def test_as_text_known(self):
        self.assertEqual(as_text("e\u0301\r\nx\ry".encode()), "\u00e9\nx\ny".encode())
        self.assertEqual(as_text(b""), b"")

    def test_as_text_strict(self):
        with self.assertRaises(UnicodeDecodeError):
            as_text(b"\xff")

    def test_trim_matches_copies(self):
        rng = random.Random(7)
        for _ in range(3000):
            A = rand_text(rng).encode("utf-8")
            s = rng.randrange(0, len(A) + 1)
            e = rng.randrange(s, len(A) + 1)
            self.assertEqual(trim_span(A, s, e), ref_trim_lf(A, s, e))
            self.assertEqual(trim_span(A, s, e, INDEX_BLANK), ref_trim_index(A, s, e))

    def test_trim_blank_sets(self):
        self.assertEqual(LF_BLANK, frozenset(b" \n\t"))
        self.assertIsNone(trim_span(b" \n\t", 0, 3))
        self.assertEqual(trim_span(b"\f a\f", 0, 4), (0, 4))
        self.assertEqual(trim_span(b"\f a\f", 0, 4, INDEX_BLANK), (2, 3))

    def test_line_offsets_via_line_coordinates(self):
        rng = random.Random(11)
        for _ in range(2000):
            t = rand_text(rng)
            lf = as_text(t.encode()).decode()
            lines, _, starts = line_coordinates(lf, mode="lf")
            self.assertEqual(starts[:-1] if len(starts) > len(lines) else starts[:len(lines)],
                             ref_line_offsets(lines))
            lines, seps, starts = line_coordinates(t, mode="index")
            self.assertEqual(starts[:len(lines)], ref_line_offsets(lines, seps))

    def test_atomic_write(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.json")
            atomic_write_text(p, "\u6c34\n")
            atomic_write_text(p, "b")
            with open(p, encoding="utf-8") as f:
                self.assertEqual(f.read(), "b")
            self.assertEqual(os.listdir(d), ["x.json"])


if __name__ == "__main__":
    unittest.main()
