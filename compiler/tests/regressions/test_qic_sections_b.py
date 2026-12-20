"""Standalone section labels after a title are not ordinary body lines."""
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec('compiler.frontends.courts_repo'), 'repository profile absent')
class QicSections(unittest.TestCase):
    def test_inner_markers(self):
        if not find_spec("compiler.frontends.courts_repo.rules_qa"):
            self.skipTest("requires QA rules")
        from compiler.frontends.courts_repo import rules_qa
        lines = ['---', 'court: Qatar International Court', '---', '# Case',
                 'الحكم', 'المحكمة :', 'الإجراءات', '١. نص.', 'الوقائع',
                 '٢. نص.', 'الأسباب', '٣. الوقائع في الدعوى.']
        data = ('\n'.join(lines) + '\n').encode()
        units = rules_qa.units(data, 'line')
        labels = rules_qa.classify(units, data, {})['labels']
        self.assertEqual(len(labels), len(lines))
        for i in (4, 5, 6, 8, 10):
            with self.subTest(i=i):
                self.assertIn(labels[i][1], ('heading', 'unparsed'))
        for i in (7, 9, 11):
            self.assertEqual(labels[i][1], 'paragraph')

    def test_between_numbered_paragraphs(self):
        """FLAG-20272: inner standalone bilingual sections and panel caption."""
        if not find_spec('compiler.frontends.courts_repo.rules_qa'):
            self.skipTest('requires QA rules')
        from compiler.frontends.courts_repo import rules_qa
        for title in ('Relief', 'Legal Framework', 'القرار', 'Submissions',
                      'Damages', 'The facts', 'The evidence', 'هيئة المحكمة:'):
            with self.subTest(title=title):
                lines = ['---', 'court: Qatar International Court', '---', '# Case',
                         'JUDGMENT', '27. Facts.', title, '28. Damages were disputed.',
                         'costs.', 'Relief was requested.']
                data = ('\n'.join(lines) + '\n').encode()
                labels = rules_qa.classify(rules_qa.units(data, 'line'), data, {})['labels']
                for i in (5, 7, 8, 9):
                    self.assertEqual(labels[i][1], 'paragraph')
                self.assertIn(labels[6][1], ('heading', 'unparsed'))
