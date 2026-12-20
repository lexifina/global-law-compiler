"""Synthetic minimal pairs: preserve evidence, not normative interpretation."""
import unittest
from compiler.ids import keys, spans


class TestQualifierEvidence(unittest.TestCase):
    def pair(self, start, end, *variants):
        hashes = set()
        for variant in variants:
            with self.subTest(variant=variant):
                text = start + variant + end
                raw = text.encode()
                h = keys.text_key(raw)
                hashes.add(h)
                left, right = spans.chars_to_bytes(raw, len(start), len(start + variant))
                self.assertEqual((len(start.encode()), len(raw)-len(end.encode())), (left, right))
                self.assertEqual(spans.check_span((h, left, right), {h: raw}), variant.encode())
        self.assertEqual(len(variants), len(hashes))

    def test_local_effect(self):
        self.pair('§ 1. The external Act is repealed ', '.', 'as applied here', 'in full')
        self.pair('§ 2. The Act ', ' article 2.', 'repeals', 'is repealed by')

    def test_negative_scope(self):
        self.pair('Les articles R. 1 et R. 2 ', ' applicables.', 'sont', 'ne sont pas')

    def test_modality(self):
        self.pair('第七条 当事人', '申请。', '可以', '应当')

    def test_anchor(self):
        self.pair('この法律は、', 'から施行する。', '公布の日', '令和元年法律第一号の施行の日')
        self.pair('يعمل به بعد ثلاثين يوماً من تاريخ ', ' في المملكة.', 'نشره', 'صدوره')

    def test_distinct_ranges(self):
        self.pair('z wyjątkiem § 23', '31.', '‒', '–', '-', ' i ')
        self.pair('Przepis wchodzi ', '.', 'wżycie zdniem ogłoszenia', 'w życie z dniem ogłoszenia')
