"""Printed line boundaries inside blocks and order formulae in reasons."""
import unittest

from compiler.frontends.p6courts.adapter import layout


def leaves(court, text):
    raw = text.encode()
    data, _, _, units, groups, _ = layout(court, raw, 'text/plain')
    assert data == raw
    result, end = [], 0
    for sec, group in groups:
        for i, kind in group:
            start, stop, printed = units[i]
            assert end <= start < stop and not raw[end:start].strip()
            assert raw[start:stop].decode() == printed
            result.append((sec, kind, printed))
            end = stop
    assert not raw[end:].strip()
    return result


class PolishReasons(unittest.TestCase):
    def test_quoted_formula_cannot_displace_order(self):
        for heading in ('UZASADNIENIE', '## Uzasadnienie:', 'U Z A S A D N I E N I E'):
            for formula in ('postanawia:', 'orzeka :', 'p o s t a n a w i a:'):
                for decision in ('oddala skargę.', '1. umorzyć postępowanie.', 'o r z e k a oddalić skargę.'):
                    with self.subTest(heading=heading, formula=formula, decision=decision):
                        raw = f'SENTENCJA\nPo rozpoznaniu sprawy {decision}\n\n{heading}\n\nSąd {formula} przekazać.'
                        got = leaves('pl-nsa', raw)
                        self.assertEqual([t for s, _, t in got if s == 'operative_part'], [decision])
                        self.assertEqual(got[-1], ('reasoning', 'paragraph', f'Sąd {formula} przekazać.'))

    def test_no_order_in_reasons_alone(self):
        got = leaves('pl-nsa', 'SENTENCJA\n\nWyrok.\n\nUZASADNIENIE\n\nSąd orzeka: uchylić.')
        self.assertNotIn('operative_part', [s for s, _, _ in got])

    def test_true_early_formula(self):
        raw = 'SENTENCJA\n\nSąd postanawia: umorzyć.\n\nUZASADNIENIE\n\nSąd orzeka: uchylić.'
        got = leaves('pl-nsa', raw)
        self.assertEqual([t for s, _, t in got if s == 'operative_part'], ['postanawia: umorzyć.'])


class FrenchLines(unittest.TestCase):
    def test_reasoning_headings_with_single_newline(self):
        lines = ['Examen du moyen', 'Énoncé du moyen', '7. Texte\nsur deux lignes.',
                 'Réponse de la Cour', '8. Texte.', 'Portée et conséquences de la cassation :',
                 '9. Texte.', 'PAR CES MOTIFS :', 'REJETTE le pourvoi.']
        got = leaves('fr-cass', '\n  '.join(lines))
        self.assertEqual([t for _, _, t in got], lines)
        self.assertEqual([i for i, (_, k, _) in enumerate(got) if k == 'heading'], [0, 1, 3, 5, 7])

    def test_numbered_grounds_and_annex(self):
        lines = ['Examen du moyen', 'La Cour :', '1° le moyen est joint.',
                 '« 1. Texte\nsur deux lignes.', '2. Ces motifs sont lus. »',
                 'PAR CES MOTIFS :', 'REJETTE le pourvoi.', 'MOYEN ANNEXE',
                 '1. En droit\net en fait.', '2. Sur le fond.']
        got = leaves('fr-cass', '\n'.join(lines))
        self.assertEqual([t for _, _, t in got], lines)
        self.assertEqual([k for _, k, _ in got[7:]], ['heading', 'note', 'note'])  # annex caption is a heading (FLAG-20290)
        self.assertEqual([k for _, k, _ in got[1:5]], ['paragraph'] * 4)

    def test_wrapped_prose_amounts_dates_and_citations(self):
        words = ('Pour la somme de\n628. 838 euros, le\n3. avril, suivant l’article\n'
                 '12. du texte.\nRéponse de la Cour sur ce point.\nPortée et conséquences en cause.')
        got = leaves('fr-cass', 'Examen du moyen\n\n' + words)
        self.assertEqual(got[-1], ('reasoning', 'paragraph', words))

    def test_subtopics_before_and_inside_annex(self):
        lines = ['LA COUR a rendu l’arrêt suivant :',
                 'Sur les deux moyens réunis, pris en leurs diverses branches, ci-après annexés :',
                 'Attendu que les demandes sont jointes :', 'Sur le moyen, pris en sa quatrième branche :',
                 'La demande est rejetée.', 'PAR CES MOTIFS :', 'REJETTE le pourvoi.',
                 'MOYENS ANNEXES', 'ALORS QUE le moyen est fondé.',
                 'Moyen produit par la partie demanderesse.', 'Sur les conditions de la demande :',
                 'Première branche.', 'Sur les conséquences du rejet', 'Seconde branche.']
        got = leaves('fr-cass', '\n'.join(lines))
        self.assertEqual([t for _, _, t in got], lines)
        self.assertEqual([i for i, (_, k, _) in enumerate(got) if k == 'heading'], [0, 1, 3, 5, 7, 10, 12])
        self.assertEqual([i for i, (_, k, _) in enumerate(got) if k == 'note'], [8, 9, 11, 13])

    def test_signing_before_long_annex_or_second_formula(self):
        for closing in ('Ainsi fait et jugé par la Cour.', 'Ainsi jugé et prononcé.', 'AINSI DÉCIDÉ.'):
            body = ['PAR CES MOTIFS :', 'REJETTE le pourvoi.', closing, 'En foi de quoi le présent arrêt est signé.']
            got = leaves('fr-cass', '\n'.join(body + ['MOYEN ANNEXE', 'ALORS QUE la demande est rejetée. ' * 20]))
            self.assertEqual([k for _, k, _ in got[:5]], ['heading', 'paragraph', 'signature', 'signature', 'heading'])
            self.assertEqual([t for _, _, t in got[:4]], body)

    def test_short_factual_or_reasoning_prose_is_not_a_caption(self):
        for line in ('Attendu que les juges du fond ont été saisis de deux instances :',
                     'ATTENDU QUE LA DEMANDE EST RECEVABLE :', 'Vu le code civil :',
                     'Considérant que la requête est fondée :'):
            self.assertEqual(leaves('fr-cass', line)[0][1], 'paragraph')
        self.assertEqual(leaves('fr-cass', 'Vu la procédure suivante :')[0][1], 'heading')

    def test_ordinary_continuations(self):
        text = ('Le juge statue\nsur les conditions de la demande\net les suites.\n'
                'Ainsi le demandeur invoque un moyen produit par la partie adverse.')
        self.assertEqual(leaves('fr-cass', 'Examen du moyen\n\n' + text)[-1][2], text)

    def test_line_number_slash_and_separate_orders(self):
        lines = ['Examen du moyen', 'Le jugement énonce :', '1°/ que le délai est expiré ;',
                 '2°/ que l’acte est tardif.', 'PAR CES MOTIFS :', 'REJETTE le pourvoi ;',
                 'Condamne la partie aux dépens ;', 'Dit que le jugement est définitif.']
        got = leaves('fr-cass', '\n'.join(lines))
        self.assertEqual([t for _, _, t in got], lines)
        self.assertEqual([k for _, k, _ in got[-3:]], ['paragraph'] * 3)

    def test_annex_and_successive_pleas(self):
        lines = ['PAR CES MOTIFS :', 'REJETTE le pourvoi.', 'MOYENS ANNEXES',
                 'PREMIER MOYEN DE CASSATION', 'Il est fait grief au jugement ;',
                 'AUX MOTIFS QUE le délai est expiré ;', 'ET AUX MOTIFS QUE la demande est tardive ;',
                 'ALORS QUE le délai n’est pas expiré.', 'SECOND MOYEN DE CASSATION',
                 'Il est reproché à l’arrêt de rejeter la demande ;', 'Alors, enfin, que le délai court.']
        got = leaves('fr-cass', '\n'.join(lines))
        self.assertEqual([t for _, _, t in got], lines)
        self.assertEqual(got[2][1], 'heading')
        self.assertEqual([k for _, k, _ in got[3:]], ['heading'] + ['note'] * 4 + ['heading', 'note', 'note'])

    def test_printed_caption_outside_reasons_retains_boundary_and_section(self):
        for marker in ['Réponse de la Cour', 'Énoncé du moyen :', 'Portée et conséquences de la cassation']:
            lines = ['Faits et procédure', 'La partie demande :', marker, 'Le défaut est établi.']
            got = leaves('fr-cass', '\n'.join(lines))
            self.assertEqual([t for _, _, t in got], lines)
            self.assertEqual(got[2], ('facts', 'paragraph', marker))

    def test_shared_printed_boundaries_inside_french_block(self):
        lines = ['Examen du moyen', 'La pièce cite :', 'Chapitre IV', 'La règle se lit ainsi.',
                 'Fait à la date indiquée.', 'A N N E X E', 'La pièce jointe.']
        got = leaves('fr-cass', '\n'.join(lines))
        self.assertEqual([t for _, _, t in got], lines)
        wrapped = 'La règle du\nChapitre IV doit être lue avec la suivante.'
        self.assertEqual(leaves('fr-cass', 'Examen du moyen\n\n' + wrapped)[-1][2], wrapped)
