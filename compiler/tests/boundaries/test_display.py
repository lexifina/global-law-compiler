"""Whole-display recoveries; never turn a citation into its own node."""
import unittest

from compiler.frontends.common.boundaries import resplit_unlabelled, split_points


class Displays(unittest.TestCase):
    def check(self, cc, t, kinds):
        actual = resplit_unlabelled(t, '', cc)
        self.assertEqual([k for _, _, k in actual], kinds)
        raw = t.encode()
        self.assertEqual(''.join(raw[x:y].decode() for x, y, _ in actual), t)
        for bad in ('«\n'+t+'\n»', 'Contents\n'+t, 'See\n'+t, 'Amended to read:\n'+t):
            with self.subTest(bad=bad[:32]):
                self.assertFalse(resplit_unlabelled(bad, '', cc))

    def test_sparse(self):
        for cc, head, title, cap in [
                ('BR', 'DECRETO N. 12\n', 'TITULO', 'PRIMEIRO UNIFORME'),
                ('IN', '', 'CHAPTER', 'PRELIMINARY'),
                ('EC', 'ORDENANZA GENERAL\nDE LA ADMINISTRACIÓN\nexpide la siguiente:\n'
                       'ORDENANZA GENERAL\nDE LA ADMINISTRACIÓN\n', 'SECCIÓN', 'NORMAS GENERALES')]:
            with self.subTest(cc=cc):
                body = ''.join(f'{title} {i}\n{cap}\n'+('1. One paragraph.\n'*10) for i in ('I', 'II', 'III'))
                prefix = ['preamble'] if head else []
                self.check(cc, head+body, prefix+['division']*3)
                self.assertFalse(resplit_unlabelled(head+body.replace('1. One paragraph.\n', ''), '', cc))

    def test_attachments(self):
        for cc, tail in [('IN', 'THE SCHEDULE\n[See section 3(k) and section 4]\nTable'),
                         ('GB', 'SCHEDULE\nTHE FOLLOWING ARE DESIGNATED PLACES:-\nAREA\n1. Main Street'),
                         ('MS', 'SCHEDULE\n(Section 54)\nFORMS\nFORM 1'),
                         ('RU', 'Приложение\nк постановлению\nоргана\nот 1 мая\n## Глава 1. Паспорт'),
                         ('RU', 'Приложение\nПриложение №2\nк решению Собрания\nот 25.12.2025'),
                         ('RU', 'Приложение\nУТВЕРЖДЁН\nпостановлением Администрации\nот 15.02.2026')]:
            with self.subTest(tail=tail[:28]):
                start = '5. Контроль за исполнением.\nГлава округа\n' if cc == 'RU' else '42. Transitional provisions.— The rule continues.\n'
                self.check(cc, start+tail, ['provision', 'annex'])
                self.assertEqual(split_points(start+tail, '', cc, True), ((len(start.encode()), 'annex'),))
                for bad in ('See\n', '«\n', 'Substitute:\n'):
                    self.assertFalse(split_points(start+bad+tail, '', cc, True))

    def test_orders(self):
        self.check('PH', 'MALACAÑAN PALACEMANILA\nWHEREAS, there is need;\nNOW, THEREFORE, I, '
                   'President of the Philippines, by virtue of the powers vested in me by law, do hereby declare a day.',
                   ['preamble', 'enacting_words'])
        self.check('CA', 'WHEREAS the need exists;\nNOW THEREFORE The Council of the City\nENACTS AS FOLLOWS:\n'
                   '## Section 1\n1. THAT the agreement be executed.', ['preamble', 'enacting_words', 'provision'])
        self.check('BR', 'O PREFEITO MUNICIPAL\nDECRETA:\n## Art.\n1\nArt.\n1º O presente decreto dispõe sobre a matéria.',
                   ['preamble', 'enacting_words', 'provision'])

    def test_wrappers(self):
        self.check('FR', '## Article\nLes tarifs sont approuvés.\n## Annexe\n### Article\nANNEXE\nTARIFS',
                   ['provision', 'annex'])
        self.check('FR', '# Article LEGIARTI000054974707\nANNEXES\nANNEXE I\nTABLEAU\n1. Liste',
                   ['heading', 'annex'])
        self.assertFalse(resplit_unlabelled('## Article\nAnnexe I de cet accord.\nDes tarifs.', 'fr', 'FR'))
        self.check('CN', '某省人民政府令\n第一章　总则\n## 第一条\n第一条　为加强管理。\n## 第二条\n第二条　在本省行政区域内。',
                   ['preamble', 'division', 'provision', 'provision'])
        self.check('JP', '条 例\n改める。\n附    則\n（施行期日）\n第１条  この条例は公布の日から施行する。\n'
                   '（経過措置）\n第２条  この条例は公布の日から施行する。', ['provision', 'provision', 'provision'])

    def test_register(self):
        self.check('US', "[Federal Register Volume 64]\nThe ``agency'' acts.\nPART 20--[AMENDED]\n"
                   '1. The authority citation for 39 CFR part 20 continues:', ['preamble', 'division'])
        self.check('US', 'DEPARTMENT OF AGRICULTURE\nTomatoes.\n## PART 966—TOMATOES GROWN IN FLORIDA\n'
                   'Accordingly, the interim rule is adopted.', ['preamble', 'division'])
        self.check('US', '..Number\n123\n..Body\nThe Mayor and Common Council of the City ordain:\n'
                   'Part 1. Section 101 of the Code is amended.\nPart 2. Section 102 of the Code is amended.',
                   ['preamble', 'provision', 'provision'])
        self.check('US', '## Order\nBy the authority vested in me, I hereby order:\nSection 1 . Amendment.',
                   ['preamble', 'provision'])
        for t in ['Subpart A--Terms\nSubpart C--Items\n1. General',
                  '[Federal Register Volume 60]\nSection 109 directs the agency.\nDuties.',
                  '[Federal Register Volume 60]\n``Amend:\nPART 20--[AMENDED]\n1. The authority citation for X.\'\'']:
            self.assertFalse(resplit_unlabelled(t, 'en', 'US'))

    def test_bulletin(self):
        self.check('DE', '<!-- Seite 1 -->\nBundesgesetzblatt\nTeil II\nNr. 38, ausgegeben am 20. Dezember 1984\n'
                   'Tag Inhalt Seite\n12. Gesetz zu dem Abkommen', ['furniture', 'heading'])
        self.check('DE', 'Bundesgesetzblatt\nTeil I\n2023\nAusgegeben zu Bonn am 30. Januar 2023\nNr. 27\n'
                   'Bekanntmachung\nVom 20. Januar 2023', ['furniture', 'heading'])
        self.assertFalse(resplit_unlabelled('§ 15\nÜberwachung\nAbschnitt 3\nDer Steuerpflichtige muss zahlen.', 'de', 'DE'))

    def test_context(self):
        self.check('MX', '(REFORMADO, P.O. 5 DE JULIO DE 2008)\nArt. 38. El representante del Estado entrará en funciones.',
                   ['note', 'provision'])
        self.check('MX', '(ADICIONADO, P.O. 24 DE DICIEMBRE DE 2022)\nArticulo 57-10. Por la autorización se pagará.',
                   ['note', 'provision'])
        self.check('MX', '(REFORMADO, P.O. 27 DE DICIEMBRE DE 2017)\nCAPÍTULO III\nDE LAS FACULTADES\n(REFORMADO, P.O. 27 DE DICIEMBRE DE 2017)',
                   ['note', 'division'])
        self.check('US', '(100 ILCS 45/5) (from Ch. 19, par. 37.15)\nSec. 5.\n(Repealed).',
                   ['heading', 'provision'])
        self.check('TR', 'Tanımlar\nMADDE 4 – (1) Bu Yönetmelikte geçen:\na) Bakanlık: İlgili bakanlığı,',
                   ['heading', 'provision'])
        self.check('TH', '*พระราชกฤษฎีกาตัวอย่าง พ.ศ. ๒๕๔๕[^1]\nมาตรา ๒ พระราชกฤษฎีกาฉบับนี้ให้ใช้บังคับ\n'
                   'มาตรา ๕๖ ในพระราชบัญญัติให้แก้ไขคำว่า “ตัวอย่าง”\n[^1]: ราชกิจจานุเบกษา เล่ม ๑๑๙',
                   ['heading', 'provision', 'provision', 'note'])
        self.check('KR', '제 1조(시행일)\n이 조례는 오늘부터 시행한다.\n제 3조(다른 조례의 개정)\n<81> 다른 조례를 개정한다.',
                   ['provision', 'provision'])
        self.check('CR', 'Transitorios:\nArtículo 1°-La cédula a que se refiere la presente ley no se exigirá.',
                   ['heading', 'provision'])
        self.check('YE', 'مادة (14) : لا يجوز ذلك.\nالباب الرابع\nفي الرقابة والتفتيش', ['provision', 'division'])
        self.check('DE', 'Vom 15. März 2023\nAuf Grund\n- des § 6\nverordnet das Ministerium für Verkehr:\n'
                   'Abschnitt 1 Anerkennung von Vereinen', ['preamble', 'division'])
        self.check('ID', '# Lampiran\nLAMPIRAN PERATURAN DAERAH I\nTENTANG\nPEMBANGUNAN\n'
                   'LAMPIRAN PERATURAN DAERAH II\nTENTANG\nPROGRAM', ['annex', 'annex'])
        self.check('IM', '4 Amendment\nSome words\nArticle 4\nParking Places\nOrder 2024\nPage 2 SD No.2024/0164 c\nmore.\n'
                   'Parking Places\nOrder 2024 Explanatory Note\nc SD No.2024/0164 Page 3',
                   ['provision', 'furniture', 'provision', 'furniture'])

    def test_prefix_negatives(self):
        for cc, text in [
                ('MX', '(REFORMADO, P.O. 5 DE JULIO DE 2008)\nArt. 38 de la Ley del Estado'),
                ('TR', 'Tanımlar\nMADDE 4 – (1) Bu Yönetmelikte geçen:'),
                ('IM', '4 Amendment\nArticle 4\nSee also page 3.'),
                ('US', '(100 ILCS 45/5) (from Ch. 19, par. 37.15)\nSec. 7.\n(Repealed).'),
                ('YE', 'مادة (14) : انظر\nالباب الرابع\nمن هذا القانون'),
                ('KR', '제 1조(시행일)\n다음과 같이 개정한다.\n제 3조(다른 조례의 개정)\n<81> 다른 조례를 개정한다.'),
                ('DE', 'Vom 15. März 2023\nAuf Grund\n- des § 6\nwird ersetzt durch:\nAbschnitt 1 Verkehr'),
                ('CR', 'Transitorios:\nArtículo 1° de la Ley vigente es de aplicación.'),
                ('ID', '# Lampiran\nLAMPIRAN PERATURAN DAERAH I\nTENTANG\nPEMBANGUNAN')]:
            with self.subTest(cc=cc):
                self.assertFalse(resplit_unlabelled(text, '', cc))

    def test_numbered_caption(self):
        start = '## 6. Záró rendelkezések\n'
        for line in ('20.\u2005§ Ez a rendelet a kihirdetését követő napon lép hatályba.',
                     '7.\u2005§ (1)[^5] A szabályok itt olvashatók.'):
            self.assertEqual(split_points(start+line, 'hu', 'HU'), ((len(start.encode()), 'provision'),))
        for line in ('20. § (1) bekezdése', '7. §-ának helyébe a következő rendelkezés lép:',
                     '5. § Ez a rendelet a kihirdetését követő napon lép hatályba.'):
            self.assertFalse(split_points(start+line, 'hu', 'HU'))
        self.check('US', '(615 ILCS 45/9) (from Ch. 19, par. 37.19)\nSec. 9.\n(a) The Department acts.',
                   ['heading', 'provision'])
        self.check('BG', 'ПРАВИЛНИК\nЧл. 1. Тест.\n§ 1. Правилникът влиза в сила.\n'
                   'Правилникът е приет от 50-ото Народно събрание.\nПредседател на Народното събрание:\n'
                   'Подпис\nПриложение\nЧл. 1. Първа разпоредба.', ['provision', 'signature', 'annex'])

    def test_authority_before_attachment(self):
        for role in ('Руководитель\nИсполнительного комитета         А.Б. Пример',
                     'Председатель Собрания депутатов\nпоселка         А.Б.Пример',
                     'Глава округа\nмуниципального округа\nА.Б. Пример'):
            paragraph = '## 3. Контроль за исполнением постановления.\n'
            self.assertEqual(split_points(paragraph+role, 'ru', 'RU', True),
                             ((len(paragraph.encode()), 'signature'),))
            self.assertFalse(split_points(paragraph+role, 'ru', 'RU'))
            self.assertFalse(split_points('«'+paragraph+role+'»', 'ru', 'RU', True))
            self.check('RU', paragraph+role+'\nПриложение\nк постановлению\nоргана',
                       ['provision', 'signature', 'annex'])
        self.assertFalse(split_points(paragraph+'Руководитель\nИсполнительного комитета решает.', 'ru', 'RU', True))

    def test_nested_layout(self):
        prefix = 'ORDENANZA GENERAL\nNUEVAS NORMAS\n'
        item = 'Parágrafo I\nESTRUCTURA\nPágina 3 de 12\nArt. Innumerado (1).- Aplicación.\n'
        body = ''.join(f'SECCIÓN {i}\nGENERAL\n'+item+'texto.\n'*4 for i in ('I', 'II', 'III'))
        self.check('EC', prefix+'expide la siguiente:\n'+prefix+body, ['preamble']+['division']*6)
        body = ''.join(f'TITLE\n{i}.    '+('In these Bye-Laws:-' if i == 1 else 'The rules apply.')+'\n'
                       for i in range(1, 6))
        self.check('GB', 'COUNCIL\nDISTRICT COUNCIL\nRules.\n'+body+
                   '2\nDISTRICT COUNCIL\nSCHEDULE\nTHE FOLLOWING ARE DESIGNATED PLACES:-\nAREA',
                   ['preamble']+['provision']*5+['furniture', 'annex'])
