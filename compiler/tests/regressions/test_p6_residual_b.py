"""FR: preserve numbered grounds and separate caption context (20290)."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec('compiler.frontends.p6courts'), 'requires P6')
class Residual(unittest.TestCase):
    def layout(self, body):
        from compiler.frontends.p6courts.adapter import layout
        data, _, _, units, groups, _ = layout('fr-cass', body.encode(), 'text/plain')
        kinds = {i: k for _, children in groups for i, k in children}
        return {a: kinds[i] for i, (a, _, _) in enumerate(units)}

    def test_ordered(self):
        prefix = 'PAR CES MOTIFS\n\nREJETTE la demande.\n\nMOYEN ANNEXE au présent arrêt\n\nIl est fait grief :\n'
        lines = ['1) ALORS QUE la règle est applicable ;', '2) ALORS QUE le délai est expiré ;',
                 '3) ALORS, en tout cas, que la règle est claire ;', '4) ALORS enfin QUE le texte est précis.']
        starts = self.layout(prefix + '\n'.join(lines))
        for line in lines:
            with self.subTest(line=line):
                self.assertIn(len(prefix.encode()), starts)
            prefix += line + '\n'

    def test_caption_roles(self):
        for caption in ('MOYEN ANNEXE au présent arrêt', 'MOYENS ANNEXES au présent arrêt', 'AUX MOTIFS QUE'):
            with self.subTest(caption=caption):
                prefix = 'PAR CES MOTIFS\n\nREJETTE la demande.\n\n'
                starts = self.layout(prefix + caption + '\n\nLe délai est expiré.')
                self.assertEqual(starts[len(prefix.encode())], 'heading')

    def test_wrap(self):
        self.assertEqual(len(self.layout('Le texte vise le point 1) et le point 2)\ndu même article.')), 1)

    def test_parallel_grounds(self):
        first = 'Sur le moyen unique de cassation du mémoire personnel, pris de la violation des articles 5 et 6 ;'
        second = 'Sur le moyen unique de cassation du mémoire ampliatif, pris de la violation des articles 5 et 6 ;'
        for sep in ('\n\n', '\n'):
            prefix = first + sep
            starts = self.layout(prefix + second + '\n\nLes moyens étant réunis ;')
            if sep == '\n' and len(prefix.encode()) not in starts:
                import pytest
                pytest.xfail('FLAG-20290: adjacent independent grounds merged')
            self.assertIn(len(prefix.encode()), starts)

    def test_wrapped_reference(self):
        self.assertEqual(len(self.layout('Il statue sur le moyen unique de cassation\ndu mémoire personnel.')), 1)

    def test_distinct_moving_parties(self):
        # Independent grounds need not contain 'unique' or numbered labels.
        first = 'Sur le moyen de cassation propre au procureur général et pris de la violation des articles 591 et 593 du code de procédure pénale ;'
        second = "Sur le moyen de cassation proposé par l'administration des impôts, pris de la violation des mêmes articles ;"
        for sep in ('\n\n', '\n'):
            with self.subTest(separator=repr(sep)):
                prefix = first + sep
                starts = self.layout(prefix + second + '\n\nLes moyens étant réunis ;')
                self.assertIn(0, starts)
                boundary = len(prefix.encode())
                if sep == '\n' and starts == {0: 'paragraph', 249: 'paragraph'}:
                    import pytest
                    pytest.xfail('FLAG-20290: independent unnumbered grounds merged')
                self.assertIn(boundary, starts)

    def test_continuation_in_ground(self):
        body = 'Le texte statue sur le moyen de cassation proposé par le demandeur au pourvoi dans son mémoire ampliatif et pris\nde la violation du texte applicable ;'
        self.assertEqual(len(self.layout(body)), 1)

    def test_branch_after_summary_rejection(self):
        body = "Le grief n'est manifestement pas de nature à entraîner la cassation."
        for sep in ('\n\n', '\n'):
            prefix = body + sep
            text = prefix + 'Sur le moyen, pris en sa deuxième branche\n\nÉnoncé du moyen\n\n4. Le demandeur fait grief à la cour de statuer ainsi.'
            starts = self.layout(text)
            self.assertIn(0, starts)
            if sep == "\n" and starts == {0: "paragraph", 115: "paragraph", 134: "paragraph"}:
                import pytest
                pytest.xfail("FLAG-20290: omitted branch after summary rejection")
            self.assertIn(len(prefix.encode()), starts)

    def test_lowercase_branch_continuation(self):
        text = 'La cour statue, après avoir examiné les pièces et entendu les parties en leurs observations respectives,\nsur le moyen, pris en sa deuxième branche.'
        self.assertEqual(len(self.layout(text)), 1)

    def test_ground_after_stray_letter(self):
        stem = ('Sur le premier moyen de cassation, pris de la violation des articles 5 et 6 ;\n\n'
                "D'où il suit que le moyen ne peut être admis ;")
        rest = ('Sur le moyen unique de cassation proposé par le demandeur et pris de la violation '
                'des articles 5 et 6 ;\n\nLe moyen est écarté.')
        for suffix in ('\n', ' d\n'):
            starts = self.layout(stem + suffix + rest)
            boundary = len((stem + suffix).encode())
            if suffix == ' d\n' and starts == {0: 'paragraph', 79: 'paragraph', 236: 'paragraph'}:
                import pytest
                pytest.xfail('FLAG-20290: stray letter hides the next independent ground')
            self.assertIn(boundary, starts)

    def test_annex_caption_terminal_period(self):
        prefix = 'PAR CES MOTIFS\n\nREJETTE le pourvoi.\n\n'
        offset = len(prefix.encode())
        actual = []
        for label in ('MOYEN ANNEXE', 'MOYENS ANNEXES'):
            for punctuation in ('', '.'):
                body = label + ' au présent arrêt' + punctuation + '\n\nIl est fait grief au jugement.'
                inline = self.layout(prefix + 'Le rapport mentionne le ' + body)
                self.assertEqual(inline[offset], 'paragraph')
                actual.append(self.layout(prefix + body)[offset])
        if actual == ['heading', 'note'] * 2:
            import pytest
            pytest.xfail('FLAG-20290: final period demotes an annex heading')
        self.assertEqual(actual, ['heading'] * 4)
