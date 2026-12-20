"""Belgian whole text and publisher address regressions. Check byte ownership as well as kinds."""
from collections import Counter
from types import SimpleNamespace
import pytest

from compiler.frontends.multilang.adapter import _be_text


def read(text):
    data = text.encode()
    nodes = _be_text('t', 'root', 'sha', data, text, 'fr',
                     {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                     {'_seen': {}}, SimpleNamespace(node_key=lambda t, p: str(p)), Counter())
    prev = 0
    for n in nodes:
        (_, a, b, _), = n['segments']
        assert prev <= a < b and not data[prev:a].strip()
        prev = b
        n['literal'] = data[a:b].decode()
    assert not data[prev:].strip()
    return nodes


@pytest.mark.parametrize('title', ['# 5 février 2001. - Circulaire', '# Omzendbrief', '# Règlement'])
def test_whole_act_title(title):
    rows = read(title + '\n\n### Rubrique\n\nTexte non numéroté.\n')
    assert [(n['kind'], n['literal']) for n in rows] == [
        ('heading', title), ('heading', '### Rubrique'), ('provision', 'Texte non numéroté.')]
    assert rows[-1]['ext']['label_key'] == 'text'
    assert all(n['parent_key'] == 'root' for n in rows)


def test_untitled_whole_act_and_article_markdown():
    assert [n['kind'] for n in read('Un texte.')] == ['provision']
    assert read('### Article 2.\n\nTexte.')[0]['ext']['label_key'] == '2'


def test_title_before_separate_attachment():
    rows = read('# Overeenkomst\n\nTekst.\n\n### Bijlage 1\n\nToelichting.')
    assert [n['literal'] for n in rows if n['kind'] == 'provision'] == ['Tekst.']


def test_markup_address():
    n, = read('<a name="Art.%2014/3.">Art.</a> <a href="#Art.15">14/3</a>. Disposition.')
    assert n['label_source'] == 'publisher_markup'
    assert n['label_raw'] == 'Art. 14/3' and n['ext']['label_key'] == '14%2F3'


def test_operative_formula_not_annex():
    rows = read('Art. 1. Exemple.\n\n### Annexe 1\n\nAufgrund des Gesetzes;\n\n'
                'Erlässt: Artikel 1 - Der Erlass ist aufgehoben.')
    assert ('enacting_words', 'Erlässt:') in [(n['kind'], n['literal']) for n in rows]


def test_parallel_corrections_resume_after_unclosed_outer_mark():
    rows = read("Art. 2. A l'article 7, il y a lieu de lire : « Remplacer par : « Exemple. »\n\n"
                "Art. 3. A l'article 20, il y a lieu de lire : « Texte « nouveau ». »\n\n"
                "Art. 4. Le Ministre est chargé de l'exécution du présent arrêté.\n\n"
                "Bruxelles, 7 novembre 2013.\n\nPour le Gouvernement de la Région :")
    assert [n['kind'] for n in rows] == ['provision'] * 3 + ['signature']
    assert all(n['parent_key'] == 'root' for n in rows)


def test_genuine_balanced_correction_stays_nested():
    rows = read("Art. 2. Il est inséré le texte suivant : « Titre.\n\n"
                "Art. 3. A l'article 20, il y a lieu de lire : « Texte ». »\n\nArt. 3. Suite.")
    assert rows[1]['parent_key'] == rows[0]['node_key']


def test_decimal_divisions_in_title_and_prose():
    rows = read('Art. 1. Exemple.\n\nPartie 6 Dispositions communes 6.1 Titre '
                '6.1.1 Prescriptions 6.1.2 Emballages\n\n6.1.2.1 Une phrase.\n\n'
                'Voir le 6.1.2 et le 6.1.3 du texte.\n\n6.1.3 Documents\n\nSuite.\n\n'
                '6.1.4 Moyens de contrôle\n\nTexte.')
    heads = [n['literal'] for n in rows if n['kind'] == 'heading']
    assert heads == ['Partie 6 Dispositions communes', '6.1 Titre', '6.1.1 Prescriptions',
                     '6.1.2 Emballages', '6.1.3 Documents', '6.1.4 Moyens de contrôle']


def test_packed_schedule_respects_internal_references():
    rows = read('Deel 2 Inhoud\n\n2.1 Inleiding 2.1.1 Klasses in 2.1 en 2.2 bijlagen '
                '2.1.2 Andere klassen 2.2 Omschrijving\n\nArt. 1. Tekst.')
    heads = [n['literal'] for n in rows if n['kind'] == 'heading']
    assert heads == ['Deel 2 Inhoud', '2.1 Inleiding', '2.1.1 Klasses in 2.1 en 2.2 bijlagen',
                     '2.1.2 Andere klassen', '2.2 Omschrijving']


def test_reference_list_and_sentence_not_decimals():
    rows = read('Art. 1. Norme.\n\nVoir 2.3 Titre 2.4 Autre ou 2.5 Titre.\n\n2.1.1 Le texte est défini.\n\n'
                '2.1.2 Texte complémentaire.')
    assert [n['kind'] for n in rows] == ['provision']


@pytest.mark.parametrize('ident,label,tail,raw,key', [
    ('premier', 'Article </a> premier', '.', 'Article  premier', '1'),
    ('Ier', 'Article </a> Ier', '', 'Article  Ier', '1'),
    ('unique', 'Article </a> unique', '.', 'Article  unique', 'unique'),
    ('Article.1', ' </a> Article.1', '.', 'Article.1', '1'),
    ('1er', 'rticle </a>1er', '.', 'rticle 1er', '1'),
    ('.49', 'Art.</a> .49', '.', 'Art. .49', '49'),
    ('33terties', 'Art.</a> 33terties', '.', 'Art. 33terties', '33terties'),
    ('12Le', 'Art.</a> 12Le', '.', 'Art. 12Le', '12le'),
    ('22/bis', 'Art.</a> 22/bis', '.', 'Art. 22/bis', '22%2Fbis'),
    ('7//5', 'Art.</a> 7//5', '.', 'Art. 7//5', '7%2F%2F5'),
    ('37semel', 'Art.</a> 37semel', ' et vicies.', 'Art. 37semel et vicies', '37semeletvicies'),
    ('61', 'Art.</a> <a href="#x">61</a>', '.1er.', 'Art. 61', '61'),
    ('174', 'Art.</a> <a href="#x">174</a>', '.1°.', 'Art. 174', '174'),
    ('35ter', 'Art.</a> <a href="#x">35ter</a>', '.L ', 'Art. 35ter', '35ter'),
    ('M', 'Article </a> M', '. 9 AVRIL 2025.', 'Article  M', 'm'),
    ('1', 'Article </a>1<sup>er</sup>', '.', 'Article 1er', '1'),
    ('2', 'Art.</a> <a href="#x">2.3.88</a>', '.', 'Art. 2.3.88', '2.3.88'),
])
def test_more_published_forms(ident, label, tail, raw, key):
    n, = read(f'<a name="Art.{ident}">{label}{tail} Suite.')
    assert (n['label_source'], n.get('label_raw'), n['ext']['label_key']) == ('publisher_markup', raw, key)


def test_unprinted_number_publisher_fragment_only():
    n, = read('<a name="Art.11"></a> <a href="#Art.12"> Art.</a>. Texte.')
    assert n['label_source'] == 'publisher_markup' and n['label_raw'] == 'Art.11'
    assert n['ext']['label_key'] == '11'


def test_anchor_follows_tail_or_heading():
    second = '<a name="Art.2">Art.</a> 2. Deux.'
    for title in ('', '<a name="LNK0001">CHAPITRE Ier.</a> - Deux '):
        rows = read('Art. 1. Un.\n\n' + (title or 'Suite.') + second)
        assert rows[-1]['literal'] == second and rows[-1]['label_source'] == 'publisher_markup'
        if title:
            assert rows[-2]['kind'] == 'heading'
        else:
            assert rows[0]['literal'].endswith('Suite.')


def test_opening_before_circular_divisions():
    rows = read('# Circulaire\n\n### Objet\n\nTexte initial.\n\nChapitre 1er. - Dispositions\n\n'
                'Suite.\n\nChapitre 2. - Principes\n\nFin.')
    assert [(n['kind'], n['literal']) for n in rows[:3]] == [
        ('heading', '# Circulaire'), ('heading', '### Objet'), ('provision', 'Texte initial.')]
    assert rows[2]['ext']['label_key'] == 'text'


def test_title_only_before_circular_divisions():
    rows = read('# Règlement\n\nChapitre 1er. - Dispositions\n\nSuite.\n\nChapitre 2. - Principes\n\nFin.')
    assert [n['literal'] for n in rows if n['kind'] == 'provision'] == ['Suite.', 'Fin.']
    assert rows[0]['kind'] == 'heading'


@pytest.mark.parametrize('marker', ['(supprimé)', '(vervallen)', '(aufgehoben)'])
def test_toc_with_reserved_number(marker):
    rows = read(f'Partie 4 Titres 4.3 Premier 4.4 {marker} 4.5 Deuxième 4.6 Troisième\n\nArt. 1. Texte.')
    assert [n['literal'] for n in rows if n['kind'] == 'heading'] == [
        'Partie 4 Titres', '4.3 Premier', '4.4 ' + marker, '4.5 Deuxième', '4.6 Troisième']


@pytest.mark.parametrize('stem', ['art-005', 'art-007-bis', 'art-022-ter', 'disp-trans-01'])
def test_article_file_stem_provenance(stem):
    from compiler.frontends.multilang import adapter, be_art, idkeys
    leaf = stem + '.md'
    label, = be_art.act_keys('verfassung', [leaf])
    out = {}
    adapter.emit(out, 'BE', 'verfassung/' + leaf, b'Text.', idkeys, 'test', 'verfassung', label)
    p, = [n for n in out['node'] if n['kind'] == 'provision']
    assert (p['label_source'], p.get('label_raw'), p['ext']['label_key']) == ('file_name', stem, 'file:' + stem)


@pytest.mark.parametrize('amounts', [
    '300.000 EUR\n\n300.000 EUR',
    '10.000 EUR\n\n10.500 EUR',
    '100.250 BEF\n\n100.500 BEF',
    '1.2 Exemplaire\n\n1.2 Exemplaire',
])
def test_table_cells_are_not_sequential_titles(amounts):
    rows = read('Art. 1. Texte.\n\nANNEXE\n\nBUDGET\n\n' + amounts + '\n\nVersement.')
    assert not any(n['kind'] == 'heading' and n['literal'][0].isdigit() for n in rows)


@pytest.mark.parametrize('verb', ['Erlässt:', 'Erläßt:'])
def test_recital_before_german_formula(verb):
    lead = 'In der Erwägung, dass dies notwendig ist,'
    rows = read(lead + ' ' + verb + ' Artikel 1 - Der Erlass ist aufgehoben.')
    assert [(n['kind'], n['literal']) for n in rows[:2]] == [('recital', lead), ('enacting_words', verb)]
    assert rows[2]['kind'] == 'provision'
