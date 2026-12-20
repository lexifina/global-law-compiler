import unittest

if __package__:
    from .citation_history import replay
    from .whole import expression
else:
    from citation_history import replay
    from whole import expression


class CitationHistory(unittest.TestCase):
    def test_normal_equivalence_is_not_address_continuity(self):
        old = ('p:1', expression('é 2'), 'é 2', 'us')
        new = ('p:1', old[1], 'e\u0301\n2', 'us')
        rival = (*new[:3], 'be')
        self.assertEqual(replay(old, [new]), 'exact')
        self.assertEqual(replay(old, [rival]), 'moved')
        self.assertEqual(replay(old, [new, rival]), 'multiple')

    def test_cannot_pick_first_p_or_first_hit(self):
        old = ('p:2', expression('9'), '9', 'eu')
        repair = ('p:2', expression('8'), '8', 'eu')
        self.assertEqual(replay(old, [repair]), 'missing')
        self.assertEqual(replay(old, [repair, old]), 'exact')
        self.assertEqual(replay(old, [old, (*old[:2], '8', 'eu')]), 'wrong text')

    def test_reject_wrong_old_hash_and_occurrence(self):
        for p, e in [('p:3', expression('7')), ('n:1', expression('8'))]:
            with self.assertRaises(ValueError):
                replay((p, e, '8', 'us'), [])
