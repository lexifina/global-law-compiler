"""Belgian unnumbered instruments, executive rubrics and bilingual boundaries."""
import pytest
from compiler.tests.p9.test_be_forward import parts
from compiler.tests.p9.test_be_published import read


@pytest.mark.parametrize('caption', [
    'Rechtsgrond', 'Rechtsgronden', 'Rechtsgrond(en)', 'Vormvereiste', 'Vormvereisten',
    'Vormvereiste(n)', 'Motivering', 'Juridisch kader', 'Initiatiefnemer', 'Initiatiefnemers',
    'Initiatiefnemer(s)'])
def test_executive(caption):
    text = ('# Besluit\n\nDE VLAAMSE REGERING,\n\n' + caption + '\n\nDit besluit is gebaseerd op de wet.'
            '\n\nBesluit :\n\nArtikel 1. Tekst.')
    assert ('heading', caption) in parts(text)


def test_no_quoted_rubric():
    text = 'Art. 1. Vervangen door : « Tekst\n\nMotivering\n\nDit besluit blijft. »\n\nArt. 2. Slot.'
    assert ('heading', 'Motivering') not in parts(text)


@pytest.mark.parametrize('signed', [
    'Le Ministre,\nA. EXEMPLE.', 'La Ministre de la Fonction publique Mme M. EXEMPLE',
    "Le Vice-Premier Ministre et Ministre de l'Intérieur, A. EXEMPLE",
    'Le Fonctionnaire dirigeant, A. EXEMPLE Le Président, A. EXEMPLE',
    'Les membres du Collège : A. EXEMPLE Mme A. EXEMPLE.', 'Le Gouverneur,\nJ.-P. EXEMPLE',
    'Le Président du Comité de Direction, J.-P. EXEMPLE', 'Par le Roi :\nLe Ministre,\nA. EXEMPLE',
    'Donné à Bruxelles, le 27 décembre 2012.\n\nALBERT Par le Roi : Le Ministre, A. EXEMPLE',
    'Gegeben zu Brüssel, den 1. Januar 2001 ALBERT Von Königs wegen: Die Ministerin A. BEISPIEL',
    'Gesehen, um dem königlichen Erlass vom 5. Mai 2004 beigefügt zu werden Der Minister A. BEISPIEL'])
def test_closing(signed):
    text = '# Avis\n\nTexte.\n\n' + signed
    assert ('signature', signed) in parts(text)


def test_operating_minister():
    text = 'Art. 1. Application.\n\nLe Ministre de la Santé, assisté du comité, statue.'
    assert not any(k == 'signature' for k, _ in parts(text))


def test_bilingual():
    fr = ('Commission paritaire pour les entreprises Convention collective de travail du 5 mai 2004 '
          '(Convention enregistrée le 9 juin sous le numéro 987/CO/111)')
    text = ('# Erlass\n\nArtikel 1. Regel.\n\nBeilage Paritätische Kommission Kollektives arbeitsabkommen '
            'vom 5 Mai 2004 Regelung (Abkommen eingetragen am 9. Juni unter der Nummer 987/CO/111) '
            'Artikel 1. Text.\n\nArt. 2. Text.\n\nGesehen, um dem königlichen Erlass vom 5. Mai 2004 '
            'beigefügt zu werden Der Minister A. BEISPIEL\n\n' + fr + '\n\nArticle 1er.La règle.')
    assert ('heading', fr) in parts(text)
    assert ('provision', 'Artikel 1. Text.') in parts(text)


def test_rid():
    text = ("Article 1er.La règle.\n\nAnnexe. Règlement\n\nArticle premier\nChamp d'application\n"
            '§ 1 Le présent règlement.\n\nArticle 1bis\nTitre\n§ 1 Suite.\n\nArticle 2. Fin.')
    assert any(n['kind'] == 'provision' and n['ext']['label_key'] == '1' and n['label_source'] == 'text'
               and n['literal'].startswith('Article premier') for n in read(text))


def test_packed_tags():
    text = ('# Convention\n\n@@@###CHAPITRE Ier. - Objet @@@###Article 1er. Texte. '
            '@@@###CHAPITRE II. - Champ @@@###Art. 2. Suite. @@@###{/text}@@@###')
    assert ('heading', '@@@###CHAPITRE II. - Champ') in parts(text)
    assert [n['ext']['label_key'] for n in read(text) if n['kind'] == 'provision'] == ['1', '2']


def test_table_not_heading():
    text = ('Article 1er.Texte.\n\nTable des matières TITRE 1er - Première . . . . . Art. 1er\n\n'
            'Section 8 - Obligations relatives à la fiscalité, à la protection de\n\n'
            "l'emploi . . . . . Art 11\n\nTITRE 1er. - Première\n\nArt. 2. Final.")
    assert not any(k == 'heading' and x.startswith('Section 8') for k, x in parts(text))


@pytest.mark.parametrize('head,sep,rest', [
    ('II. Leningen.', '\n\n', '1. Toepassingsgebied.'),
    ('II. Missions des services de police', ' ', "L'article prévoit plusieurs étapes." * 8),
    ('II. Elaboration du plan', ' ', 'Si le service en fait la demande. ' * 8),
    ('II. Etablissements :', ' ', '1. La députation statue. ' * 8),
    ('II. REVENUS ATTRIBUES', ' ', 'A. Déclaration ' * 8),
    ('Point 1. 2. 6.', '\n\n', 'Quelle que soit la classification.'),
    ('2. Doelgroep', '\n\n', 'De praktijkcentra in de sector.'),
])
def test_circular(head, sep, rest):
    text = ('# 1 janvier 2002. - Circulaire\n\nI. Introduction\n\n1. Objet\n\nRègle.\n\n'
            'Point 1. 2. 5.\n\nObjet.\n\n' + head + sep + rest)
    assert ('heading', head) in parts(text)


@pytest.mark.parametrize('head,body', [
    ('II. La procédure', 'Par ordonnance du 9 novembre 1999, la Cour ...'),
    ('B.1.2.', 'Avant sa modification, la loi ...')])
def test_decision(head, body):
    text = ("# 05 décembre 2007. - Extrait de l'arrêt n° 22/2007\n\nI. Objet\n\n"
            'B.1.1. Le motif.\n\n' + head + ' ' + body)
    assert ('heading', head) in parts(text)


@pytest.mark.parametrize('lead,head,body', [
    ('Annexe.\n\nTexte.\n\n', 'Sous-section 3. - Règles particulières', '53. Paiements par quinzaine ' * 8),
    ('Avis.\n\n', "AVIS N° 22.222/2 DE LA SECTION DE LEGISLATION DU CONSEIL D'ETAT", 'Le Conseil examine.'),
    ('Avis : ', 'REGLE INTERPRETATIVE 02', 'QUESTION Que faut-il faire ?'),
    ('Texte.\n\nLe Ministre, J. EXEMPLE ', 'CHECK-LIST', '1. la décision du conseil.'),
    ('Article 1. Décret.\n\n-------\n\n', 'TITRE I. - Recettes\n\ncourantes', '\n\n06.02 Montants.'),
])
def test_caption(lead, head, body):
    text = '# Texte\n\n' + lead + head + ' ' + body
    assert ('heading', head) in parts(text)


def test_signed_line_not_covering_recitals():
    text = ('# Avis\n\nLe Président, J. EXEMPLE\n\n1 AVRIL 2021. - Arrêté royal\n\n'
            'Nous avons arrêté et arrêtons :\n\nArt. 1. Objet.')
    assert not any(k == 'signature' and 'AVRIL' in x for k, x in parts(text))


def test_separated_date_in_annex():
    signed = 'Donné à Bruxelles, le 27 décembre 2012.\n\nALBERT Par le Roi : La Ministre, A. EXEMPLE'
    text = '# Avis\n\nArticle 1. Objet.\n\nAnnexe.\n\nTexte\n\n' + signed
    assert ('signature', signed) in parts(text)


def test_budget_line_amounts_not_captions():
    text = ('Article 1. Décret.\n\n-------\n\nTITRE I. - Recettes\n\ncourantes\n\n'
            '06.02 Recettes diverses 1,0 1,8 3,6 6,4\n\n06.05 Recettes du complexe 4,3 4,3\n\n'
            'TITRE II. - Recettes en\n\ncapital\n\npm\n\nTotal des recettes 7 351,9 291,5\n\n'
            '------------------------------------\n\nArticle 2. Exécution.')
    heads = [body for kind, body in parts(text) if kind == 'heading']
    assert heads == ['TITRE I. - Recettes\n\ncourantes', 'TITRE II. - Recettes en\n\ncapital']


@pytest.mark.parametrize('prose', ['Cette partie est à compléter.', 'Une fois que la pièce est prête, ' * 7])
def test_circular_followed_by_indefinite_or_demonstrative(prose):
    caption = 'V. Transmission des pièces'
    assert ('heading', caption) in parts('# Circulaire\n\nI. Objet\n\n' + caption + ' ' + prose)
