"""Verifiers’ boundary shapes; signing parties and addresses omitted."""
import unittest

from compiler.frontends.common.boundaries import split_points, partition


# B1.3 repo-prov, land-act, land-prov-2, P9; paired controls below.
CLOSING = {
    "fr": ("Donné à Bruxelles, le 20 juin 2000.", "Fait à la demande du titulaire."),
    "es": ("Dado en la Presidencia de la República.—San José, a los seis días.",
           "Comuníquese a la Secretaría General."),
    "pt": ("Palácio do Governo, 3 de abril de 2001.", "Palácio do Governo é a sede."),
    "de": ("Berlin, den 3. Mai 2010", "Berlin, den Antrag zu prüfen."),
    "nl": ("Gegeven te Brussel, 19 mei 1992.", "Gegeven toestemming is geldig."),
    "en": ("GIVEN under the Official Seal of the Minister.", "Dated at __________"),
    "it": ("Visto, il Guardasigilli:", "IL PRESIDENTE DELLA REPUBBLICA\nPROMULGA:"),
    "hu": ("Budapest, 1999. április 8.", "Budapest, 1999. évi törvény"),
}
ANNEX = {
    "fr": ("Annexe II", "Annexe II du décret"),
    "es": ("ANEXO ÚNICO", "Anexo II del reglamento"),
    "pt": ("Anexo I", "Anexo I do tratado"),
    "de": ("Anlage 1", "Anlage 1 der Verordnung"),
    "nl": ("Bijlage A", "Bijlage A van toepassing"),
    "en": ("SCHEDULE 1", "Schedule 1 to this Act"),
    "cs": ("Příloha č. 1", "Příloha č. 1 k zákonu"),
    "it": ("Allegato 1", "Allegato 1 della legge"),
}


class Tests(unittest.TestCase):
    def check_pair(self, lang, tail, negative, cls):
        pre = "§ 3. Entrée en vigueur.\r\n\r\n"
        text = pre + "   " + tail
        points = split_points(text, lang, "", True)
        self.assertEqual(points, ((len(pre.encode()), cls),))
        parts = partition(text, points)
        self.assertEqual(b"".join(text.encode()[a:b] for a, b, _ in parts), text.encode())
        for bad in [pre + negative, pre + "«\nTexte.\n" + tail + "\n»",
                    "Text as follows:\n" + tail, "See also\n" + tail,
                    "Text. See " + tail, "Article 2.\n" + tail]:
            self.assertFalse(split_points(bad, lang, "", True), bad)

    def test_signatures(self):
        for lang, (yes, no) in CLOSING.items():
            with self.subTest(lang=lang):
                self.check_pair(lang, yes, no, "signature")
                self.assertFalse(split_points("Text.\n" + yes, lang, "", False))

    def test_annexes(self):
        for lang, (yes, no) in ANNEX.items():
            with self.subTest(lang=lang):
                self.check_pair(lang, yes + "\nTARIFS", no, "annex")

    def test_guard(self):
        for text in ("Applies as of\n1 May 1998.", "Text.\nDated this day each year.",
                     "Article 2.\nComuníquese y publíquese en el Registro Oficial.",
                     "Text.\nAnnex I.\nshall apply.", "Text.\nFait à ,le .",
                     "Article 2.\nLe Président de la République,\nSur le rapport du ministre"):
            self.assertFalse(split_points(text, "", "", True), text)
        self.assertFalse(split_points("Text.\nAnnex A\nForm", "de", "DE", True))

    def test_bytes(self):
        s = "É.\n\nFait à Paris, le 3 mars 2020.\nANNEXE\nTable."
        self.assertEqual(split_points(s, "fr-Latn", "FR", True),
                         ((5, "signature"), (s.encode().index(b"ANNEXE"), "annex")))
        for p in [((1, "a"),), ((0, "b"),), ((2, "a"), (2, "b")), ((500, "a"),)]:
            with self.assertRaises(ValueError):
                partition(s, p)

    def test_signed(self):
        for sep in [' ', '\n\n', '\r\n']:
            pre = 'Donné à Bruxelles, le 20 juin 2000.\n\nPar le Roi, le Ministre.' + sep
            for t in ['Annexe Commission paritaire des entreprises ' * 10,
                      'Annexe/Bijlage : Allocation de base/Basisallocatie',
                      'ANNEXE 1. Tarifs pour usages domestiques',
                      'Annexe à l’arrêté royal du 1er janvier 2000',
                      'Annexes Pour la consultation du tableau', 'ANNEXES * Formule C/1',
                      'Annexe à la convention collective de travail', 'Annexe - Fonds',
                      'Annexe « Annexe IV Lignes', 'Annexe à la décision du Conseil',
                      'Annexe Arrêté du Gouvernement',
                      'Annexe. Masters complémentaires', 'Bijlage Model']:
                self.assertEqual(split_points(pre+t, country='n:be', host='signature'),
                                 ((len(pre.encode()), 'annex'),), t)
            for t in ['Le Ministre chargé de l’application de l’Annexe 2.',
                      'La circulaire se réfère à l’Annexe II.', 'Annexe II du décret.',
                      'Annexes de la loi.', 'Annexe - voir page 3.', 'Annexes 2 et 3.',
                      'Annexe applicable.', '« Annexe Modèle »', 'Voir Annexe III.']:
                self.assertFalse(split_points(pre+t, country='BE', host='signature'), t)

    def test_divisions(self):
        for lang, head, no in [('en', 'Section A\nAnnual reporting', 'Section A applies'),
                               ('fr', 'CHAPITRE II\nTarifs', 'Section 1.4'),
                               ('de', 'Abschnitt 2\nVerfahren', 'Abschnitt 2 der Satzung'),
                               ('nl', 'Hoofdstuk IV\nTarieven', 'Hoofdstuk IV is van toepassing'),
                               ('es', 'CAPÍTULO II\nTARIFAS', 'CAPÍTULO II del reglamento'),
                               ('pt', 'CAPÍTULO II — TARIFAS', 'CAPÍTULO II do regulamento')]:
            self.assertEqual(split_points('Rule.\n'+head, lang), ((6, 'heading'),), head)
            for pre, text in [('Rule.\n', no), ('See\n', head), ('Rule.\n«\nRule.\n', head),
                              ('Replace as follows:\nText.\n', head), ('Rule.\n', head+' shall apply.')]:
                self.assertFalse(split_points(pre+text, lang), text)

    def test_terminal(self):
        for lang, yes, no in [('cs', 'starosta\nmístostarosta', 'starosta obce je povinen'),
                              ('fr', 'Fait a Paris, le 2 mai 2010.', 'Fait a la demande de 2 membres.'),
                              ('hu', 'ZÁRADÉK', 'ZÁRADÉK nélkül'),
                              ('pt', 'Palacio do Governo, 3 de abril de 2001.', 'Palacio do centro.')]:
            self.check_pair(lang, yes, no, 'signature')

    def test_seal(self):
        for t in ['This is\nGIVEN under clause 12.\nAusgefertigt ist das Papier.',
                  'It binds.\nMinister of Housing', 'Act.\nGIVEN under clause 12.',
                  'A rule.\nDated at intervals of 10 days.']:
            self.assertFalse(split_points(t, last=True), t)

    def test_annex_list(self):
        for x in ['Lampiran', 'ANEXO']:
            self.assertFalse(split_points(f'Rule.\n{x} I : Name.\n{x} II : Name\nDetails.'))

    def test_next_article(self):
        for lang, one, two in [('fr', 'Article 1er : Oui.', 'Article 2 : Non.'),
                               ('en', 'Article 1. Force.', 'Article 2. Scope.'),
                               ('de', '§ 1\nInkrafttreten.', '§ 2\nGebühren.'),
                               ('es', 'Artículo 1. Inicio.', 'Artículo 2. Final.'),
                               ('pt', 'Artigo 1.º Início.', 'Artigo 2.º Âmbito.'),
                               ('nl', 'Artikel 1\nTekst.', 'Artikel 2\nTarief.')]:
            self.assertEqual(split_points(one+'\n'+two, lang),
                             ((len(one.encode())+1, 'provision'),), lang)
            for t in [one+'\n'+two.replace('2', '3'), one+'\nSee\n'+two,
                      one+'\n«\nText.\n'+two+'\n»', one+'\n'+two.split('2')[0]+'2.1 applies.',
                      one+'\nAs follows:\nText.\n'+two, 'Til next.\n'+two]:
                self.assertFalse(split_points(t, lang), t)

    def test_judgments(self):
        for num in ['1er', 'ler']:
            t = f'Attendu ;\nArticle {num} : La requête est rejetée.\nArticle 2 : La présente décision sera notifiée.'
            self.assertEqual(split_points(t, 'fr', 'FR', host='judgment'),
                             ((10, 'provision'), (t.encode().index(b'Article 2'), 'provision')))
        for lang, title in [('de', 'G r ü n d e :'), ('fr', 'PAR CES MOTIFS'),
                            ('pl', 'UZASADNIENIE'), ('en', 'Judgment'), ('nl', 'Beslissing')]:
            self.assertEqual(split_points('Text.\n'+title+'\nIntroduction', lang, host='judgment'),
                             ((6, 'heading'), (7+len(title.encode()), 'paragraph')))
            for bad in [title+' under section 2.', title+'n', '«\nText.\n'+title+'\n»']:
                self.assertFalse(split_points('Text.\n'+bad, lang, host='judgment'), bad)
        for bad in ['Gründe für die Entscheidung', 'Gründen', 'Article 1er : Titre.',
                    'Article 2 : La requête est rejetée.\nArticle 3 : Objet.']:
            self.assertFalse(split_points('Text.\n'+bad, host='judgment'), bad)

    def test_signers(self):
        for end in ['Publique-se. Intimem-se.', 'Publique-se e intime-se.', 'Publique-se.\nIntimem-se.']:
            self.assertEqual(split_points('Indefiro.\n'+end, 'pt', 'BR', True, host='judgment'),
                             ((10, 'signature'),))
            self.assertFalse(split_points('Indefiro.\n'+end, 'pt', 'BR', False, host='judgment'))
        self.assertFalse(split_points('3. Noteikumi.\nMinistru prezidents\nnosaka kārtību.', 'lv', 'LV', True))

    def test_furniture(self):
        for lang, page in [('fr', 'Page 2 / 5'), ('en', 'Page 2 of 5'), ('es', 'Página 2 de 5'),
                           ('pt', 'Página 2 de 5'), ('de', 'Seite 2 von 5')]:
            self.assertEqual(split_points('Rule\n'+page+'\ncontinues.', lang),
                             ((5, 'furniture'), (6+len(page.encode()), 'provision')))
            for p in ['Page 2', 'Page 2 of this Act', '2 / 5', '2', '«\n'+page+'\n»']:
                self.assertFalse(split_points('Rule\n'+p+'\ncontinues.', lang))
        h = 'PUBLIC GAZETTE'
        t = h+'\nFirst\f'+h+'\nSecond\f'+h+'\nThird'
        self.assertEqual([p.kind for p in split_points(t)], ['furniture', 'provision'] * 2)

    def test_terminal_regressions(self):
        for t, lang in [('Президент України ПІДПИС\nм. Київ, 19 березня 1999 року N 528-XIV', 'uk'),
                        ('Publique-se.\nO Presidente.', 'pt'), ('Publique-se. O Presidente.', 'pt')]:
            self.assertEqual(split_points('Final.\n'+t, lang, last=True), ((7, 'signature'),))
            self.assertFalse(split_points('Final.\n'+t, lang))
        for t in ['Publique-se.', '\u200ePublique-se.\u200e Intimem-se.']:
            self.assertEqual(split_points('Nego.\n'+t, 'pt', 'BR', True, host='judgment'),
                             ((6, 'signature'),))
        for t in ['Publique-se.\nContinua.', 'Publique-se. Intimem-se.\nSegue.', 'Publique-se o texto.']:
            self.assertFalse(split_points('Nego.\n'+t, 'pt', 'BR', True, host='judgment'))

    def test_qa_heading(self):
        t = 'É refused. Judgment Introduction 2. The issue.'
        self.assertEqual(split_points(t, 'en', 'QA', host='judgment'), ((12, 'heading'), (34, 'paragraph')))
        for bad in [t.replace('2.', '2'), t.replace('The', 'the'), t.replace('refused.', 'refused'),
                    '“'+t+'”', t.replace('Introduction', 'in')]:
            self.assertFalse(split_points(bad, 'en', 'QA', host='judgment'))
        self.assertFalse(split_points(t, 'en', 'QA'))

    def test_be_publication(self):
        for end, title in [('Bruxelles le 13 juin 2014.\n\nA. XXX', 'Annexe Arrêté du Gouvernement'),
                           ('Les signataires : Pour les représentants :', 'Annexe à la décision du 6 septembre 2004'),
                           ('(Prière de reproduire.)', 'Annexes Pour la consultation du tableau, voir image'),
                           ('La Secrétaire, Mme A. XXX', "Annexe à l'arrêté ministériel")]:
            base = 'Texte.\n'+end+'\n\n'
            self.assertEqual(split_points(base+title, 'fr', 'BE'), ((len(base.encode()), 'annex'),))
            self.assertFalse(split_points('Un champ\n\n'+title, 'fr', 'BE'))
            self.assertFalse(split_points('«'+base+title+'»', 'fr', 'BE'))
            self.assertFalse(split_points(base+'Annexe à compléter.', 'fr', 'BE'))

    def test_subordinate_not_article(self):
        self.assertFalse(split_points('§ 1. Le droit est ouvert.\n§ 2. La loi commence.', 'fr', 'BE'))
        self.assertFalse(split_points('Article 2. Action.\nArticle 3.1 applies.', 'fr', 'FR'))
        self.assertFalse(split_points('Article 2. Action.\nArticle 3 of this Regulation.', 'en', 'EU'))
        self.assertFalse(split_points('제1조(시행일) 시행한다.\n제2조 및 제3조 생략', 'ko', 'KR'))

    def test_terminal_divisions(self):
        base = 'Article 7. Text.\n'
        tier = 'Chapter 2\nThe right of access\n'
        tail = 'Section A\nGeneral rules'
        p = split_points(base+tier+tail, 'en', 'EU')
        self.assertEqual(p, ((len(base), 'heading'), (len(base+tier), 'heading')))
        for wrong in [tail+' apply.', 'Section A of the treaty', 'Section A\nshall apply.', 'Article 4. Other']:
            self.assertFalse(split_points(base+tier+wrong, 'en', 'EU'))
        self.assertFalse(split_points(base+'“'+tier+tail+'”', 'en', 'EU'))

    def test_enacting(self):
        for host, end, kind in [('enacting_words', 'CAPÍTULO I\nOBJETO', 'heading'),
                                ('provision', 'ANEXO I\nLISTADO', 'annex')]:
            intro = 'DECRETA:\n'
            self.assertEqual(split_points(intro+end, 'es', 'AR', host=host), ((len(intro), kind),))
            for pre in ['Artículo 1:\n', '«DECRETA:\n', 'Se sustituye por lo siguiente:\nDECRETA:\n']:
                self.assertFalse(split_points(pre+end, 'es', 'AR', host=host))

    def test_dateline_lead_in(self):
        for lang, country, line, trailer in [
            ('cs','CZ','Ing. Aaaaa Bbbbb, MBA. v.r.', 'starosta'),
            ('cs','CZ','Aaaaa Bbbbb v. r.', 'místostarosta'),
            ('de','DE','Die verfassungsmäßigen Rechte des Bundesrates\nsind gewahrt.\nDas vorstehende Gesetz wird hiermit verkündet.', 'Bonn, den 13. Mai 1971'),
            ('de','DE','Das vorstehende Gesetz wird hiermit ausgefertigt.', 'Berlin, den 2. Juni 2001')]:
            prefix = '§ 5\nText.\n'
            p = split_points(prefix+line+'\n'+trailer, lang, country, True)
            self.assertEqual(p, ((len(prefix.encode()), 'signature'),))
            self.assertFalse(split_points(prefix+line, lang, country, True))
            self.assertFalse(split_points(prefix+line+'\n'+trailer, lang, country, False))
        self.assertEqual(split_points('Text.\nZákon obsahuje v. r.\nstarosta', 'cs', 'CZ', True),
                         ((len('Text.\nZákon obsahuje v. r.\n'.encode()), 'signature'),))

    def test_note_branches(self):
        def points(s):
            return split_points(s, 'fr', 'FR', host='judgment_note')
        a = 'Il formule les demandes suivantes dans leur dispositif :\n'
        b = '1) évaluer des biens immobiliers ;\n'
        c = '2) ALORS QUE le délai expire ;\n'
        d = '3) ALORS, en tout état de cause, il expire.'
        self.assertEqual(points(a+b), ((len(a.encode()), 'note'),))
        self.assertEqual(points(b+c+d), tuple((len(x.encode()),'note') for x in (b,b+c)))
        for wrong in (a+c, a+'1)\n', '«'+a+b+'»', b+d, 'conditions suivantes :\n'+b,
                      'Tel est le texte ;\n'+c, b+'2) Le bail est conclu.'):
            self.assertFalse(points(wrong))
        self.assertFalse(split_points(a+b, 'fr', 'FR', host='judgment'))

    def test_manual_review_controls(self):
        for cc, host, tail in [
            ('GM', 'provision', 'Schedule\n\n26.3. The Agency shall require'),
            ('BR', 'signature', 'Anexo\nPublicada na Assessoria Técnico-Legislativa, aos 24 de novembro.'),
            ('BR', 'provision', 'Anexo\nPublicado na Secretaria.'),
            ('BE', 'signature', 'Annexe FÖDERALER ÖFFENTLICHER DIENST MOBILITÄT UND TRANSPORTWESEN'),
            ('KY', 'provision', 'Section 13\nBail Law'),
            ('FR', 'provision', 'Fait le 1er mai 2000, le dépôt est valable.'),
            ('FR', 'provision', 'Fait à Paris, le 9 mai 2007, il est applicable.'),
            ('NL', 'provision', 'Gegeven te Amsterdam op 1 juni 1995 is het geldig.'),
            ('DE', 'provision', 'Berlin, den 1. Mai 2020 als Stichtag zu bestimmen.'),
        ]:
            with self.subTest(tail=tail):
                self.assertFalse(split_points('Texte.\n'+tail, '', cc, True, host=host))

    def test_czech_annex_run(self):
        prefix = 'Text.\nPodpis v.r. hejtman\n\n'
        first = '3\n\nPříloha číslo 1 nařízení Jihočeského kraje 11/2011\nSeznam bodů\n'
        second = '4\n\nPříloha číslo 2 nařízení Jihočeského kraje 11/2011\nZákres hranice'
        t = prefix + first + second
        self.assertEqual(split_points(t, 'cs', 'l:cz', True), tuple(
            (t.encode().index(s.encode()), k) for s, k in [('3\n', 'furniture'),
                ('Příloha číslo 1', 'annex'), ('4\n', 'furniture'), ('Příloha číslo 2', 'annex')]))
        for wrong in [prefix+first, '«'+t+'»', t.replace('4\n', '9\n'),
                      t.replace('číslo 2', 'číslo 5'), t.replace('11/2011', '10/2011', 1),
                      t.replace('Seznam', 'seznam'), t.replace('kraje', 'kraje, kterým')]:
            self.assertFalse(split_points(wrong, 'cs', 'CZ', True), wrong)

    def test_wrapped_day(self):
        for line in ['Fait au Lamentin, le 14 mars 2011.', 'Fait à Brazzaville, le 1er\naoût 2014',
                     "Donné à' la Maison Nationale, à Port-au-Prince, le 19 Septembre"]:
            self.assertEqual(split_points('Texte.\n'+line, 'fr', last=True), ((7, 'signature'),))
            self.assertFalse(split_points('Texte.\n'+line+' pour la demande.', 'fr', last=True))

    def test_dz_dual_calendar(self):
        lead = 'Texte.\nFait à Alger, le 8 Rajab 1435 '
        for word in ('correspondant','corrrespondant'):
            for end in (' au 8 mai 2014.', ' au 8 mai.', ' au 8 mai 2014 pour les actes.', ' au n° 2014.'):
                pts = split_points(lead + word + end, 'fr', 'DZ', True)
                self.assertEqual(pts, ((7, 'signature'),) if end == ' au 8 mai 2014.' else (), end)

    def test_note_series(self):
        a = 'La décision est nulle de plein droit ;\n'
        b = '1) ALORS QUE le délai expire ;\n'
        c = '2) ALORS QUE le moyen est irrecevable.'
        def notes(t):
            return split_points(t, 'fr', 'FR', host='judgment_note')
        self.assertEqual(notes(a+b+c), tuple((len(x.encode()), 'note') for x in (a,a+b)))
        for wrong in [a+b, '«'+a+b+c+'»', a+b+'3) ALORS QUE le texte.', a+b+'2) Délais.']:
            self.assertFalse(notes(wrong))

    def test_page_carry(self):
        from compiler.frontends.common.boundaries import is_page_carry
        for t in ['Pasal 3…\n PRESIDEN\n REPUBLIK INDONESIA\n - 3 -',
                  'Pasal 3 …', 'Pasal 3 . . .\n -5-', 'Pasal 3. . .\n - 10 -']:
            self.assertTrue(is_page_carry(t, 'Pasal 3', '2:id-state-secretariat'))
            self.assertFalse(split_points(t, 'id', 'ID'))
            for label in ('Pasal 4', 'Pasal 3A', 'Pasal 3 berlaku', ''):
                self.assertFalse(is_page_carry(t, label, 'ID'))
            self.assertFalse(is_page_carry(t, 'Pasal 3', 'MY'))
        for t in ['Pasal 3', '“Pasal 3 …”', 'Pasal 3…\nTeks', 'Pasal 3…\n5.',
                  'Pasal 3…\nPenjelasan', 'Pasal 3…\nPRESIDEN', 'Pasal 3 … syarat']:
            self.assertFalse(is_page_carry(t, 'Pasal 3', 'ID'))

    def test_wrapped_citation(self):
        for pre in ['See e.g.', 'Compare Art.', 'cf.', 'see also Sec.', 'v.']:
            self.assertFalse(split_points('Article 1. Title.\n'+pre+'\nArticle 2. The rules.', 'en'))
        for s in ['Of this regulation.', 'Of the Act.', 'Du présent code.']:
            self.assertFalse(split_points('Article 1. Rule.\nArticle 2. '+s))

    def test_unusual_quotes(self):
        for a,b in [('»','«'), ('‚','‘'), ('｢','｣'), ('›','‹'), ('〝','〞')]:
            for marker in ['ANNEXE I\nTARIFS', 'Page 3 of 5', 'Fait à Paris, le 1er mars 2010.']:
                t = 'Amendment:\n'+a+'\nText.\n'+marker+'\n'+b
                self.assertFalse(split_points(t, last=True), t)

    def test_dates_are_not_rules(self):
        for s in ['Dado en 1 de mayo de 2020 por el art. 3.',
                  'Dado em 1 de maio de 2020 para efeito do disposto no art. 1.º.',
                  'Dated at City, 1 May 1998\nfor the purposes of the Act.',
                  'Donné à la personne le 1er mai 2010.', 'Donné à cet effet le 19 mai 2010.',
                  'Fait le 1er septembre 2014\nà la demande.',
                  'Brasília, 2 de março de 1988 foi indicada como data.',
                  'Donné à tout demandeur, le 1er mai 2010.', 'Dado en 1996.',
                  'Palácio do Governo em 2021 passou a ter novo horário.',
                  'Fait le 1er mai 2010 pour la demande.',
                  'Gegeven te worden in 2020.', 'Dated this way in 2020.']:
            self.assertFalse(split_points('Text.\n'+s, last=True), s)
