"""Unaddressed own text. Includes heading/article runs, not just complete acts."""
import unittest

from compiler.frontends.common.boundaries import resplit_unlabelled as split


class Unlabelled(unittest.TestCase):
    def expect(self, lang, cc, *seq):
        text = ''.join(s for _, s in seq)
        for language in (lang, ''):
            spans = split(text, language, cc)
            self.assertEqual([(k[0], text.encode()[s:e].decode()) for s, e, k in spans], list(seq))
            self.assertEqual(b''.join(text.encode()[s:e] for s, e, _ in spans), text.encode())
            self.assertEqual([s for s, e, _ in spans], [0]+[e for s, e, _ in spans[:-1]])

    def test_division_and_first_article(self):
        self.expect('es','CR', ('d','CAPITULO II\r\nDesregulación\r\n'),
                    ('p','  Artículo 3°.- Eliminación de trámites y excepciones.\r\n'))
        self.expect('tr','TR', ('h','EĞİTİM-ÖĞRETİM VE SINAV YÖNETMELİĞİ\n'),
                    ('d','BİRİNCİ BÖLÜM\nBaşlangıç Hükümleri\n'),
                    ('p','Amaç\nMADDE 1- (1) Bu Yönetmeliğin amacı açıklanır.'))
        self.expect('tr','TR', ('p','İlkeler\nMADDE 4 – (1) Bu usul uygulanır.\n'),
                    ('p','Hizmet alanları\nMADDE 5 – (1) Oda üyesinin görevleri vardır.'))

    def test_legislative_blocks(self):
        text = 'N° 7475\nLA ASAMBLEA LEGISLATIVA\n'
        article = 'ARTICULO 1.- Aprobación\nSe aprueba la medida.\n'
        spans = split(text+'DECRETA:\n'+article,'es','CR')
        self.assertEqual([k for s, e, k in spans], ['preamble','enacting_words','provision'])
        self.expect('pt','PT', ('p','Portaria n.º 1211/2006\n'),
                    ('p','Artigo 1.º\nObjecto\nO regime é geral.\n'),
                    ('p','Artigo 2.º\nPrazos\nO prazo é de dois anos.'))
        self.expect('fr','FR', ('p','Article 3\nLa décision prend effet après son homologation.\n'),
                    ('p','Article 4\nLe directeur veille à son application.\n'),
                    ('s','Fait à Montrouge, le 7 avril 2026.'))
        self.expect('en','US', ('d','CHAPTER I\nGENERAL PROVISIONS\n'),
                    ('p','SECTION 1. This Act applies throughout the state.\n'),
                    ('p','SECTION 2. This Act takes effect immediately.'))
        self.expect('it','IT', ('p','Emana il seguente regolamento:\n'),
                    ('p','Art. 1.\n1. Il regolamento entra in vigore oggi.\n'))
        self.expect('fr','FR', ('h','# Article LEGIARTI000000000000\n'),
                    ('a','ANNEXE\nCALENDRIER PRÉVISIONNEL\nJanvier\n'))

    def test_ambiguous(self):
        for cc, lead, body in [
            ('TR','Amaç','MADDE 1- (1) Bu Yönetmeliğin amacı budur.'),
            ('CR','De conformidad con el','Artículo 2.\nSe aplica la ley.'),
            ('IT','Articolo unico\nSono sostituiti:','Art. 125. - Si procede.\nArt. 126. - Si approva.'),
            ('FR','Remplacer par les dispositions suivantes :','Article 1\nLes droits sont ouverts.\nArticle 2\nLes droits sont acquis.'),
            ('US','See also','SECTION 1.\nThe board shall consult.'),
            ('PT','ÍNDICE','Artigo 1.º\nObjeto\nArtigo 2.º\nPrazos'),
            ('PT','O regime passa a ter a seguinte redação:', 'Artigo 1.º\nEsta é a regra.\nArtigo 2.º\nÉ a lei.'),
            ('US','Kansas Administrative Regulations','Article 15.—Plants and Plant Products\n4-15-8. Fees.'),
            ('FR','SOMMAIRE','CHAPITRE I\nArticle 1\nLes délais ..... 1\nArticle 2\nLes titres ..... 3'),
            ('CR','Regla','Artículo 6.04 de las Normas.\nArtículo 7.01 del tratado.'),
            ('IT','Testo','Art. 2. Per i termini.\nArt. 7. Per il resto.'),
            ('BR','Instrução','§ 2. Esta é a lei.\n§ 3. Este é o prazo.'),
            ('TR','Aşağıdaki şekilde değiştirilmiştir:', 'MADDE 1- Yeni düzenlemedir.\nMADDE 2- Yeni hükümdür.'),
            ('US','References:', 'SECTION 1. Scope\nSECTION 2. Citations'),
            ('ES','Lo dispuesto en el','ANEXO I\nMODELO DE INSCRIPCIÓN'),
            ('FR','Fait à Paris, le 1 mars 2022.','Le présent texte est publié.')]:
            with self.subTest(cc=cc, lead=lead):
                self.assertFalse(split(lead+'\n'+body, '', cc))

    def test_context(self):
        for t in ["Articolo unico\nDopo l'art. 122 sono aggiunti:\nArt. 123. - Si applica.\nArt. 124. - Si procede.",
                  'Se hará según lo dispuesto en su\nArtículo 20.\n2.- Serán partes del acuerdo.',
                  'This rule refers to the provisions contained in\nSECTION 5.\nThe board shall comply.',
                  'TAVOLA A\nALLEGATO 2\nPESO DEI LOTTI',
                  'The definitions refer to\nARTICLE 1. Scope of the law.\nARTICLE 2. Applicable rules of law.',
                  'N° 7985\nDECRETA:\nREFORMA DE LA LEY\nLa presente ley se aplica.',
                  'INDEX\nSECTION 1. Scope\nSECTION 2. Provision',
                  'Capítulo de prueba\nArtículo 3.- Título de la norma.\nArtículo 4.- Título de otra norma.',
                  'See the material listed below:\nArticle 1\nScope.\nArticle 2\nRights.']:
            with self.subTest(t=t):
                self.assertFalse(split(t))

    def test_precise_labels(self):
        from compiler.frontends.common.boundaries import unlabelled_marker
        for t,lab in [('Amaç\nMADDE 1- (1) Kanun', 'MADDE 1-'), ('Artigo 1.º\nObjeto','Artigo 1.º'),
                      ('  Artículo 3°.- Vigencia','Artículo 3°'),('CHAPTER I\nScope','CHAPTER I'),
                      ('# Règlement','')]:
            self.assertEqual(unlabelled_marker(t),lab)

    def test_quotes(self):
        for a,b in [('«','»'),('“','”'),('"','"'),('»','«')]:
            self.assertFalse(split('Les modalités :\n'+a+'Texte\nArticle 1\nUne règle.\nArticle 2\nAutre règle.'+b, 'fr','FR'))
        self.assertFalse(split('Projet\n> Article 1\n> Règle A.\n> Article 2\n> Règle B.', 'fr','FR'))

    def test_source_extents(self):
        for lead, cc, kinds in [
            ('## Article\nPar arrêté, le texte est approuvé.\nANNEXE\nTABLEAU DES PRIX', 'FR', ['provision','annex']),
            ('N° 7475\nLA ASAMBLEA LEGISLATIVA\nDECRETA:\nLEY Nº 475\nDE PESCA\n2015\nARTÍCULO 1.- Se aprueba la medida.', 'CR', ['preamble','enacting_words','heading','provision']),
            ('(615 ILCS 45/1) (from Ch. 19)\nSec. 1.\nShort title.', 'US', ['heading','provision']),
            ('CAPITULO II\nDe las tarifas de los servicios de registro\ny control de los productos de interés sanitario\nArtículo 3.- Se establecen las siguientes tarifas.', 'CR', ['division','provision']),
            ('CAPÍTULO XIII\nProcedimiento para la determinación de la exactitud\nde hidrómetros en sitio\nArtículo 62.—Condiciones para la instalación del hidrómetro de referencia.', 'CR', ['division','provision']),
            ('CAPÍTULO II\nDe las tarifas\nde acuerdo con el\nArtículo 1.- La tarifa es variable.', 'CR', []),
            ('Se aplica lo establecido en el\nArtículo 1.\nLa tarifa es variable.', 'CR', [])]:
            with self.subTest(lead=lead):
                self.assertEqual([k for _, _, k in split(lead, '', cc)], kinds)

    def test_execution_in_words(self):
        first = 'Artículo 4º—Rige el día 19 de agosto del 2003.\n'
        formula = 'Dado en la Presidencia de la República, San José, a las trece horas del veinte de junio del dos mil tres.'
        self.expect('es','CR',('p',first),('s',formula))
        self.assertFalse(split(first + 'Dado en garantía el depósito, se devolverá el veinte de junio del dos mil tres.', 'es', 'CR'))
