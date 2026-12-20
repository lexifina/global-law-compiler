"""Additional shared-table hits. Detector positives are not sufficient to cut."""
import unittest

from compiler.frontends.common.boundaries import split_points, partition


class V3(unittest.TestCase):
    def check(self, parts, lang, cc, host='provision', last=True):
        text = ''.join(s for _, s in parts)
        points = split_points(text, lang, cc, last, host=host)
        raw = text.encode()
        self.assertEqual([(k, raw[a:b].decode()) for a, b, k in partition(text, points, host)], parts)

    def test_datelines(self):
        for lang, cc, tail in [
            ('de', 'DE', 'Unterzeichnet am 10. März 2025.'),
            ('de', 'DE', 'Geschehen zu Berlin am 10. März 2025.'),
            ('es', 'CR', 'San José, 1 de enero de 2021.'),
            ('pt', 'MO', 'Aprovado em 15 de Maio de 2023.\n\nPublique-se.'),
            ('pt', 'PT', 'Visto e aprovado em Conselho de Ministros de 10 de março de 2020.'),
            ('uk', 'UA', 'Голова Верховної Ради України\nА. Б.'),
            ('it', 'IT', 'Ordiniamo che il presente decreto, munito del sigillo dello Stato, sia inserito.'),
            ('en', 'IE', 'Given under my Seal this 23rd day of June 2025.')]:
            with self.subTest(tail=tail):
                self.check([('provision', 'Fin.\n'), ('signature', tail)], lang, cc)
                for pre in ('Fin,\n', '«Fin.\n'):
                    self.check([('provision', pre+tail.split('\n\n')[0])], lang, cc)
                self.check([('provision', 'Fin.\n'+tail)], lang, cc, last=False)

    def test_continuations(self):
        for lang, cc, tail in [
            ('es', 'CR', 'San José, 1 de enero de 2021 será la fecha de inicio.'),
            ('es', 'CR', 'San José, 1 de enero de 2021\nserá la fecha de inicio.'),
            ('pt', 'PT', 'Aprovado em 12 de março de 2020 pelo órgão competente.'),
            ('pt', 'PT', 'Assinada em conformidade com a lei.'),
            ('de', 'DE', 'Unterzeichnet am 10. März 2025 ist der Vertrag wirksam.'),
            ('de', 'DE', 'Unterzeichnet am Ende des Jahres 2025.'),
            ('uk', 'UA', 'Голова Верховної Ради України призначає посадових осіб.'),
            ('it', 'IT', 'Ordiniamo che il presente articolo sia abrogato.'),
            ('en', 'IE', 'Given under my Seal means authorized.')]:
            with self.subTest(tail=tail):
                self.check([('provision', 'Fin.\n'+tail)], lang, cc)

    def test_subscription_block(self):
        for entry, ok in [('Ab Cd - Ef da Gh.', True), ('Ab Cd - ef da gh.', False)]:
            tail = 'Promulgado em 28 de Março de 1969.\nPublique-se.'
            start = 'Art. 3.º Em vigor.\n'
            self.check([('provision', start + ('' if ok else entry+'\n')),
                        ('signature', (entry+'\n' if ok else '')+tail)], 'pt', 'PT')

    def test_attachment(self):
        a = '1. melléklet\na 230/2007. (VIII. 31.) Korm. rendelethez\n1. Az R1.'
        b = '2. melléklet\na 230/2007. (VIII. 31.) Korm. rendelethez\n2. Az R2.'
        pre = 'Hatályos.\nA. B. s. k.,\nminiszterelnök\n\n'
        self.check([('provision', pre), ('annex', a+'\n'), ('annex', b)], 'hu', 'HU')
        self.check([('provision', 'Fogadta el.\n'), ('annex', 'Melléklet\naz 56/2005. (VI. 10.) OGY határozathoz\nA Magyar')], 'hu', 'HU')
        for s in ('1. melléklet LXXII. Egészségbiztosítási Alap', '1. melléklet\na 230/2007. évi törvény szerint'):
            self.check([('provision', 'A Kvtv.\n'+s)], 'hu', 'HU')
        self.check([('provision', '«'+pre+a+'»')], 'hu', 'HU')
        self.check([('provision', 'Kraj.\n'), ('annex', 'PRILOG I\nPOPIS')], 'hr', 'HR')
        self.check([('provision', 'Kraj.\nPrilog I propisuje uvjete.')], 'hr', 'HR')

    def test_court(self):
        t = 'Sur les troubles allégués et les responsabilités : '
        b = 'En application de la loi.'
        self.check([('judgment_note', 'Prévaloir.\n'), ('heading', t), ('note', b)], 'fr', 'FR', 'judgment_note')
        d = 'Sur la demande de dommages et intérêts pour nullité de sanction disciplinaire,'
        self.check([('judgment', 'Soit 41,01 €,\n'), ('heading', d)], 'fr', 'FR', 'judgment')
        for s in ('Prévaloir.\n'+t+'il est jugé.', 'Prévaloir.\n'+d, 'Soit 41,01 €,\n'+d+'\nla cour statue.',
                  '«Soit 41,01 €,\n'+d, 'Prévaloir.\nAUX MOTIFS QUE\nla cour statue.'):
            self.check([('judgment', s)], 'fr', 'FR', 'judgment')
        for lang, cc, title in [('nl', 'NL', 'ONTSTAAN EN LOOP VAN HET GEDING'),
                                ('fr', 'FR', 'MOYENS ANNEXES au présent arrêt'), ('en', 'QA', 'Judgment')]:
            self.check([('judgment', 'Fin.\n'), ('heading', title+'\n'), ('paragraph', 'A.')], lang, cc, 'judgment')
            self.check([('judgment', 'Fin.\n'+title+' is not required.')], lang, cc, 'judgment')
