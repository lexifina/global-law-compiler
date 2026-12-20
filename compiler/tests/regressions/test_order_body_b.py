"""FLAG-20199: distinguish short orders from recitals citing orders."""
import unittest


class OrderBody(unittest.TestCase):
    def operative(self, court, text):
        from compiler.frontends.p6courts.adapter import layout
        data, _, _, units, groups, _ = layout(court, text.encode(), 'text/plain')
        return ' '.join(data[units[i][0]:units[i][1]].decode()
                        for kind, leaves in groups if kind == 'operative_part'
                        for i, _ in leaves)

    def test_referral(self):
        order = 'Ordonne le renvoi devant une autre chambre ;'
        text = 'AU NOM DU PEUPLE FRANCAIS\n\nStatuant sur le pourvoi formé ;\n\n'
        self.assertIn(order, self.operative('fr-cass', text + order + '\n\nAinsi jugé par la Cour.'))

    def test_joinder(self):
        text = 'SENTENCJA\n\nSąd postanowił: na podstawie ustawy połączyć sprawy.'
        self.assertIn('połączyć sprawy', self.operative('pl-nsa', text))

    def test_standard(self):
        self.assertTrue(self.operative('fr-cass', 'Arrêt\n\nPAR CES MOTIFS :\n\nREJETTE le pourvoi.'))
        self.assertTrue(self.operative('pl-nsa', 'SENTENCJA\n\nSąd postanawia: połączyć sprawy.'))

    def test_citations(self):
        self.assertFalse(self.operative('fr-cass', 'Examen du moyen\n\nIl cite « Ordonne le renvoi ».'))
        self.assertFalse(self.operative('pl-nsa', 'UZASADNIENIE\n\nCytat: „Sąd postanowił: połączyć sprawy”.'))
