import unittest

from .captions import french_captions, missing_captions


class Captions(unittest.TestCase):
    def test_before_numbered(self):
        for caption in ['Réponse de la Cour', 'Portée et conséquences de la cassation',
                        'Examen du grief', 'Examen des moyens', 'Sur le moyen unique',
                        'Énoncé des moyens', 'Enoncé du moyen', 'Énoncé du grief']:
            b = caption.encode()
            data = 'Résumé\n\n'.encode() + b + b'\n\n12. Texte'
            self.assertEqual(list(french_captions(data)), [(10, 10+len(b), True)])

    def test_stack(self):
        data = 'Sur le deuxième moyen\n\nEnoncé du moyen\n\n11. Texte'.encode()
        self.assertEqual(list(french_captions(data)), [(0, 22, False), (24, 40, True)])
        self.assertEqual(list(missing_captions(data, [(0, 22), (24, 40)])), [])
        self.assertEqual(list(missing_captions(data, [(0, 40), (24, 40)])), [(0, 22, False)])
        self.assertEqual(list(missing_captions(data, [(0, 22), (22, 40)])), [(24, 40, True)])

    def test_boundaries(self):
        self.assertEqual(list(french_captions(b'Examen du grief\r\n\r\n2. Texte')), [(0, 15, True)])
        self.assertEqual(list(french_captions(b'Examen du grief\n\nVu le Code')), [(0, 15, False)])
        for x in ['1. Sur le premier moyen', 'Sur le premier moyen :',
                  'Réponse de la Cour selon le texte', 'Sur le second moyen\n1. Texte',
                  'Ceci concerne\nExamen des moyens', 'Examen du grief']:
            data = x.encode() if x == 'Examen du grief' else x.encode()+b'\n\n1. Texte'
            self.assertEqual(list(french_captions(data)), [])
