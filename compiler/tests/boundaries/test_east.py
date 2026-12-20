"""Separate table titles, supplements and tail divisions; not body citations."""
import unittest

from compiler.frontends.common.boundaries import partition, split_points


class East(unittest.TestCase):
    def test_titles(self):
        for cc, lang, body, titles in [
            ('JP', 'ja', '１月１日から施行する。', ('別表第２（第３条関係）', '別表(第9条関係)\n使用料',
                '附　則（平成二十年条例第七号）\n公布の日から施行する。', '付則', '第二章　管理')),
            ('CN', 'zh', '并向社会公布。', ('第二章\xa0 \xa0 车辆管理\n\n', '附件一', '附件')),
            ('TW', 'zh', '公布施行。', ('附表一', '第二章 總則')),
            ('KR', 'ko', '공포한 날부터 시행한다.', ('[별지 제1호서식] 여객자동차 운수사업 재정지원금 신청서',
                '[별지 제1호서식]', '별표 1', '부칙', '부 칙 〈2022. 3. 4. 조례 제123호〉\n제1조(시행일)', '제2장 기록물의 관리\n\n')),
        ]:
            for title in titles:
                with self.subTest(cc=cc, t=title):
                    a = body + '\r\n\r\n'
                    kind = 'heading' if title[0] in '第제' else 'annex'
                    pts = split_points(a + title, lang, cc, False)
                    self.assertEqual(pts, ((len(a.encode()), kind),))
                    self.assertEqual(b''.join((a+title).encode()[s:e] for s,e,_ in partition(a+title,pts)), (a+title).encode())

    def test_series(self):
        for cc, a, b, c in [
            ('l:jp-imabari', '施行する。\n', '別表第1(第9条関係)\n施設名\n', '別表第2―1(第3条関係)\n級別定数'),
            ('KR', '시행한다.\n','[별지 제1호서식] 근무상황부\n', '[별지 제2호서식] 근무상황카드'),
        ]:
            self.assertEqual(split_points(a+b+c, '', cc, host='paragraph'),
                             ((len(a.encode()),'annex'), (len((a+b).encode()),'annex')))

    def test_not_titles(self):
        for cc, body, tails in [
            ('JP','施行する。', ('別表第２（第３条関係）を参照。', '附則による。', '別表\nのとおりとする。',
                           '第ニ章 の規定による。', '附則（改正する。）','第二章 から適用する',
                           '別表第３を次のように改める。\n別表第３（第３条関係）', '「末尾。\n附則\n」')),
            ('CN','施行。', ('第二章 的规定执行。', '附件一\n所列内容。', '附件：见原文', '第二章 总则\n第三条 施行。',
                         '修改为：\n第二章 总则', '“公布。\n附件一\n”')),
            ('KR','시행한다.', ('[별지 제1호서식] 에 따른다.', '별표 1에 따른', '부 칙에 따른다.',
                          '별표 1\n에 따른다.', '제2장 에 따라', '다음과 같이 개정한다.\n[별지 제1호서식]',
                          '「시행한다.\n부칙\n」')),
        ]:
            for tail in tails:
                with self.subTest(t=tail):
                    self.assertFalse(split_points(body+'\n'+tail, '', cc, True))
        self.assertFalse(split_points('別表を\n別表第２（第３条関係）','ja','JP'))
