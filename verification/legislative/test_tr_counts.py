"""Direct reading aid: locate possible stated totals, not citations or bare ordinals."""
import unittest


class Counts(unittest.TestCase):
    def test_parenthesis_and_bytes(self):
        from tr_counts import candidates
        b='Örnek 10 (on) maddeden oluşur. 10 (on) madde üzerinden.'.encode()
        xs=list(candidates(b))
        self.assertEqual([x.number for x in xs],[10,10])
        self.assertEqual([(x.start,b[x.start:x.stop].decode()) for x in xs],
                         [(7,'10 (on) maddeden'),(33,'10 (on) madde üzerinden')])

    def test_reference_is_only_candidate(self):
        from tr_counts import candidates
        b='6 sayfa ve 13 Maddeden oluşan ek düzenleme'.encode()
        x,=candidates(b)
        self.assertEqual(x.number,13)
        self.assertEqual(b[x.start:x.stop],b'13 Maddeden')

    def test_word_or_unusual_form_not_silently_filtered(self):
        from tr_counts import candidates
        x,y,z=candidates('On maddeden oluşur. 14\nMADDEDEN\nİBARETTİR. (11) maddeden'.encode())
        self.assertEqual([x.number,y.number,z.number],[None,14,None])

    def test_no_general_ordinal_heuristic(self):
        from tr_counts import candidates
        b='Madde 1. 5. maddeden sonra; 8. madde, 8 maddesinde ve MADDE 9'.encode()
        self.assertEqual(list(candidates(b)),[])

    def test_malformed_input(self):
        from tr_counts import candidates
        with self.assertRaises(UnicodeDecodeError):list(candidates(b'10 maddeden\xff'))
