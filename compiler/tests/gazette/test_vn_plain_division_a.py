"""B1.7 #22: a Vietnamese division head set as a plain line between blank lines ('Chương IV', 'Mục 2') in a text
whose articles are '##' headings closes the article before it and opens the division; a reference to a chapter
inside the text ('theo Chương II của Luật này') stays in the article."""
import unittest

from compiler.frontends.gazette import adapter
from glcv import keys

UNIT = '2:vn-congbao-secondary'
ROW = dict(unit=UNIT, act='acts/nghi-dinh/2026/1-2026-nd-cp', path='acts/nghi-dinh/2026/1-2026-nd-cp.md',
           work='w:' + UNIT + '/acts/nghi-dinh/2026/1-2026-nd-cp', expression='current', holding=UNIT,
           retrieved_from='file:/fixture/test.md', release='fixture')
DOC = ('# Nghị định 1/2026/NĐ-CP\n\nCHÍNH PHỦ\n\nChương I\n\nNHỮNG QUY ĐỊNH CHUNG\n\n'
       '## Điều 1. Phạm vi điều chỉnh\n\nNghị định này quy định chi tiết theo Chương II của Luật này.\n\n'
       '## Điều 2. Đối tượng áp dụng\n\n1. Tổ chức tài chính.\n\nMục 1\n\nĐÁNH GIÁ RỦI RO\n\n'
       '## Điều 3. Đánh giá\n\nd) Khi áp dụng biện pháp.\n\nChương IV\n\nĐIỀU KHOẢN THI HÀNH\n\n'
       '## Điều 4. Hiệu lực thi hành\n\n1. Nghị định này có hiệu lực.\n')


def emit(data):
    out = {}
    adapter.emit(out, ROW, data, keys, 'test')
    return out['node']


def text(data, n):
    return b' '.join(data[a:b] for _, a, b, *_ in n['segments']).decode()


class VnPlainDivision(unittest.TestCase):
    def test_plain_chapter_closes_article(self):
        data = DOC.encode()
        nodes = emit(data)
        prov = {tuple(n['ext']['path']): n for n in nodes if n['kind'] == 'provision'}
        self.assertEqual(sorted(prov), [('art:%d' % k,) for k in (1, 2, 3, 4)])
        self.assertNotIn('Chương IV', text(data, prov[('art:3',)]))
        self.assertNotIn('Mục 1', text(data, prov[('art:2',)]))
        self.assertIn('Chương II của Luật', text(data, prov[('art:1',)]))
        heads = [text(data, n) for n in nodes if n['kind'] == 'heading']
        self.assertTrue(any('Chương IV' in h and 'ĐIỀU KHOẢN THI HÀNH' in h for h in heads))
        self.assertTrue(any('Mục 1' in h for h in heads))


    def test_title_in_capitals_over_several_lines(self):
        # 338/2026/NĐ-CP: the chapter title runs over several capital lines; all of them are the heading, none
        # is a provision of its own
        doc = ('# Nghị định 1/2026/NĐ-CP\n\nCHÍNH PHỦ\n\nChương I\n\n'
               'SỬA ĐỔI, BỔ SUNG MỘT SỐ ĐIỀU CỦA NGHỊ ĐỊNH SỐ 21/2009/NĐ-CP NGÀY\n\n'
               'SĨ QUAN TẠI NGŨ HY SINH, TỪ TRẦN; SĨ QUAN TẠI NGŨ CHUYỂN SANG QUÂN NHÂN\n\n'
               'NGHỊ ĐỊNH SỐ 52/2025/NĐ-CP NGÀY 01 THÁNG 3 NĂM 2025\n\n'
               '## Điều 1. Sửa đổi khoản 2 Điều 2\n\n1. Chế độ trợ cấp.\n\n'
               '## Điều 2. Sửa đổi Điều 5\n\n1. Mức hưởng.\n\nChương II\n\n'
               'ĐIỀU KHOẢN THI HÀNH\n\n## Điều 3. Hiệu lực\n\nCó hiệu lực.\n\n'
               '## Điều 4. Trách nhiệm\n\nCác Bộ trưởng.\n')
        data = doc.encode()
        nodes = emit(data)
        prov = [n for n in nodes if n['kind'] == 'provision']
        self.assertEqual(sorted(tuple(n['ext']['path']) for n in prov), [('art:%d' % k,) for k in (1, 2, 3, 4)])
        self.assertFalse([n for n in prov if n['ext'].get('identity_pending') == 'positional_gap'])
        heads = [text(data, n) for n in nodes if n['kind'] == 'heading']
        self.assertTrue(any('Chương I' in h and 'NGHỊ ĐỊNH SỐ 52/2025' in h for h in heads))

if __name__ == '__main__':
    unittest.main()
