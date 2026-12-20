"""A disposition is not a caption just because its final punctuation is absent."""
import unittest

from compiler.frontends.p6courts.adapter import layout


class OperativeText(unittest.TestCase):
    def first(self, court, text, kind):
        raw = ('Document\n\n' + text + '\n\n').encode()
        data, _, _, units, groups, _ = layout(court, raw, 'text/plain')
        idx, got = dict(groups)['operative_part'][0]
        self.assertEqual(data[slice(*units[idx][:2])].decode(), text)
        self.assertEqual(got, kind)

    def test_orders_without_terminal_punctuation(self):
        for court, line in (
            ('pl-nsa', 'oddala skargę kasacyjną'),
            ('pl-nsa', 'postanawia oddalić zażalenie'),
            ('pl-nsa', 'postanawia: odrzucić skargę'),
            ('pl-nsa', 'wyznaczyć Wojewódzki Sąd Administracyjny do rozpoznania sprawy'),
            ('fr-cass', 'REJETTE le pourvoi'),
            ('fr-cass', 'Dit que le présent avis sera publié au Journal officiel'),
            ('fr-cass', 'PAR CES MOTIFS : REJETTE le pourvoi'),
            ('de-bverwg', 'beschlossen: Die Beschwerde wird verworfen'),
            ('nl-hr', 'Beslissing De Hoge Raad verwerpt het beroep'),
        ):
            with self.subTest(line=line):
                self.first(court, line, 'paragraph')

    def test_captions(self):
        for court, line in (
            ('pl-nsa', 'p o s t a n a w i a :'), ('pl-nsa', 'orzeka:'),
            ('fr-cass', 'PAR CES MOTIFS; la Cour :'),
            ('fr-cass', "PAR CES MOTIFS, et sans qu'il y ait lieu de statuer sur le second moyen :"),
            ('fr-cass', "Par ces motifs, et sans qu’il soit nécessaire d’examiner le moyen subsidiaire du pourvoi :"),
            ('fr-cass', 'PAR CES MOTIFS :'), ('fr-cass', 'D É C I D E :'),
            ('de-bverwg', 'T e n o r'), ('de-bverwg', 'für Recht erkannt:'),
            ('nl-hr', '4. Beslissing'),
        ):
            with self.subTest(line=line):
                self.first(court, line, 'heading')

    def test_dutch_role_is_not_itself_a_caption(self):
        for line, kind in [('4. Beslissing', 'heading'), ('Verwerpt het beroep', 'paragraph')]:
            raw = ('<uitspraak><section role="beslissing"><para>' + line +
                   '</para></section></uitspraak>').encode()
            groups = layout('nl-hr', raw, 'application/xml')[4]
            self.assertEqual(groups, [('operative_part', [(0, kind)])])
