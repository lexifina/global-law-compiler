"""Controls from a second, disjoint review and the BE adjudication."""
import unittest

from compiler.frontends.common.boundaries import split_points


class Subscriptions(unittest.TestCase):
    def test_council(self):
        names = 'Ab Cd - Ef da Gh.'
        council = 'Visto e aprovado em Conselho de Ministros'
        promulgated = 'Promulgado em 1 de Abril de 1976.'
        pre = 'Art. 3.º Em vigor.\n'
        for entry in (names, council+'. - '+names, council+' de 10 de Março de 1976. - '+names):
            tail = entry+'\n'+promulgated
            with self.subTest(entry=entry):
                self.assertEqual(split_points(pre+tail, 'pt', 'PT', True),
                                 ((len(pre.encode()), 'signature'),))
                self.assertFalse(split_points(pre+tail, 'pt', 'PT'))
                self.assertFalse(split_points('«'+pre+tail+'»', 'pt', 'PT', True))
        for prev in ('Taxa de Juro.', 'X - Y.', 'Plano - Art. 3.', 'Ab Cd - ef da gh.',
                     council+' de dia útil. - '+names):
            body = pre+prev+'\n'
            self.assertEqual(split_points(body+promulgated, 'pt', 'PT', True),
                             ((len(body.encode()), 'signature'),))

    def test_ministry(self):
        pre = 'Artigo 7.º A taxa de referência.\n'
        org = 'Ministério das Finanças.\n'
        tail = 'Assinada em 13 de Janeiro de 1994.\nO Ministro das Finanças, A. B.'
        self.assertEqual(split_points(pre+org+tail, 'pt', 'PT', True),
                         ((len(pre.encode()), 'signature'),))
        for text in (pre+org, pre+org+'Assinada em conformidade.', pre+org+tail.splitlines()[0]):
            self.assertNotIn((len(pre.encode()), 'signature'), split_points(text, 'pt', 'PT', True))

    def test_promulgation_scan(self):
        pre = 'Die Regelung tritt in Kraft,\n\n'
        formula = ('Die verfassungsmäßigen Rechte des Bundesrates\nsind gewahrt.\n\n'
                   'Das vorstehende Gesetz wird hiermit verkündet.\n')
        place = 'Bonn, den 3. Juni 1961'
        self.assertEqual(split_points(pre+formula+place, 'de', 'DE', True),
                         ((len(pre.encode()), 'signature'),))
        for t in (formula, formula.replace('sind gewahrt.', 'werden hier genannt.')+place,
                  formula.replace('Rechte', 'Rechte und Pflichten')+place):
            self.assertNotIn((len(pre.encode()), 'signature'), split_points(pre+t, 'de', 'DE', True))

    def test_belgium(self):
        pre = "Les membres sont impliqués dans la mise en oeuvre de la circulaire. "
        annex = 'Annexe 1re : Liste de contrôle dans le cadre de la prospection du marché'
        def check(text):
            return split_points(text, 'fr', 'BE', True, host='signature')
        self.assertEqual(check(pre+annex), ((len(pre.encode()), 'annex'),))
        for t in ('Voir cf. '+annex, '«'+pre+annex+'»', pre+'Annexe 1re : la liste des droits.',
                  '«Acte\n'+pre+annex, 'Cf. Annexe I - Liste de contrôle',
                  'Les rubriques sont remplacées comme suit :\nAnnexe 1 - Tarif spécial',
                  pre+'Annexe 1re : Formulaire 20', 'Sont remplacées comme suit :\n'+annex,
                  'Donné à . . . . . 10 le . . . . . 11 Le (La) Titulaire.',
                  'Fin.\nMärz 1996, 16. Oktober 1998, 27. November 1998 und 5. Mai 1999,',
                  pre+'Pour la consultation du tableau, voir image'):
            with self.subTest(t=t):
                self.assertEqual(check(t), ())
        self.assertEqual(split_points(pre+annex, 'fr', 'BE', True), ())
