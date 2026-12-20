"""Local-act terminal titles and supplementary matter, including close calls."""
import unittest

from compiler.frontends.common.boundaries import partition, split_points


class Tails(unittest.TestCase):
    def check(self, country, before, *parts, kind='heading'):
        text = before + ''.join(parts)
        pts = split_points(text, '', country)
        self.assertEqual([k for _, k in pts], [kind] * len(parts))
        self.assertEqual([text.encode()[a:b].decode() for a,b,_ in partition(text, pts)],
                         [before, *parts])

    def test_compact(self):
        self.check('l:jp-ama', '事務を処理する。\n', '    第４章出先機関')
        for word in ('第４章参照', '第４章関係', '第４章以下', '第４章の規定', '第４章から', '第４章出先機関により', '第４章出先機関\n第１２条', '第４条出先機関'):
            self.assertFalse(split_points('処理する。\n'+word, 'ja', 'JP'))

    def test_form_chain(self):
        self.check('KR','수정하여 사용한다.\n\n','별표 1\n','별지 제1호서식\n','별표 2\n',
                   '별지 제2호서식\n','별지 제3호서식', kind='annex')
        self.check('KR', '시행한다.\n', '별표 1\n부칙 제1호서식', kind='annex')
        for tail in ('별지 제1호서식에 따라', '별지 제1호서식', '별지 제1호서식\n에 따른다.',
                     '「시행한다.\n별지 제1호서식\n」'):
            self.assertFalse(split_points('시행한다.\n'+tail, 'ko', 'KR'))

    def test_dated(self):
        self.check('KR', '이입 조치한다.\n', '부 칙 [1999-6-23]\n공포한 날부터 시행한다.\n',
                   '부 칙 [2008-11-10]\n공포한 날부터 시행한다.\n', '부 칙 [2013. 12. 20.]', kind='annex')
        for tail in ('부 칙 [2001-02-29]', '부 칙 [2020-12-20]에 따라', '부 칙 [2020-12-20]\n을 참조한다.',
                     '부 칙 [2020-12-20] 참조', '다음과 같이 개정한다.\n부 칙 [1999-6-23]'):
            self.assertFalse(split_points('시행한다.\n'+tail, 'ko', 'KR'))

    def test_wrapped(self):
        self.check('2:vn-vbpl-snapshot','theo Thông tư này.\n',
                   'Chương III\nQUẢN LÝ, SỬ DỤNG, KHAI THÁC HỆ THỐNG THÔNG TIN\nBÁO CÁO CỦA BỘ VĂN HÓA, THỂ THAO VÀ DU LỊCH')
        for tail in ('QUY ĐỊNH\nĐiều 8.', 'QUY ĐỊNH\nBÁO CÁO.', 'QUY ĐỊNH\nBÁO CÁO\nTHI HÀNH'):
            self.assertFalse(split_points('Áp dụng.\nChương III\n'+tail, 'vi', 'VN'))

    def test_chapters(self):
        self.check('RO', 'REGULAMENT\nDE ORGANIZARE ŞI FUNCŢIONARE\nA POLIŢIEI LOCALE DIN MUNICIPIUL GALAŢI\n\n',
                   'CAPITOLUL I. Dispoziţii generale')
        self.check('RO','Poliţiei Locale.\n\nHCL 173.doc\n\n','CAPITOLUL VI. Alte dispoziţii')
        self.check('RO','Poliţiei Locale.\n','CAPITOLUL V. Atribuţiile structurilor Poliţiei Locale\n',
                   '1. Serviciul siguranţă publică şi pază obiective')
        for head in ('A se vedea\n', 'HCL 173.doc\n', 'ANEXA\n', 'conform fişierului\nHCL 173.doc\n'):
            self.assertFalse(split_points(head+'CAPITOLUL VI. Alte dispoziţii', 'ro', 'RO'))
        for tail in ('1. Se aplică.', '1. conform legii', 'Art. 23. Reguli'):
            self.assertFalse(split_points('Locale.\nCAPITOLUL V. Atribuţiile\n'+tail, 'ro', 'RO'))
