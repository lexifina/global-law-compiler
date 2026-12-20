import unittest
from compiler.frontends.p6courts.adapter import layout


def units_of(lines, sep='\n'):
    data, _, _, units, groups, _ = layout('fr-cass', sep.join(lines).encode(), 'text/plain')
    kinds = {i: k for _, g in groups for i, k in g}
    return [data[a:b].decode() for a, b, *_ in units], [kinds[i] for i in range(len(units))]


class FrenchOpenings(unittest.TestCase):
    """Absorption classes found by the shared detector over gen8 (FR)."""

    def test_old_ground_after_recital(self):
        # class A: "Sur le moyen de cassation ... ;" after "Vu les mémoires ..."
        lines = ['Vu les mémoires produits ;',
                 'Sur le moyen de cassation pris de la violation des articles 8 et 593 du Code de procédure pénale ;',
                 'Attendu que la cour a statué ;']
        texts, _ = units_of(lines)
        self.assertEqual(texts, lines)

    def test_old_ground_variants(self):
        for g in ('Sur le moyen de cassation ;', 'Sur le moyen additionnel propre à Jean D... et pris de la violation des articles 388 et 593 ;',
                  "Sur le moyen relevé d'office, pris de la violation de l'article 593 du code de procédure pénale ;",
                  'Sur le moyen unique de cassation proposé par le Fonds de garantie et pris de la violation des articles 1 et 2 ;'):
            with self.subTest(g=g):
                lines = ['Vu le mémoire personnel régulièrement produit ;', g, 'Attendu que le moyen est inopérant ;']
                self.assertEqual(units_of(lines)[0], lines)

    def test_ground_caption_with_branch(self):
        # class A2: "Sur le moyen, pris en sa seconde branche" after a facts paragraph
        lines = ['3. En 2016, M. et Mme [Z] ont assigné le bailleur.', 'Sur le moyen, pris en sa deuxième branche',
                 'Enoncé du moyen', '4. M. et Mme [Z] font grief à l\'arrêt de rejeter leurs demandes.']
        texts, kinds = units_of(lines)
        self.assertEqual(texts, lines)
        self.assertEqual(kinds[1], 'heading')

    def test_order_formula(self):
        # class B: "Par ces motifs, ... ;" ending a reasoning paragraph
        lines = ["Attendu que le moyen ne peut être accueilli ;",
                 "Par ces motifs, et sans qu'il y ait lieu d'examiner le moyen proposé dans le mémoire principal ;",
                 'CASSE ET ANNULE l\'arrêt.']
        self.assertEqual(units_of(lines)[0][:2], lines[:2])

    def test_claim_and_runin_topic(self):
        # class C: "Sur la demande de ...," and "Sur les ... : En application"
        lines = ["Qu'elle sera déboutée de sa demande de dommages et intérêts ;", 'Sur la demande de prestation compensatoire,',
                 'que le divorce est prononcé aux torts exclusifs de Madame X...']
        self.assertEqual(units_of(lines)[0][:1], lines[:1])
        lines = ['Ce sont donc les règles de la copropriété qui doivent prévaloir.',
                 "Sur les troubles allégués et les responsabilités : En application de l'article 9 de la loi du 10 juillet 1965, chaque copropriétaire use."]
        self.assertEqual(units_of(lines)[0], lines)

    def test_wraps_and_quotes_stay(self):
        # a wrapped line and a quoted order inside a sentence are not openings
        lines = ['Attendu que la cour retient que le premier juge a dit', 'par ces motifs que la demande est rejetée ;']
        self.assertEqual(units_of(lines)[0], ['\n'.join(lines)])
        # (a capitalised "Par ces motifs" line inside a quotation already opens a
        # unit through the shared heading list at 41515d7d; not changed here)
        lines = ['Attendu que la cour a relevé, dans les motifs de sa décision', 'Sur le moyen soulevé par la défense, que celui-ci était tardif ;']
        self.assertEqual(units_of(lines)[0], ['\n'.join(lines)])


if __name__ == '__main__':
    unittest.main()


def test_dotted_annex_heading_not_inline_reference():
    lines = ['MOYENS ANNEXES au présent arrêt.', 'Le juge se réfère aux moyens annexés au présent arrêt.']
    assert units_of(lines, '\n\n') == (lines, ['heading', 'note'])


def test_request_caption_between_comma_terminated_recitals():
    lines = ['Attendu que le conseil condamnera la société à verser 10 euros,',
             'Sur la demande de dommages et intérêts pour nullité de sanction disciplinaire,',
             'Vu les développements précédents,']
    assert units_of(lines) == (lines, ['paragraph', 'heading', 'paragraph'])
    lines = ['Le texte imprimé comporte,', 'Sur la demande de prestation,', 'une annotation relative au délai.']
    assert units_of(lines)[0] == ['\n'.join(lines)]
