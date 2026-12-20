import unittest

from .release import rates, spot


class Release(unittest.TestCase):
    def test_rates(self):
        d = list(range(2000))
        s = range(10)
        c = range(50)
        self.assertEqual(rates(d, [], s, c), dict(docs=2000, lost=0, serious=10,
                                                  closing=40, pooled=True, country=False))
        self.assertFalse(rates(d, [4], s, c, exhaustive=True)['pooled'])
        self.assertTrue(rates(d, [], s, c, exhaustive=True)['country'])
        self.assertFalse(rates(d, [], s, range(51))['country'])
        self.assertFalse(rates(d, [], range(11), c)['pooled'])
        self.assertFalse(rates(d[:599], [], [], [])['country'])
        self.assertTrue(rates(d[:600], [], [], [])['country'])
        self.assertTrue(rates(d, [], [1], [])['country'])
        for ids, hits in (([], []), ([1, 1], []), (d, [-1])):
            with self.assertRaises(ValueError):
                rates(ids, hits, [], [])

    def test_spot(self):
        for n in range(101):
            r = spot(n)
            self.assertEqual(r['extend'], 93 <= n <= 96)
            self.assertEqual(r['pass'], n >= 97)
            if r['extend']:
                self.assertFalse(spot(n, 284)['pass'])
                self.assertTrue(spot(n, 285)['pass'])
        self.assertAlmostEqual(spot(100)['wilson95'][0], .963, places=3)
        with self.assertRaises(ValueError):
            spot(92, 292)
        with self.assertRaises(ValueError):
            spot(95, 296)
