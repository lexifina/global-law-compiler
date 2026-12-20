import datetime
import random
import re
import unittest

from frontends.common.label_numbers import (ROMAN_FULL, ROMAN_SMALL, calendar_day, roman_canonical,
                                            roman_value, to_roman, utc_instant)

# Reference copies, verbatim from the frontends (see the module docstring for branch and commit).
ROMAN_LP = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}


def ref_roman_landprov(s):
    v = [ROMAN_LP[c] for c in s.lower()]
    return sum(-a if i + 1 < len(v) and a < v[i + 1] else a for i, a in enumerate(v))


def ref_roman_unpdf(s):
    v = dict(I=1, V=5, X=10, L=50, C=100)
    t = 0
    for a, b in zip(s, s[1:] + " "):
        t += -v[a] if b in v and v[b] > v[a] else v[a]
    return t


ROMAN_PF = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def ref_label_number_pdffam(num):
    m = re.match(r"\d+", num)
    if m:
        return int(m.group(0))
    if num and all(ch in ROMAN_PF for ch in num):
        t = 0
        for a, b in zip(num, num[1:] + " "):
            v = ROMAN_PF[a]
            t += -v if ROMAN_PF.get(b, 0) > v else v
        return t
    return None


_DATE_EE = re.compile(r"^\d{4}-\d\d-\d\d$")


def ref_calendar_ee(value):
    if not isinstance(value, str) or not _DATE_EE.fullmatch(value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _utc_ref(rx):
    def f(v):
        if not isinstance(v, str) or not v.isascii() or not rx.fullmatch(v):
            return None
        try:
            datetime.datetime.strptime(v[:19], "%Y-%m-%dT%H:%M:%S")
        except ValueError:
            return None
        return v
    return f


ref_utc_landact = _utc_ref(re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,9})?Z"))
ref_utc_landprov = _utc_ref(re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z"))


def rnd_roman(rng, letters):
    return "".join(rng.choice(letters) for _ in range(rng.randint(1, 8)))


class TestRoman(unittest.TestCase):
    def test_equals_copies(self):
        rng = random.Random(50186)
        for _ in range(20000):
            s = rnd_roman(rng, "ivxlc")
            self.assertEqual(roman_value(s), ref_roman_landprov(s), s)
            u = rnd_roman(rng, ROMAN_SMALL)
            self.assertEqual(roman_value(u, fold_case=False), ref_roman_unpdf(u), u)
            f = rnd_roman(rng, ROMAN_FULL)
            self.assertEqual(roman_value(f, ROMAN_FULL, fold_case=False), ref_label_number_pdffam(f), f)

    def test_outside_alphabet(self):
        self.assertIsNone(roman_value("IVD"))
        self.assertIsNone(roman_value("iv", fold_case=False))
        self.assertIsNone(roman_value(""))
        self.assertIsNone(roman_value(None))

    def test_canonical(self):
        for n in range(1, 4000):
            r = to_roman(n)
            self.assertEqual(roman_value(r, ROMAN_FULL), n)
            self.assertTrue(roman_canonical(r))
        for s in ("IIII", "IC", "VX", "XXXXX"):
            self.assertFalse(roman_canonical(s), s)


class TestDates(unittest.TestCase):
    CASES = ["2026-02-28", "2026-02-29", "2024-02-29", "2026-04-31", "2026-13-01", "0000-01-01",
             "2026-1-01", "2026-01-01\n", "２０２６-01-01", "٢٠٢٦-٠١-٠١", "", None, 20260101, b"2026-01-01",
             "2026-01-01T00:00:00Z", "2026-12-31T23:59:59Z", "2026-12-31T24:00:00Z", "2026-02-29T00:00:00Z",
             "2026-01-01T00:00:00.123456789Z", "2026-01-01T00:00:00.1234567890Z", "2026-01-01T00:00:00",
             "2026-01-01T00:00:60Z", "2026-01-01T00:00:00.Z", "2026-01-01t00:00:00z"]

    def test_calendar_equals_copies(self):
        rng = random.Random(7)
        cases = list(self.CASES)
        for _ in range(5000):
            cases.append("%04d-%02d-%02d" % (rng.randint(0, 9999), rng.randint(0, 14), rng.randint(0, 33)))
        for v in cases:
            self.assertEqual(calendar_day(v), ref_calendar_ee(v), repr(v))

    def test_utc_equals_copies(self):
        rng = random.Random(8)
        cases = list(self.CASES)
        for _ in range(5000):
            cases.append("%04d-%02d-%02dT%02d:%02d:%02d%sZ" % (
                rng.randint(1, 9999), rng.randint(0, 13), rng.randint(0, 32), rng.randint(0, 25),
                rng.randint(0, 61), rng.randint(0, 61), rng.choice(["", ".5", "." + "1" * rng.randint(1, 12)])))
        for v in cases:
            self.assertEqual(utc_instant(v), ref_utc_landact(v), repr(v))
            self.assertEqual(utc_instant(v, None), ref_utc_landprov(v), repr(v))

    def test_day_not_widened(self):
        self.assertIsNone(utc_instant("2026-01-01"))


if __name__ == "__main__":
    unittest.main()
