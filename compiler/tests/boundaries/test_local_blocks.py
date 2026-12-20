import unittest

from compiler.frontends.common.boundaries import resplit_unlabelled as split


class LocalBlocks(unittest.TestCase):
    def expect(self, cc, lang, *blocks):
        text = '\r\n\r\n'.join(t for k, t in blocks)
        for hint in (lang, ''):
            raw = text.encode()
            with self.subTest(cc=cc, hint=hint):
                spans = split(text, hint, cc)
                self.assertEqual([(k, raw[s:e].decode().rstrip()) for s, e, k in spans], list(blocks))
                self.assertEqual(b''.join(raw[s:e] for s, e, k in spans), raw)

    def test_caption(self):
        self.expect('TR', 'tr', ('heading', 'Kapsam'), ('provision', 'MADDE 2 – (1) Bu Yönetmelik bütün alanları kapsar.'))
        self.expect('TR', 'tr', ('heading', '125 SAYILI GENELGE\nUSUL VE ESASLAR'),
                    ('provision', 'Amaç\nMADDE 1- Bu Genelge oy verme işlemlerini içerir.'),
                    ('provision', 'Kapsam\nMADDE 2- Seçmen aşağıdaki şekillerde oy verir.'))
        self.expect('CR', 'es', ('heading', 'REFORMAS DE LA LEY\nDE EJECUCION\n1995, No. 7500'),
                    ('provision', 'ARTICULO 1.- Reformas\nSe reforman los artículos 2 y 3.'))
        self.expect('KG', 'ru', ('division', 'Глава 3. Судно'),
                    ('provision', '# Статья 14. Идентификация судна\n1. Каждое судно имеет номер.'))
        self.expect('HU', 'hu', ('heading', '## Általános rendelkezések'),
                    ('provision', '1.\u2005§ (1)[^1] E rendelet hatálya az állam területére terjed ki.'))
        self.expect('TH', 'th', ('heading', '## บทเฉพาะกาล'), ('provision', 'มาตรา ๔๒ ภายในสามสิบวันนับแต่วันที่พระราชบัญญัตินี้ใช้บังคับ'))
        self.expect('RS', 'sr', ('heading', 'I. ОСНОВНЕ ОДРЕДБЕ\nПредмет уређивања'),
                    ('provision', '# Члан 1.\nОвим правилником се уређују пословне књиге.'))

    def test_sequenced(self):
        self.expect('RO', 'ro', ('heading', '# Text'), ('provision', 'Articolul 1\nPrezenta metodologie se aplică.'),
                    ('division', 'Capitolul II\nOrganizarea'), ('provision', 'Articolul 2\nSe aplică următoarele reguli.'))
        self.expect('RO', 'ro', ('division', 'Capitolul 1   Introducere\n+'),
                    ('provision', 'Articolul 1    Definiţii În sensul prezentei legi.\n+'),
                    ('provision', 'Articolul 2    Domeniul de aplicare al legii.'))
        self.expect('VN', 'vi', ('division', 'Chương I\nQUY ĐỊNH CHUNG'),
                    ('provision', 'Điều 1. Phạm vi điều chỉnh\nLuật này quy định về thuế.'))
        self.expect('BG', 'bg', ('provision', 'ПРАВИЛНИК\nЧл. 1. Разпоредба.\nЧл. 2. Разпоредба.\nПредседател на Народното събрание:'),
                    ('annex', 'Приложение към правилника\nОбщи правила\nЧл. 1. Приложение.'))

    def test_partial_insert(self):
        for cc, text in [
            ('CR', 'Véase el\nARTICULO 1.- Reformas\nSe reforman los artículos 2 y 3.'),
            ('TR', 'Aşağıdaki şekilde değiştirilmiştir:\nMADDE 1- (1) Bu Kanun uygulanır.'),
            ('TR', 'İçindekiler\nMADDE 1- Amaç\nMADDE 2- Kapsam'),
            ('TR', 'Bkz.\nMADDE 1- (1) Bu Kanun uygulanır.'),
            ('TR', 'Amaç\nMADDE 1 gereğince bu işlem yapılır.'),
            ('HU', 'A rendelet\n1. § (1) bekezdése szerint.'),
            ('TH', 'ดู\nมาตรา ๔๒ ในพระราชบัญญัติ'),
            ('RS', 'Према\nЧлан 1. и 2. овог правилника.'),
            ('BG', '§ 2. В чл. 1 се правят промени:\nЧл. 30е. Разпоредба.\nПриложение към закона'),
            ('KG', '«Глава 3. Судно\n# Статья 14. Идентификация судна\n1. Каждое судно.»'),
            ('RO', '# ARTICOL UNIC\nSe modifică:\nArticolul 1\nText.\nArticolul 2\nText.'),
            ('RO', '# Text\nArticolul 1\nText.\nArticolul 5\nText.'),
            ('VN', 'Theo quy định tại\nĐiều 1. của văn bản này.')]:
            with self.subTest(cc=cc):
                self.assertFalse(split(text, '', cc))
