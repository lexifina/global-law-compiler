"""BE: a first division printed immediately after the act or attachment formula."""
import pytest

from compiler.tests.p9.test_be_published import read
from compiler.tests.p9.test_be_forward import parts


@pytest.mark.parametrize('intro', [
    'Vu la loi, Arrêtent :', 'Après délibération, Arrête :',
    'Sur proposition, Nous avons arrêté et arrêtons :',
    'Nous, Collège, sanctionnons ce qui suit :', 'Il est convenu ce qui suit :',
    'Le projet dont la teneur suit :', 'La commission prend la décision suivante :',
    'Les parties ont conclu la convention collective de travail suivante.',
])
@pytest.mark.parametrize('division', ['CHAPITRE Ier. - Définitions', 'TITRE 1er. - Objet'])
def test_joined(intro, division):
    rows = read(f'# Avis\n\n{intro} {division}\n\nArticle 1er.La règle.')
    assert [(r['kind'], r['literal']) for r in rows[-2:]] == [
        ('heading', division), ('provision', 'Article 1er.La règle.')]
    assert rows[-1]['ext']['label_key'] == '1'


def test_levels_in_attachment():
    chapter, section = 'CHAPITRE Ier. - Le budget', 'Section 1re. - Dépenses'
    text = ('Art. 1. Voir annexe.\n\nAnnexe I. - Décision\n\n'
            f'La commission prend la décision suivante : {chapter} {section}\n\nArticle 1er.Objet.')
    assert parts(text)[-3:-1] == [('heading', chapter), ('heading', section)]


@pytest.mark.parametrize('intro', ['RAPPORT AU ROI\n\nArt. 6. Projet.\n\n',
                                    'AVIS DU CONSEIL D’ETAT\n\n« Art. 6. Projet. » Note.\n\n'])
def test_opinion_precedes_actual_decree(intro):
    title = '7 JUIN 2017. - Arrêté royal relatif aux services'
    clause = 'Vu la loi du 30 mars 2000;'
    chapter = 'CHAPITRE 1er. - Définitions'
    formula = 'Nous avons arrêté et arrêtons :'
    text = (f'{intro}{title}\n\n{clause}\n\nSur proposition, {formula} {chapter}\n\n'
            'Article 1er.Les services.')
    rows = read(text)
    by_text = {r['literal']: r for r in rows}
    for literal, kind in [(title, 'heading'), (chapter, 'heading'), (formula, 'enacting_words'),
                          ('Article 1er.Les services.', 'provision')]:
        assert by_text[literal]['kind'] == kind
        assert by_text[literal]['parent_key'] == 'root'
    assert any(r['kind'] == 'recital' and r['literal'].startswith(clause) for r in rows)


@pytest.mark.parametrize('prefix', ['Annexe - Bijlage', 'Bijlage - Annexe'])
@pytest.mark.parametrize('ending, rec', [('!', 'Aufgrund von Artikel 7;'), (',', 'Aufgrund des Gesetzes;')])
def test_attached_german_recital(prefix, ending, rec):
    title = f'{prefix} MINISTERIUM Unser Gruss{ending}'
    text = (f'Art. 1. Objet.\n\n{title} {rec}\n\nAufgrund der Verfassung;\n\n'
            'Erlässt :\n\nArtikel 1 - Inhalt.')
    # review ruling (18 Dec): the caption of the attached German text after the act's last
    # article is an annex node, not a heading (evidence: ast-wave2/f9/ev-*/annex-captions.txt)
    assert ('annex', title) in parts(text)
    assert any(kind == 'recital' and t.startswith(rec) for kind, t in parts(text))


@pytest.mark.parametrize('line', [
    'Lire « Arrêtent : TITRE 1er. - Objet » dans la version française.',
    'Voir la décision suivante : chapitre 1er de la loi.',
    'Il est convenu ce qui suit : TITRE 1er du livre II modifié.',
    'La convention cite « la décision suivante : CHAPITRE Ier. - Objet ».',
])
def test_reference_not_division(line):
    assert not any(k == 'heading' for k, _ in parts(line + '\n\nArticle 1er.Objet.'))


def test_attachment_does_not_take_signature():
    signature = 'Bruxelles, le 4 février 2005.\n\nPar le Gouvernement, la Ministre'
    attachment = 'Annexe à l’arrêté du Gouvernement. Le comité prend la décision suivante :'
    text = (f'Art. 3. Exécution.\n\n{signature}\n\n{attachment} CHAPITRE Ier. - Objet\n\n'
            'Article 1er.La portée.')
    assert parts(text)[1:3] == [('signature', signature), ('annex', attachment)]


def test_numbered_language_pair():
    title = 'Bijlage 7 - Annexe 7 MINISTERIUM Unser Gruss,'
    text = (f'Art. 1. Objet.\n\n{title} Aufgrund des Gesetzes;\n\nAufgrund der Verfassung;\n\n'
            'Erlässt :\n\nArtikel 1 - Inhalt.')
    assert ('annex', title) in parts(text)        # review ruling (18 Dec): an annex caption


def test_quoted_title_in_recital():
    title = '7 JUIN 2017. - Arrêté royal relatif aux services'
    text = ('# Décret\n\nVoir « ' + title + ' »;\n\nVu la loi;\n\n'
            'Arrêtent : TITRE Ier. - Définitions\n\nArticle 1er.Objet.')
    assert not any(kind == 'heading' and title in t for kind, t in parts(text))


@pytest.mark.parametrize('title', ['Section Ire. - Portée', 'Sous-section 1. - Objet',
                                    'Livre Ier. - Généralités', 'Onderafdeling 1ste - Begrippen'])
def test_other_first_titles(title):
    formula = 'Nous avons arrêté et arrêtons :'
    text = f'# Texte\n\nSur proposition, {formula} {title}\n\nArticle 1er.Objet.'
    assert parts(text)[-3:-1] == [('enacting_words', formula), ('heading', title)]


def test_german_attachment_after_signature():
    title = 'FÖDERALER ÖFFENTLICHER DIENST 1. MAI 2001 - Gesetz. Unser Gruss!'
    intro = 'Donné à Bruxelles, le 3 mai 2001.\n\nPar le Roi : Le Ministre'
    body = 'Artikel 1 - Vorliegendes Gesetz regelt den Vertrag.'
    text = (f'Article 1er.Traduction.\n\nArt. 2. Exécution.\n\n{intro}\n\n'
            f'{title} KAPITEL I - Allgemeines {body}\n\nKAPITEL II - Folgen Art. 2 - Frist.')
    rows = read(text)
    assert [(n['kind'], n['literal']) for n in rows[2:6]] == [
        ('signature', intro), ('heading', title), ('heading', 'KAPITEL I - Allgemeines'),
        ('provision', body)]
    assert rows[5]['ext']['label_key'] == '1'
    assert rows[5]['parent_key'] == 'root'


@pytest.mark.parametrize('before', ['Art. 1. Liste : 1° définition;2° le conseil;',
                                    'Art. 1. Liste : 1° règle du\nChapitre XI du présent Titre;2° texte.'])
def test_division_after_enumeration(before):
    text = before + ' CHAPITRE 2. - Suite\n\nSection Ire - Champ\n\nArt. 2. Objet.'
    assert parts(text)[:2] == [('provision', before), ('heading', 'CHAPITRE 2. - Suite')]


@pytest.mark.parametrize('frame,division,body', [
    ('Annexe III. - Barème', 'Section 2. - Règles', '\n\n6. Suite.'),
    ('Annexe III. - Barème', 'CHAPITRE II. - Montants', ' 1 0. Ce chapitre vise les services.'),
    ('Annexe III. - Barème', 'Sous-section 1re. - Barème', ' 51. Lorsque les montants sont nuls.'),
    ('RAPPORT AU ROI', 'CHAPITRE IV. - Délais', " L'article 5 fixe une limite."),
    ('RAPPORT AU ROI', 'CHAPITRE II. - Tarifs', " En exécution de l'article 5, le prix est fixé."),
])
def test_division_in_documentary_text(frame, division, body):
    text = ('# Avis\n\n' + frame + '\n\nLes parties demandent un avis. ' + division + body +
            '\n\nArt. 1. Autre texte.')
    assert ('heading', division) in parts(text)


@pytest.mark.parametrize('start', [
    'Art. 1. Ne pas séparer « Objet;', 'Art. 1. Lire dans la citation « Texte.',
    'Annexe III. - Texte\n\nLire « Objet.', 'RAPPORT AU ROI\n\nLa loi dispose : « Objet.',
])
def test_no_division_in_citation(start):
    text = start + ' CHAPITRE II. - Suite »\n\nArt. 2. Objet.'
    assert not any(k == 'heading' and 'CHAPITRE II' in t for k, t in parts(text))


@pytest.mark.parametrize('more', ['', 'Commentaire. ' * 120])
def test_reports_with_multiple_articles_in_one_line(more):
    text = ('# Avis\n\nRAPPORT AU ROI\n\nArt. 9 La disposition est abrogée. '
            'Art. 10 Les modifications. CHAPITRE 3. - Transition Art. 11 Les contrats. '
            'CHAPITRE 4. - Fin Les articles 12 et 13 ont des effets.\n\n'
            'Explications complémentaires.' + more + '\n\nArt. 1. Début.')
    assert ('heading', 'CHAPITRE 4. - Fin') in parts(text)
    assert ('provision', 'Art. 11 Les contrats.') in parts(text)


@pytest.mark.parametrize('more', ['', 'Commentaire. ' * 120])
def test_report_wrap_before_paragraph_comment(more):
    title = 'Section 2. - De la location de matériels\n\ninformatiques par les écoles'
    text = ('# Avis\n\nRAPPORT AU ROI\n\nArticle 2.Travaux. ' + title +
            ' Article 4, § 1. La location est admise.\n\nExplications.' + more + '\n\nArt. 1. Début.')
    assert ('heading', title) in parts(text)


def test_report_comment_not_part_of_heading():
    text = ('# Avis\n\nRAPPORT AU ROI\n\nArticle 2.Le service.\n\nCHAPITRE 3. - Marchés '
            'Article 6, § 1. Le marché est public.\n\nArticle 7.Autre disposition.')
    assert ('heading', 'CHAPITRE 3. - Marchés') in parts(text)
    assert not any('Article 6,' in t for k, t in parts(text) if k == 'heading')


def test_nested_title_in_schedule_continuation():
    text = ('# Texte\n\nAnnexe III. - Tarifs\n\nCe texte fixe les tarifs. '
            'Section 1. - Base 68. Premier cas. 69.... CHAPITRE VII. - Prix 7 0. Base de perception.'
            '\n\nAutre cas.')
    assert ('heading', 'CHAPITRE VII. - Prix') in parts(text)


@pytest.mark.parametrize('title,content', [
    ('TITRE VII Fonction publique et Finances', 'Modification de la loi du 1er mars. Les cas :'),
    ('TITRE III. DES INSTRUMENTS', 'CHAPITRE 1er. - Champ Article 4 § 1er. Sont visés :'),
])
def test_title_before_packed_article_with_points(title, content):
    text = f'Article 3. Objet.\n\n{title} {content} 1° une option;2° une autre.\n\nArticle 5. Suite.'
    assert any(k == 'heading' and s.startswith(title) for k, s in parts(text))


def test_divisions_and_articles_with_editorial_numbers():
    first = 'Sous-section V. - Contenu(51)'
    second = 'Section II. - De la procédure\n\nde déclaration(53)'
    text = ('Art. 4. Objet.\n\n' + first + ' Art. 5.(52) § 1er. Suite. ' + second +
            ' Art. 6.(54) § 1er. Texte.\n\nArt. 7. Fin.')
    assert parts(text) == [('provision', 'Art. 4. Objet.'), ('heading', first),
                           ('provision', 'Art. 5.(52) § 1er. Suite.'), ('heading', second),
                           ('provision', 'Art. 6.(54) § 1er. Texte.'), ('provision', 'Art. 7. Fin.')]


@pytest.mark.parametrize('line', [
    'La référence(51) Art. 5.(52) § 1er. Texte.',
    'Section V. - Voir aussi(51) Art. 35.(52) § 1er. Texte.',
    'Section V. - Autre(51) Art. 5.(52) § 3 de la loi.',
])
def test_no_editorial_reference_as_successor(line):
    rows = parts(f'Art. 4. Objet.\n\n{line}\n\nArt. 7. Fin.')
    assert sum(k == 'provision' for k, _ in rows) == 2
