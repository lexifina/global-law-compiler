"""Instruments: specific display conventions, not free-standing citations."""
import unittest

from compiler.frontends.common.boundaries import split_points
from compiler.frontends.common.boundaries import resplit_unlabelled


class Orders(unittest.TestCase):
    def check(self, cc, s, kinds):
        parts = resplit_unlabelled(s, '', cc)
        self.assertEqual([k for _, _, k in parts], kinds.split())
        self.assertEqual(''.join(s.encode()[x:y].decode() for x,y,k in parts), s)
        for t in ('«\n'+s+'\n»', 'Contents\n'+s, 'See\n'+s, 'Amended to read:\n'+s):
            self.assertFalse(resplit_unlabelled(t, '', cc))

    def test_annexes(self):
        self.check('BR', 'Art. 8º Esta Lei entra em vigor.\nASSEMBLEIA LEGISLATIVA, em 2020\n'
                   '(D.O. de 13-03-2020)\nANEXO I\nQuadro\nANEXO II\nRegras',
                   'provision signature annex annex')
        self.check('PT', 'Portaria n.º 1/87\nde 2 de Maio\nAssinada em 1 de Maio de 1987.\n'
                   'O Secretário de Estado da Educação\nANEXO\nTabela A',
                   'preamble signature annex')
        self.check('TL', 'RESOLUÇÃO DO GOVERNO N.º 1/2020\nAprovada em Conselho de Ministros\n'
                   'Publique-se.\nO Primeiro Ministro,\n____\nANEXO\nTabela A',
                   'preamble signature annex')
        self.check('TZ', '# Text\nGOVERNMENT NOTICE\n____\nORDER\n____\n(Made under section 128)\n'
                   '1. Rules.\n____\nSCHEDULE\n____\n(Made under paragraph 2)\nItem', 'preamble annex')
        self.assertFalse(resplit_unlabelled('Portaria n.º 1/87\nEm conformidade com o\nANEXO\nTabela A', '', 'PT'))

    def test_chapters(self):
        self.check('PT', 'Portaria n.º 29/75\nRegulamento dos Serviços\nCAPÍTULO I\nDos órgãos\n'
                   '1.º No exercício.\nCAPÍTULO II\nDas unidades\n5.º São criados.',
                   'preamble division division')
        self.check('CA', 'Rules\nRegistration\n## PART I Title\nMarginal note: Title\n1 These rules.\n'
                   '## PART II Finals\n2 [Repeals]', 'preamble division division')

    def test_languages(self):
        self.check('CG', '# Article premier\nPARTIE OFFICIELLE\nLe Président promulgue la loi dont la '
                   'teneur suit :\nArticle premier : Est autorisée la ratification.', 'preamble provision')
        self.check('PA', 'Artículo 28 Denuncia\nHECHO en Panamá.\nPOR EL GOBIERNO DE PANAMÁ\n'
                   'Vicepresidente de la República\nArtículo 2. Esta Ley comenzará a regir desde su '
                   'promulgación.', 'provision provision')
        self.check('CR', 'N° 1\nEL PRESIDENTE DE LA REPÚBLICA\nDECRETA:\nAceptar y ratificar el '
                   'Convenio.\nDado en la Casa Presidencial, en San José, a los ocho días.',
                   'preamble enacting_words provision signature')
        self.check('CR', 'SERVICIO NACIONAL DE SALUD ANIMAL\nEL DIRECTOR GENERAL\nRESUELVE:\n'
                   '1º—Otorgar permisos.\n2º—Las guías.', 'preamble enacting_words provision provision')
        self.check('DO', 'Res. núm. 1\nVista: La Ley.\nRESUELVE:\nÚnico: Aprobar el Convenio.\n'
                   'Dada en la Sala de Sesiones.', 'preamble enacting_words provision signature')

    def test_parliament(self):
        self.check('ZA', 'GENERAL EXPLANATORY NOTE:\nBill.\nBE IT ENACTED by the Parliament of the '
                   'Republic of South Africa, as follows:—\nAmendment of section 1',
                   'preamble enacting_words heading')
        self.check('KN', 'Amendment Act\n[Published 1 June]\nBE IT ENACTED by the King’s Most '
                   'Excellent Majesty, by the National Assembly as follows:', 'preamble enacting_words')
        self.check('FM', 'TEST CONGRESS OF THE FEDERATED STATES OF MICRONESIA\n'
                   'BE IT ENACTED BY THE CONGRESS OF THE FEDERATED STATES OF MICRONESIA:\n'
                   '1 Section 1. Section 1 of Public Law No. 2 is amended.',
                   'preamble enacting_words provision')
        self.assertFalse(resplit_unlabelled('An old text:\nBE IT ENACTED by the Queen as follows:', '', 'ZA'))

    def test_resolution_issue(self):
        self.check('DO', 'Res. núm. 1\nVista: La Ley.\nRESUELVE:\nÚnico: Aprobar el Convenio.\n'
                   'Dada en la Sala de Sesiones.\nFirma\n- 125 -\nLey. núm. 14-25 que modifica',
                   'preamble enacting_words provision signature furniture heading')

    def test_czech_delimiters(self):
        tail = '\n## Příloha 1\n**Protokol**\nText\n## Příloha 2\n**Protokol**\nText'
        self.check('CZ', '37\nSDĚLENÍ\nHranice „A” („B“), „C”.'+tail, 'preamble annex annex')
        self.assertFalse(resplit_unlabelled('37\nSDĚLENÍ\n„Nový text:'+tail+'\n“', '', 'CZ'))

    def test_masthead(self):
        self.check('DE', '<!-- Seite 1 -->\n274 Bundesgesetzblatt, Jahrgang 1970, Teil II\n'
                   'B u n desgesf"tzb Ia tt\nTeil II\nNr. 11, ausgegeben am 14. März 1970\n'
                   'Tag In h a 1 t Seite\n14.3.70', 'furniture heading')

    def test_act_head(self):
        self.check('BR', 'Art. 1⁰ O art. 21 passa a vigorar:\n“Art. 21. Nova redação.” (NR)\n'
                   '## Art. 2\nArt. 2º Este decreto entra em vigor.', 'provision provision')
        self.check('AR', 'HONORABLE CONCEJO DELIBERANTE\nSANCIONA CON FUERZA DE:\nORDENANZA\n'
                   '## Art. 1º\n) OTORGASE la ayuda.', 'preamble provision')
        self.check('NG', 'BSD/DIR/GEN/LAB/12/004\nFebruary\nLETTER TO ALL BANKS\nGUIDELINES\n'
                   '## Section 1\nFollowing the issuance of the draft.\nYours faithfully,\nDirector',
                   'preamble provision')
        self.check('ES', 'En el Diario Oficial se publicó.\nACUERDO:\n'
                   '## Artículo 1. Modificación de la Orden\nSe modifica la citada Orden.',
                   'preamble provision')

    def test_old_decree(self):
        t = 'DECRETO N. 12\nPARTE I\nDisposições\n'
        for n in ('I', 'II', 'III'):
            t += 'TITULO '+n+'\nUniforme\n1º Da forma.\n'
            for m in ('I', 'II'):
                t += 'SECÇÃO '+m+'\nDetalhes\n'+'1º Primeiro.\n'*7
        t += 'PARTE II\nOutros\n1º Outras disposições.\nPARTE III\nDisposições geraes\n'
        self.check('BR', t.replace('SECÇÃO', 'SECCÃO', 1)+'1º As duvidas serão resolvidas.',
                   'preamble'+' division'*12)

    def test_signed_date(self):
        x = '7º As duvidas sobre a execução serão resolvidas.\n\n'
        y = 'Rio de Janeiro, 26 de Abril de 1872. - Cargo De Exemplo.'
        self.assertEqual(split_points(x+y, 'pt', 'BR', True), ((len(x.encode()), 'signature'),))
        self.assertFalse(split_points(x+y, 'pt', 'BR'))
        for z in (x+y+'\n8º Em vigor.', x+y.split(' - ')[0], x+y.replace('Cargo', 'até'),
                  '«\n'+x+y+'\n»', x.replace('.', ':')+y):
            self.assertFalse(split_points(z, 'pt', 'BR', True))
