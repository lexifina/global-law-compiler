"""Unquoted TST paragraphs in the second court family."""
import unittest

from compiler.frontends.common.boundaries import split_points


def _points(t, last=False):
    return split_points(t, 'pt', 'BR', last, host='judgment')


class Orders(unittest.TestCase):
    def test_panel(self):
        tail = 'ACORDAM\nos Ministros da Quarta Turma do Tribunal Superior do Trabalho\n,\npor unanimidade.'
        for title in ['ISTO POSTO\n', 'POSTO\n']:
            for body in [tail, tail.replace('Ministros', 'Mi\nnistros'), tail.replace(' da ', '\nda ')]:
                self.assertEqual(_points(title + body), ((len(title), 'paragraph'),))
        for t in ['Diz a decisão;\n' + tail, '«ISTO POSTO\n' + tail + '»',
                  'ISTO POSTO\nACORDAM os Ministros na interpretação da lei.',
                  'A parte ré;\nACORDAM\nos Desembargadores da Seção Especializada',
                  'ISTO POSTO\nACORDAM\nos órgãos de primeira instância.']:
            self.assertFalse(_points(t))

    def test_dispositive(self):
        p = 'Nego provimento ao agravo de instrumento.\n'
        title = 'III - DISPOSITIVO\n'
        body = 'Ante o exposto, com fundamento no art. 118, X, do Regimento Interno do TST,\nCONHEÇO.'
        self.assertEqual(_points(p+title+body), ((len(p), 'heading'), (len(p+title), 'paragraph')))
        for t in ['«' + p+title+body+'»', p+title+'é citado nesta decisão.', p+title.rstrip()+' LEGAL\n'+body]:
            self.assertFalse(_points(t))

    def test_place(self):
        p = 'No mérito,\nnegar-lhe provimento.\n'
        d = 'Brasília, 14 de outubro de 2026.'
        self.assertEqual(_points(p+d, True), ((len(p.encode()), 'signature'),))
        self.assertFalse(_points(p+d))
        self.assertFalse(split_points(p+d, 'pt', 'PT', True, host='judgment'))
        for t in [p+d+'\nSegue o relatório.', p+d[:-1]+' será feriado.', p+d[10:],
                  '«'+p+d+'»', p+'Brasília, 77 de outubro de 2026.', 'válida em\n'+d]:
            self.assertFalse(_points(t, True))
