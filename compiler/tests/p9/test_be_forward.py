"""Forward divisions, independent notices and packed Belgian article runs."""
import pytest
from compiler.tests.p9.test_be_published import read
from compiler.tests.p9.test_be_boundaries_a import articles


def parts(text):
    return [(n['kind'], n['literal']) for n in read(text)]


@pytest.mark.parametrize('formula, division', [
    ('Les Chambres ont adopté et Nous sanctionnons ce qui suit :', 'TITRE 1er. - Objet'),
    ('Le Parlement a adopté et Nous, Gouvernement wallon, sanctionnons ce qui suit :',
     'CHAPITRE Ier. - Objet'),
])
def test_adoption(formula, division):
    text = 'Préambule.\n\n' + formula + ' ' + division + '\n\nArticle 1er.La règle.'
    assert parts(text)[-3:-1] == [('enacting_words', formula), ('heading', division)]


def test_quote_in_preamble():
    text = 'Avis : « Les Chambres ont adopté et Nous sanctionnons ce qui suit : TITRE Ier »\n\nArt. 1. Suite.'
    assert not any(k == 'enacting_words' for k, _ in parts(text))


def test_forward_series():
    text = ('Art. 1. Régime.\n\nApplication\n\nArt. 2. Mesure.\n\nEntrée en vigueur'
            '\n\nArt. 3. Fin.')
    assert [v for k, v in parts(text) if k == 'heading'] == ['Application', 'Entrée en vigueur']
    assert [a[-1] for a in articles(text)] == ['Art. 1. Régime.', 'Art. 2. Mesure.', 'Art. 3. Fin.']


@pytest.mark.parametrize('phrase', ['Suite', 'Voir la note.', 'Année :', 'Objet\nAutre texte'])
def test_not_a_series(phrase):
    text = f'Art. 1. Lire :\n\nIntroduction\n\nArt. 2. Fin.\n\n{phrase}\n\nArt. 3. Fin.'
    assert articles(text)[1][2].endswith(phrase)


@pytest.mark.parametrize('note', ['NOTA. Pour ces objets.', 'NOTA 1. Pour les produits.'])
def test_nota(note):
    title = '### Chapitre 4.5. Utilisation des produits'
    assert ('note', note) in parts('Art. 1. Fin.\n\n' + title + ' ' + note + '\n\nArt. 2. Suite.')


def test_running_mention():
    text = 'Art. 1. Le NOTA. Pour les produits.'
    assert articles(text)[0][2] == text


def test_packed_treaty():
    a = 'Article 1 Scope 1. The parties agree.'
    b = 'Article 2 Definitions For the purposes of this agreement.'
    c = 'Article 3 Rights Each party acts.'
    assert [v for _, _, v in articles(a + ' ' + b + '\n\n' + c)] == [a, b, c]


def test_packed_treaty_part():
    a = 'Article 29 Obligation Les parties agissent.'
    b = 'Article 30 Responsabilité La règle est fixée.'
    title = 'PARTIE V. - Protection du milieu'
    c = 'Article 31 Protection Les parties agissent.'
    d = 'Article 32 Droits Les parties agissent.'
    text = a + ' ' + b + '\n\n' + title + ' ' + c + '\n\n' + d
    assert [v for _, _, v in articles(text)] == [a, b, c, d]
    assert ('heading', title) in parts(text)


def test_budget_run():
    title = 'Chapitre Ier Engagements effectués'
    sub = '§ 1er. - Fixation des engagements'
    a = 'Article 1er Les engagements sont fixés à 200 EUR.'
    sub2 = '§ 2. - Fixation des crédits'
    b = 'Article 2 Les crédits sont fixés à 300 EUR'
    c = 'Article 3 Le montant est fixé.'
    text = ('Décret dont la teneur suit : ' + ' '.join([title, sub, a, sub2, b, c])
            + '\n\nChapitre II Autres dispositions\n\nArticle 4 Fin du texte.')
    assert [v for _, _, v in articles(text)][:3] == [a, b, c]
    for heading in (title, sub, sub2):
        assert ('heading', heading) in parts(text)


@pytest.mark.parametrize('ref', ['voir Article 2 Objet.', 'Article 2 du traité.',
                                 '« Article 2 Clause. »', 'Article 2 Mention.'])
def test_not_a_sibling(ref):
    a = 'Article 1 Objet Les clauses. ' + ref
    assert articles(a + '\n\nArticle 2 Définitions Toutes les règles.')[0][-1] == a


def test_multiple_parts_and_annex():
    text = ('Article 7 Objet Les parties agissent.\n\nArticle 8 Droits Les parties agissent.'
            '\n\nIIe PARTIE. - SUITE Article 9 Services Toutes les règles. Article 10 Trajets Les droits.'
            ' IIIe PARTIE. - FIN Article 11 Fin Les parties agissent. Annexe I auprès du Règlement sur les transports.'
            '\n\nAnnexe II auprès du Règlement sur les transports Article 1 Définitions 1.1 Les règles.'
            '\n\nArticle 2 Actes 2.1 Les clauses.')
    assert [v for _, _, v in articles(text)][-5:] == [
        'Article 9 Services Toutes les règles.', 'Article 10 Trajets Les droits.',
        'Article 11 Fin Les parties agissent.', 'Article 1 Définitions 1.1 Les règles.',
        'Article 2 Actes 2.1 Les clauses.']


@pytest.mark.parametrize('ref', ['voir Article 2 Objet.', 'Article 2 du traité.',
                                 '« Article 2 Clause. »', 'Article 2 Objet, visé ici. Article 2 Autre.'])
def test_gapped_citation(ref):
    a = 'Article 1 Objet Les clauses. ' + ref
    assert articles(a + '\n\nArticle 3 Définitions Toutes les règles.')[0][-1] == a


def test_contents_leader():
    text = ('Article 1 Objet Les clauses. Article 2 Objet .... 15'
            '\n\nArticle 3 Définitions Toutes les règles.')
    assert '2' not in [key for key, _, _ in articles(text)]


def test_part_before_packed_run():
    part = 'PARTIE III. - Demandes'
    text = f'Article 8 Objets.\n\n{part}\n\nArticle 9 Dispositions. Article 10 Fin.\n\nArticle 11 Objet.'
    assert ('heading', part) in parts(text)
