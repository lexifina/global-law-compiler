"""Justel trailing division headings before sibling articles."""
import pytest

from compiler.tests.p9.test_be_published import read
from compiler.tests.p9.test_be_boundaries_a import articles


@pytest.mark.parametrize('title', [
    'Section 3\n\nMontants mensuels', 'Section II. Soins à domicile',
    'CHAPITRE IV. Réduction des cotisations',
    'CHAPITRE VII Mesures générales Section 1re. - Notification',
])
def test_division_before_article(title):
    body = 'Art. 1. Règle générale.'
    assert [r[2] for r in articles(body + ' ' + title + '\n\nArt. 2. Suite.')] == [
        body, 'Art. 2. Suite.']


@pytest.mark.parametrize('text', [
    'Section II. Les agents sont tenus de répondre.', 'CHAPITRE III. est supprimé.',
    'Section 2. Voir les dispositions de la loi.', 'Section 3 du règlement',
])
def test_reference_or_sentence(text):
    body = 'Art. 1. Règle générale. ' + text
    assert articles(body + '\n\nArt. 2. Suite.')[0][2] == body


def test_quoted_siblings():
    text = ('Art. 1. Remplacer par : «\n\nArt. 5. Objet. CHAPITRE II. - Suite'
            '\n\nArt. 6. Fin. »\n\nArt. 2. Suite.')
    rows = articles(text)
    assert rows[1][1] == rows[2][1] == ['art:1', 'quote:_1']
    assert rows[1][2] == 'Art. 5. Objet.'


def test_mixed_pair_before_title():
    body = 'Art. 1. Le mot " décret » désigne ce texte.'
    assert articles(body + ' CHAPITRE II. - Suite\n\nArt. 2. Fin.')[0][2] == body


def test_mixed_pair_then_balanced_quotes():
    body = 'Art. 1. Le mot " décret » désigne le "texte".'
    assert articles(body + ' CHAPITRE II. - Suite\n\nArt. 2. Fin.')[0][2] == body


def test_book_run():
    body = ('Art. VI.1-4.- Texte. Art. VI.1-5.- Suite. CHAPITRE II. - Analyse '
            'Art. VI.1-6.- Fin.')
    assert [a[2] for a in articles(body)] == [
        'Art. VI.1-4.- Texte.', 'Art. VI.1-5.- Suite.', 'Art. VI.1-6.- Fin.']


@pytest.mark.parametrize('label', ['VI.2-5.-', 'VI.1-6.-', 'VI.1-5.', 'VII.1-5.-'])
def test_book_reference(label):
    body = 'Art. VI.1-4.- Texte. Art. ' + label + ' Suite.'
    assert articles(body)[0][2] == body


def test_book_missing_period():
    text = ('Art VI.4-13.- § 1er. Texte. CHAPITRE IV. - Mesures '
            'Art. VI.4-14.- Suite sans point Art. VI.4-15.- Texte.')
    assert [a[0] for a in articles(text)] == ['vi.4-13', 'vi.4-14', 'vi.4-15']


# Language-portable recall probes: compare literal spans (not document IDs).
DIVISION_PAIRS = (
    ('Fin.', 'CHAPITRE III. Calcul des montants'),
    ('Fin. »', 'Section 2. Délai de paiement'),
    ('Fin.', 'Section 2\n\nConditions générales'),
    ('Slot.', 'HOOFDSTUK III. Berekening'),
    ('Slot. »', 'Afdeling 2. Termijnen'),
    ('Slot.', 'Afdeling 2. - Voorwaarden'),
)


@pytest.mark.parametrize('ending,title', DIVISION_PAIRS)
def test_glued_division_recall(ending, title):
    prefix = 'Art. 1. ' + ('« ' if '»' in ending else '') + ending
    rows = read(prefix + ' ' + title + '\n\nArt. 2. A.')
    assert [(r['kind'], r['literal']) for r in rows] == [
        ('provision', prefix), ('heading', title), ('provision', 'Art. 2. A.')]


@pytest.mark.parametrize('tail', ['Hoofdstuk 5.57 voorziet een termijn',
                                  'Titre III, chapitre II du code'])
def test_references_stay_in_prose(tail):
    assert articles('Art. 1. Texte. ' + tail + '\n\nArt. 2. A.')[0][2].endswith(tail)


@pytest.mark.parametrize('left,right,title', [
    ('"', '".', 'CHAPITRE 2. - Dispositions finales'),
    ('«', '».', 'CHAPITRE II Modification des dispositions finales'),
])
def test_resume_after_replacement(left, right, title):
    rows = read("Art. 1. L'article 47 est remplacé par ce qui suit : " + left +
                '\n\nArt. 47. Texte. ' + right + ' ' + title + '\n\nArt. 2. Nouvelle règle.')
    assert [r['kind'] for r in rows] == ['provision', 'provision', 'heading', 'provision']
    assert rows[1]['parent_key'] != 'root'
    assert rows[2]['parent_key'] == rows[3]['parent_key'] == 'root'


def test_title_and_undashed_subtitle():
    rows = read('Art. 5. Texte. CHAPITRE IV. Compléments Section I. Montants\n\nArt. 6. Fin.')
    assert [r['literal'] for r in rows if r['kind'] == 'heading'] == [
        'CHAPITRE IV. Compléments', 'Section I. Montants']


def test_title_following_list():
    rows = read("Art. 11. Sont visés : assistants techniciens Section 2. - Modification de la loi"
                "\n\ndu 18 mars\n\nArt. 12. Texte.")
    assert rows[1]['kind'] == 'heading' and rows[1]['literal'].startswith('Section 2.')


def test_parallel_amendments_after_unclosed_list():
    rows = read("Article 1er.L'article 50 est remplacé par la disposition suivante: «\n\n"
                "Art. 50. Agents : Technicien\n\nArt. 2. L'article 51 est abrogé.")
    assert rows[1]['parent_key'] != 'root' and rows[2]['parent_key'] == 'root'


def test_appropriations_after_adoption_and_section():
    nodes = read('La Chambre a adopté et Nous sanctionnons ce qui suit : CHAPITRE 1er - Règles '
                 'Art. 1.01.1 La loi.\n\nArt. 1. 01.2 Le crédit.\n\nCHAPITRE 2 - Services '
                 'Section 01 Personnel Art. 2.01.1 Traitements. Section 16 Défense Art 2.16.1 Un '
                 'crédit Art 2.16.2 § 1. Deux.\n\nArt 2. 16.3 Trois.')
    assert [(n['ext']['label_key'], n['label_raw']) for n in nodes if n['kind'] == 'provision'] == [
        ('1.01.1', 'Art. 1.01.1'), ('1.01.2', 'Art. 1. 01.2'), ('2.01.1', 'Art. 2.01.1'),
        ('2.16.1', 'Art 2.16.1'), ('2.16.2', 'Art 2.16.2'), ('2.16.3', 'Art 2. 16.3')]
    assert nodes[0]['kind'] == 'enacting_words' and nodes[0]['literal'].endswith(':')
    assert [r['literal'] for r in nodes if r['kind'] == 'heading'] == [
        'CHAPITRE 1er - Règles', 'CHAPITRE 2 - Services', 'Section 01 Personnel', 'Section 16 Défense']


@pytest.mark.parametrize('body', [
    'Renvoi à la Section 16 du livre: Art 2.16.3 Calculé selon Art 2.16.4 Base.',
    '| Section 16 Traitements Art 2.16.1 Base | Art 2.16.2 Année |',
    'Il lit « Section 16 Traitements Art 2.16.1 Base Art 2.16.2 Année ».',
])
def test_budget_concordance_and_quotes(body):
    assert len(articles('Art. 1. ' + body)) == 1


def test_packed_management_contract():
    rows = read('Annexe\n\nArt. 3. Les missions. Organisation Art. 4. 4.1. Composition.\n\n'
                '4.2. Mandat.\n\nRègles de placement prudent Art. 5. 5.1. Procédure.\n\nArt. 6. Fin.')
    assert [n['ext']['label_key'] for n in rows if n['kind'] == 'provision'] == ['3', '4', '5', '6']
    assert [n['literal'] for n in rows if n['kind'] == 'heading'][-2:] == [
        'Organisation', 'Règles de placement prudent']


def test_first_clause_does_not_establish_unrelated_article():
    rows = articles('Art. 3. Les missions. Voir également Art. 9. 9.1. Composition.\n\nArt. 4. Fin.')
    assert [k for k, _, _ in rows] == ['3', '4']


def test_markdown_budget_section():
    text = ('### CHAPITRE 5. - Services\n\nArticle 5.01.1. Les budgets.\n\n'
            '### CHAPITRE 6. - Organismes\n\nArticle 6. 01.1. Les budgets.')
    assert [k for k, _, _ in articles(text)] == ['5.01.1', '6.01.1']


@pytest.mark.parametrize('designation,attestation', [
    ('Annexe 2 à la convention collective de travail relative aux primes',
     "Vu pour être annexé à l'arrêté royal du 22 juin 2003."),
    ('ANLAGE I', 'Gesehen, um dem Erlass vom 27. November 1998 beigefügt zu werden'),
])
def test_image_attestation(designation, attestation):
    pointer = 'Pour la consultation du tableau, voir image'
    sign = attestation + '\n\nLa Ministre,'
    rows = read('Art. 1. Objet.\n\n' + ' '.join((designation, pointer, sign)))
    # review ruling (18 Dec): the annex caption after the act's last article is an annex node;
    # the annex text on its line belongs to it (one annex node carrying the printed label)
    assert [(r['kind'], r['literal']) for r in rows[1:]] == [
        ('annex', designation + ' ' + pointer), ('signature', sign)]


@pytest.mark.parametrize('title', ['Préambule.', 'Preambule', 'Präambel'])
def test_annex_preamble(title):
    rows = read('Art. 1. Objet.\n\nAnnexe Directives et programmes\n\n'
                'Approuvés par le conseil.\n\n' + title + '\n\nAprès avoir entendu le conseil.')
    assert [(r['kind'], r['literal']) for r in rows[-3:]] == [
        ('annex', 'Approuvés par le conseil.'), ('heading', title),
        ('annex', 'Après avoir entendu le conseil.')]


def test_preamble_reference():
    rows = read('Art. 1. Objet.\n\nAnnexe Directives et programmes\n\n'
                'Approuvés par le conseil.\n\nPréambule du projet.')
    assert rows[-1]['kind'] == 'annex' and 'Approuvés' in rows[-1]['literal']


def test_german_subscription():
    tail = 'Brüssel, den 27. November 1998 J.-J. Xxx'
    rows = read('Artikel 1 - Die Anlage wird ersetzt. (...) ' + tail)
    assert [(r['kind'], r['literal']) for r in rows] == [
        ('provision', 'Artikel 1 - Die Anlage wird ersetzt. (...)'), ('signature', tail)]


@pytest.mark.parametrize('excerpt', ['Brüssel, den 27. November 1998 findet die Sitzung statt.',
                                     '« Brüssel, den 27. November 1998 J.-J. Xxx »',
                                     'in Brüssel, den 27. November 1998 J.-J. Xxx'])
def test_german_in_text(excerpt):
    assert len(read('Artikel 1 - Die Anlage nennt ' + excerpt)) == 1


@pytest.mark.parametrize('word', ['Approbation', 'Définitions'])
def test_rubric_after_formula(word):
    rows = read('Après délibération, Arrête : ' + word + '\n\nArticle 1er.Le projet est approuvé.')
    assert [(r['kind'], r['literal']) for r in rows[-3:-1]] == [
        ('enacting_words', 'Arrête :'), ('heading', word)]


def test_no_rubric_after_formula():
    rows = read('Après délibération, Arrête : Le projet est approuvé.\n\nArticle 1er.Le projet.')
    assert not any(r['kind'] == 'heading' for r in rows)


def test_repeated_title():
    title = "Incidence des variations de prix sur les allocations (indice)"
    agency = 'SERVICE PUBLIC FEDERAL SECURITE SOCIALE'
    body = 'Compte tenu des prix, les allocations sont indexées.'
    intro = '# 2 juillet 2003. - ' + title + '.'
    rows = read(intro + '\n\n' + agency + '\n\n' + title + ' ' + body)
    assert [(r['kind'], r['literal']) for r in rows] == [
        ('heading', intro), ('heading', agency), ('heading', title), ('provision', body)]
    assert rows[-1]['ext']['label_key'] == 'text'
