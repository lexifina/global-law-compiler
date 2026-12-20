import unittest

from .divisions import division_edges


class DivisionEdges(unittest.TestCase):
    def test_detached(self):
        for mark, title in [('PART IX', 'BUSINESS RECORDS'),
                            ('Capítulo VII', 'DE LAS RADIOCOMUNICACIONES')]:
            prefix = b'See Part VI and Part IX of these Regulations.\n\n'
            text = prefix + (mark + '\n\n' + title).encode()
            a, b = len(prefix), len(text) - len(title.encode())
            edges = list(division_edges(text, [(0, a-2, 'provision'),
                                               (a, b-2, 'heading'), (b, len(text), 'note')]))
            self.assertEqual(edges, [(a, b, 'title in note')])
            self.assertEqual(list(division_edges(text, [(a, len(text), 'heading')])), [])
            self.assertEqual(list(division_edges(text, [(a, b-2, 'heading'),
                                                        (b, len(text), 'heading')])), [])

    def test_absorbed(self):
        for label in ['TITRE II\n\nLES UNITES DE FORMATION',
                      'CAPÍTULO II. Principios, ámbito y clasificación',
                      'CAPÍTULO II\n\nOBJETIVOS', '- SECCIÓN SETIMA -\nCOORDINACIONES']:
            for left in [b'', b'Article 4.\n\n']:
                data = left + label.encode() + b'\n\n## Article 5.'
                self.assertEqual(list(division_edges(data, [(0, len(data), 'provision')])),
                                 [(len(left), len(left), 'marker in provision')])

    def test_prose_and_quotes(self):
        for text in ['See PART IX\nDOCUMENTS', '« TITRE II\n\nDISPOSITIONS »',
                     'Replacement: “\nTITRE II\n\nDISPOSITIONS\n”',
                     'A reference:\nCAPÍTULO II de la ley', 'TITRE II\nle décret est modifié.',
                     'PART IX\n\n185. A body', 'Section\n\nA TITLE']:
            data = text.encode()
            self.assertEqual(list(division_edges(data, [(0, len(data), 'provision')])), [])
