"""e-Gov 法令の条文構造と法令XML: ArticleTitle, ArticleCaption and Num.
https://laws.e-gov.go.jp/docs/law-data-basic/8ebd8bc-law-structure-and-xml/
"""
import unittest

try:
    from compiler.frontends.jp_git import labels
except ModuleNotFoundError as exc:
    if exc.name not in {'compiler', 'compiler.frontends', 'compiler.frontends.jp_git'}:
        raise
    labels = None


@unittest.skipUnless(labels, 'requires the P5 frontend')
class JapaneseTitle(unittest.TestCase):
    def test_branch_depth(self):
        for raw, key in [('第三十八条', '38'), ('第三十八条の三', '38_3'),
                         ('第三十八条の三の二', '38_3_2'), ('第３８条ノ３ノ２', '38_3_2')]:
            with self.subTest(raw=raw):
                self.assertEqual(labels.art_key(raw), key)
                self.assertEqual(labels.lead_article(raw + '　本文'), (raw, key, len(raw)))

    def test_context(self):
        for line in ('（第三十八条）', '第三十八条の三の二を参照', '第三十八条の'):
            with self.subTest(line=line):
                self.assertIsNone(labels.lead_article(line))

    def test_groups_are_not_branches(self):
        self.assertEqual(labels.art_key('第十八条の二から第十八条の四まで'), '18_2..18_4')
        self.assertEqual(labels.art_key('第十八条及び第十九条'), '18+19')
