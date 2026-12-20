import unittest
from compiler.frontends.p6courts.adapter import layout


class FrenchReasons(unittest.TestCase):
    def test_inner_titles(self):
        lines = ['Examen des moyens', '10. Texte.', 'Sur le deuxième moyen',
                 'Énoncé du moyen', '11. Énoncé du moyen', 'Réponse de la Cour',
                 'Sur le deuxième moyen, il est soutenu', 'Enoncé du moyen suivant']
        data, _, _, units, groups, _ = layout('fr-cass', '\n\n'.join(lines).encode(), 'text/plain')
        self.assertEqual([data[a:b].decode() for a, b, *_ in units], lines)
        self.assertEqual([i for sec, group in groups for i, k in group if k == 'heading'], [0, 2, 3, 5])

    def test_outside_reasons(self):
        raw = b'Faits et proc\xc3\xa9dure\n\nEnonc\xc3\xa9 du moyen'
        groups = layout('fr-cass', raw, 'text/plain')[4]
        self.assertEqual(groups[-1][1][-1][1], 'paragraph')

    def test_grief_after_facts(self):
        lines = ['Faits et procédure', '1. Texte.', 'Examen du grief', 'Exposé du grief',
                 '2. Texte.', 'Réponse de la Cour', '3. Texte.']
        groups = layout('fr-cass', '\n\n'.join(lines).encode(), 'text/plain')[4]
        self.assertEqual([(s, i) for s, g in groups for i, k in g if k == 'heading'],
                         [('facts', 0), ('reasoning', 2), ('reasoning', 3), ('reasoning', 5)])

    def test_scope_after_answer(self):
        lines = ['Examen du moyen', '1. Texte.', 'Portée et conséquences de la cassation',
                 '2. Texte.', 'Portée et conséquences de la cassation partielle dans ce litige']
        groups = layout('fr-cass', '\n\n'.join(lines).encode(), 'text/plain')[4]
        self.assertEqual([i for s, g in groups for i, k in g if k == 'heading'], [0, 2])

    def test_constitutional_questions(self):
        for obj in ('de la question prioritaire', 'des questions prioritaires'):
            with self.subTest(obj=obj):
                subject = obj + ' de constitutionnalité'
                lines = ['Faits et procédure', '4. Texte.', 'Enoncé ' + subject,
                         '5. Texte.', 'Examen ' + subject, '6. Texte.',
                         'Examen ' + subject + ' demandé par écrit']
                groups = layout('fr-cass', '\n\n'.join(lines).encode(), 'text/plain')[4]
                self.assertEqual([(s, i) for s, g in groups for i, k in g if k == 'heading'],
                                 [('facts', 0), ('reasoning', 2), ('reasoning', 4)])
