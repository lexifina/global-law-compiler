"""Dated change notes, deleted article bodies and final publication commands."""
import unittest

from compiler.frontends.common.boundaries import split_points


class Dated(unittest.TestCase):
    title = '제2절 사업소분 <개정 2021.7.13.>'
    deletion = '## 제15조\n\n제15조 삭제 <2020.9.29.>\n'
    revision = '경비를 지원할 수 있다.<개정 13.9.30.,2026.4.10.>\n\n'
    supplement = '부 칙 [1995-1-5]\n① (시행일) 이 조례는 공포한 날부터 시행한다.'

    def test_ko_terminal(self):
        for pre, tail in [(self.deletion, '제4장 영구임대주택 관리 <장 신설 2013.12.20>'),
                          ('세율은 1만원으로 한다. <개정 2021.7.13.>\r\n', self.title),
                          (self.revision, '제3장 <삭제 2020.7.10.>'),
                          (self.revision, '제4장 외국인투자기업의 지원')]:
            self.assertEqual(split_points(pre+tail, 'ko', 'KR'), ((len(pre.encode()), 'heading'),))
        p = self.revision + '제3장 <삭제 2020.7.10.>\n\n'
        self.assertEqual(split_points(p+'제4장 외국인투자기업의 지원', 'ko', 'KR'),
                         ((len(self.revision.encode()), 'heading'), (len(p.encode()), 'heading')))
        self.assertEqual(split_points(self.deletion+self.supplement, 'ko', 'KR'),
                         ((len(self.deletion.encode()), 'annex'),))

    def test_ko_veto(self):
        for pre in ('본문을 삭제 <2020.9.29.>\n', '규정 <개정 2021.7.13.>\n', '규정. <개정 2021.2.30.>\n',
                    '“' + self.deletion, '다음과 같이 개정한다.\n' + self.deletion):
            self.assertFalse(split_points(pre+self.title, 'ko', 'KR'))
        for tail in ('제2절 에 따라 <개정 2021.7.13.>', '제2절 <개정 2021.7.13.>',
                     '부 칙 [1995-1-5]\n규정을 인용한다.', '제2절 사업소분\n규정의 인용',
                     '제2절 사업소분 <개정 2021.17.13.>', '제3장 <삭제 2020.7.10.>\n제5장 제목'):
            self.assertFalse(split_points(self.deletion+tail, 'ko', 'KR'))


class Commands(unittest.TestCase):
    def test_br_layout(self):
        for cmd in ('Publique-se. Intimem -se.', 'Publique-se. Intimem -\u200ese.',
                    'Publique-se.\nIntimem -se.'):
            pre = 'Nego provimento.\r\n'
            self.assertEqual(split_points(pre+cmd, 'pt', 'BR', True, host='judgment'),
                             ((len(pre.encode()), 'signature'),))
            for text in ('Na decisão:\n'+cmd, '“'+pre+cmd, pre+cmd+'\nNovo parágrafo.', pre+cmd+' nos autos.'):
                self.assertFalse(split_points(text, 'pt', 'BR', True, host='judgment'))
            self.assertFalse(split_points(pre+cmd, 'pt', 'BR', False, host='judgment'))
