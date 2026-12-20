"""FLAG-20283–5: boundaries in a single printed block of a judgment."""
from importlib.util import find_spec
import unittest

if (find_spec('compiler.frontends.courts_repo') is None or
        find_spec('compiler.frontends.courts_repo.rules_cn') is None):
    raise unittest.SkipTest('needs Gazette rules')

from compiler.frontends.courts_repo import rules_cn


class Gazette(unittest.TestCase):
    def classify(self, text):
        lines = ['---\ncase: test\n---', '# 标题', '事实。', '本院认为。', '判决如下：', '驳回。', *text.splitlines()]
        data = '\n'.join(lines).encode()
        units, a = [], 0
        for line in lines:
            b = a + len(line.encode())
            units.append((a, b, line))
            a = b + 1
        labels = rules_cn.classify(units, data, {})['labels']
        return {data[a:b].decode(): k for (a, b, _), (_, k) in zip(units, labels, strict=True)}

    def test_reference(self):
        ref = '维持原判第一、二、三项。'
        self.assertIn(ref, self.classify(ref))

    def test_items(self):
        for end in ('。', '。”', '\ue008', '】'):
            with self.subTest(end=end):
                rows = self.classify('（三）“内容' + end + '（四）其他。')
                self.assertIn('（四）其他。', rows)

    def test_signature(self):
        self.assertEqual(self.classify('审判员　甲　书 记 员　乙').get('书 记 员　乙'), 'signature')

    def test_intermediate_signature(self):
        rows = self.classify('审判员　甲\n书记员　乙\n最高人民法院判决书\n另案。\n审判员　丙\n书记员　丁')
        self.assertEqual(rows['审判员　甲'], 'signature')
        self.assertEqual(rows['书记员　乙'], 'signature')
        self.assertEqual(rows['最高人民法院判决书'], 'heading')
        self.assertEqual(rows['另案。'], 'paragraph')
