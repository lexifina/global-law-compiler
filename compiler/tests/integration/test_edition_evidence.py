"""Stable first witnesses and difference counts can mask replacement."""
import unittest

if __package__:
    from .edition_evidence import coverage, fingerprint
else:
    from edition_evidence import coverage, fingerprint


class TestCoverage(unittest.TestCase):
    def test_family_prefix(self):
        sig = {'text': b'1'}
        findings = [('a', 'a+b-2', sig), ('b', 'a+b', sig)]
        self.assertEqual(coverage('a+b', sig, findings), {'a'})

    def test_stale_second_owner(self):
        old, new = {'text': b'1'}, {'text': b'2'}
        findings = [('a', 'a+b', new), ('b', 'a+b', old)]
        self.assertEqual(coverage('a+b', new, findings), {'b'})

    def test_bilateral(self):
        sig = {'src': b'1', 'text': b'2'}
        self.assertEqual(coverage('a+b', sig, [(j, 'a+b', sig) for j in 'ba']), set())

    def test_no_binding_with_self(self):
        with self.assertRaises(ValueError):
            coverage('a+a', {'text': b'1'}, [])

    def test_aggregate_preserving_substitution(self):
        first = ('i', b'a vs b')
        self.assertNotEqual(fingerprint([first, ('j', b'c vs d')]),
                            fingerprint([first, ('j', b'c vs e')]))

    def test_order_and_framing(self):
        rows = [('b', b'c'), ('a', b'abc')]
        self.assertEqual(fingerprint(rows), fingerprint(rows[::-1]))
        self.assertNotEqual(fingerprint([('ab', b'c')]), fingerprint([('a', b'bc')]))

    def test_repeated_key(self):
        with self.assertRaises(ValueError):
            fingerprint([('a', b'abc'), ('a', b'xyz')])
