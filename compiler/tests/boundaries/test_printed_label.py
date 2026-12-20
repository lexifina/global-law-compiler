"""The designation is a source slice, not a recomputed number."""
import unittest

from compiler.frontends.common.printed_label import printed_label


class Printed(unittest.TestCase):
    def test_provisions(self):
        for lang, label, body in (
            ('pt', 'Artigo 2.º-A', ' Objeto'), ('es', 'Artículo 5-A.', ' Pago'),
            ('es', 'Artículo 4-1.', '- Para efectos'), ('ko', '제10조의2', '(목적)'), ('zh', '第十七条', '　本文'),
            ('ja', '第十二条の二', '　目的'), ('ja', '第３条', '　本文'),
            ('es', 'Artículo 4-1.', ' Título'), ('es', 'Artículo 1o.', ' Texto'),
            ('pt', 'Art. 1º:', ' Texto'), ('pt', 'Artigo 2.º', ' Objeto'),
            ('en', 'Article 32a.', ' First'), ('en', 'Section 7A.', ' Scope'),
            ('de', '§ 2.', ' Teil'), ('fr', 'Article 1er', ''),
            ('es', 'Artículo 2 Bis.', ' Norma'), ('tr', 'MADDE 1', ' – Amaç'),
            ('fr', 'Article 4', ' : Le présent arrêté'), ('es', 'Artículo 3°', '.- Vigencia'),
        ):
            with self.subTest(label=label):
                self.assertEqual(printed_label('\n  ' + label + body, lang), label)

    def test_enumeration(self):
        for lang, label, body in (
            ('en', '1.', ' Short title'), ('en', '(a)', ' the term'),
            ('fr', 'b)', ' exemple'), ('de', '(3)', ' Satz'), ('en', '[11]', ' The order'),
            ('en', 'IV.', ' Conclusions'), ('pt', 'II', ' - Aplica-se'),
            ('fr', '1°', ' La déclaration'), ('en', '(ix)', ''), ('es', 'A.', ' TÍTULO'),
            ('ko', '①', '본문'), ('ja', '２', '　この法律'), ('zh', '一、', '范围'),
            ('zh', '（十二）', '规定'), ('ja', '（イ）', '本文'), ('ko', '가.', ' 사항'),
            ('zh', '３．', '本文'), ('ja', '二', '　ここに'), ('ko', '⑫', ' 내용'),
            ('fr', '1.2.', ' Droit'), ('en', '（ａ）', ' Text'),
        ):
            with self.subTest(label=label):
                self.assertEqual(printed_label(label + body, lang), label)

    def test_nonlabels(self):
        for s in ('2024. Budget', '1. January 2020', 'N° 11', 'Art. 1-A/3', 'Section 3.1 Conditions',
                  '1.5.2023.', '1. 2023', 'Article 1(a) of Act', 'Art. 1.-3', '§ 2.1 Misc', '12.03.2023', '(2024) Order', '(2020/93)', '1.5 percent',
                  '1. 2. 2018', '1.000,00 euros', '35% of gross', '(12 kg)', '2.5%',
                  '1.2 million', '(a] text', '3.14 is pi', 'I am', 'A. Smith', 'CIVIC. Foo',
                  'The law\n1. Short title', 'quoted: (2)', '« Article 2.', '“(a) quote”',
                  'Article 3(1) of Regulation', 'Article 2 of the Treaty', 'Section 3.1(a) applies',
                  'Article 1er de la loi', 'Art. 2 de la loi', '제3조에 따른', '第一条规定的',
                  '一千人', '十二月', '２年', '2021年', '２００５　法律', '一月一日', '3.14',
                  'A law', 'Section Xylophone', 'Article history', 'a)nd text', '', 'Section 1-2-3a(b)'):
            with self.subTest(text=s):
                self.assertEqual(printed_label(s, 'ja' if '　' in s else ''), '')
