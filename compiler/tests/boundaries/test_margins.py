"""Regression shapes from verifier draws 8, 20, 42, 57, 94 and 98."""
import unittest

from compiler.frontends.common.boundaries import split_points, partition


class Margins(unittest.TestCase):
    def test_municipal_pair(self):
        prefix = '§ 24\nDie Satzung tritt in Kraft.\n\n'
        caption = ' zur Satzung zur Errichtung und Prüfungsordnung der Schule (zu § '
        one = 'Anlage 1' + caption + '10)\nStundentafel\n\n'
        two = 'Anlage 2' + caption + '11)\nAusbildungsplan'
        t = prefix + one + two
        self.assertEqual(split_points(t, 'de', 'DE', True),
                         ((len(prefix.encode()), 'annex'), (len((prefix+one).encode()), 'annex')))
        for other in [t.replace('2 zur', '4 zur'), t.replace('11)', '11) gilt nicht.'),
                      t.replace('Kraft.', 'Kraft nach'), '«' + t + '»']:
            self.assertFalse(split_points(other, 'de', 'DE', True))

    def test_arabic_execution(self):
        prefix = 'ينشر هذا المرسوم ويبلغ حيث تدعو الحاجة. '
        date = 'بعبدا في 12 حزيران 1997'
        end = ' الإمضاء: س صدر عن رئيس الجمهورية'
        self.assertEqual(split_points(prefix + date + end, 'ar', 'LB', True),
                         ((len(prefix.encode()), 'signature'),))
        self.assertFalse(split_points(prefix + date + end, 'ar', 'LB', False))
        for t in (prefix + date, prefix + date + ' الإمضاء: س', '«' + prefix + date + end + '»',
                  prefix + date + ' ما عدا ذلك' + end):
            self.assertFalse(split_points(t, 'ar', 'LB', True))

    def test_brazilian_municipal(self):
        prefix = 'Entra em vigor na data de sua publicação.\n\n'
        date = '6 de junho de 1994'
        block = ('PREFEITURA DO MUNICÍPIO DE SÃO PAULO, aos ' + date + ', 441º da fundação.\n'
                 'PREFEITO\nPublicada na Secretaria do Governo Municipal, em ' + date + '.')
        self.assertEqual(split_points(prefix + block, 'pt', 'BR', True), ((len(prefix.encode()), 'signature'),))
        for t in (block.split('\n')[0], block.lower(), block.replace('em 6', 'em 7')):
            self.assertFalse(split_points(prefix+t, 'pt', 'BR', True))
        self.assertFalse(split_points(prefix + block, 'pt', 'BR', False))

    def test_printed_margins(self):
        prefix = 'This Act extends to\n'
        for cc, line in [('IN', '1874 : Bom III]            Maharashtra Hereditary Offices Act            21'),
                         ('IN', '22            Maharashtra Hereditary Offices Act            [1874 : Bom III'),
                         ('US', 'Ver.2018-1 Page 13 of 15'), ('US', 'Vcr. 01-01-12 Page 1 of 13')]:
            text = prefix + line + '\n\nall offices.'
            pts = split_points(text, 'en', cc)
            self.assertEqual(pts, ((len(prefix), 'furniture'), (text.index('all offices'), 'provision')))
            self.assertEqual(''.join(text[a:b] for a,b,_ in partition(text, pts)), text)
        for line in ['1874 : Bom III] Maharashtra Hereditary Offices Act 21',
                     'Ver.2018-1 Page 13 of 15 applies.', 'Vcr. 01-01-12 Page 16 of 13',
                     'See Page 13 of 15', 'Ver.2018-1 Page 0 of 3']:
            for cc in ['US', 'IN']:
                self.assertFalse(split_points(prefix + line, 'en', cc))

    def test_form_not_amendment(self):
        pre = ('Check ONE of the following three boxes:\n'
               'complete the following:\nSpecification # and Contract #\n')
        line = 'Vcr. 01-01-12 Page 1 of 13'
        self.assertEqual(split_points(pre + line, 'en', 'US'), ((len(pre), 'furniture'),))
        self.assertFalse(split_points('Insert the following:\n'+pre+line, 'en', 'US'))
        self.assertFalse(split_points('“'+pre+line+'\n”', 'en', 'US'))

    def test_appendix_resume(self):
        prefix = 'APPENDIX A\nDisclosure.\n'
        label = 'Ver.2018-1 Page 13 of 15\n\n'
        text = prefix + label + 'CITY OF CHICAGO'
        self.assertEqual(split_points(text, 'en', 'US', host='annex'),
                         ((len(prefix), 'furniture'), (len(prefix+label), 'annex')))
        self.assertFalse(split_points(prefix+'«\n'+label+'»', 'en', 'US', host='annex'))
