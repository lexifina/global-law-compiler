"""Exact printed evidence, including zero vs absent and direction vs target."""
import unittest
from compiler.ids import keys, spans


class Effects(unittest.TestCase):
    def distinguish(self, prefix, suffix, *variants):
        expr = set()
        for word in variants:
            text = prefix + word + suffix
            expr.add(keys.pexpr_key(text))
            if word:
                b = text.encode()
                h = keys.text_key(b)
                a, z = spans.chars_to_bytes(b, len(prefix), len(prefix + word))
                self.assertEqual(word.encode(), spans.check_span((h, a, z), {h:b}))
        self.assertEqual(len(variants), len(expr))

    def test_label(self):
        self.distinguish('', '이 규칙은 폐지한다.', '', '제0조 ', '제1조 ')
        self.distinguish('Art. ', ' A lei aplica-se.', '1.002.', '1002.', '1º')

    def test_scope(self):
        self.distinguish('調查時', '第十三條及第十四條之規定。', '準用', '適用')
        self.distinguish('§ 41 gilt ', '.', 'entsprechend', 'unmittelbar')
        self.distinguish('제13조를 ', '한다.', '준용', '적용')

    def test_clock(self):
        self.distinguish('يعمل به من تاريخ ', '.', 'صدوره', 'نشره')
        self.distinguish('Es tritt ', ' in Kraft.', 'am Tag der Verkündung',
                         'am Tag nach der Verkündung')

    def test_payload(self):
        self.distinguish('Section 4 is amended by deleting “', '”.', 'and', 'and the Act')
        self.distinguish('Sections ', ' are repealed.', 'four and seven', 'four to seven')
        self.distinguish('Fica ', ' a Lei nº 4.', 'revogada', 'mantida')
