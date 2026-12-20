"""BE structural boundaries: long annexes, closings and divisions."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

import pytest
from compiler.frontends.multilang.adapter import _be_text
from compiler.frontends.multilang import labels as L


def nodes_of(text):
    data = text.encode()
    return data, _be_text('t', 'root', sha256(data).hexdigest(), data, text, 'fr',
                          {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                          {'_seen': {}}, SimpleNamespace(node_key=lambda t, p: str(p)), Counter())


def leaves(text):
    data, nodes = nodes_of(text)
    return [(n['kind'], data[a:b].decode()) for n in nodes for _, a, b, _ in n['segments']]


def kind_of(text, needle):
    return [k for k, t in leaves(text) if needle in t]


HEAD = "Le Ministre,\n\nVu la loi du 1er mars 1999;\n\nArrête :\n\nArticle 1er. A.\n\nArt. 2. Le Ministre est chargé de l'exécution du présent arrêté.\n\n"
BODY2 = 'Annexe 2 Temps maximal de conduite ' + 'les durées sont fixées comme suit ' * 18
BODY3 = 'Annexe 3 Attestation ' + 'le soussigné déclare que ' * 22


def test_long_annex_line_after_signature_opens_annex():
    t = HEAD + 'Donné à Bruxelles, le 3 mars 2002.\n\nPar le Roi : Le Ministre, X\n\n' + BODY2 + '\n\n' + BODY3
    assert kind_of(t, 'Annexe 2 Temps') == ['annex']
    assert kind_of(t, 'Annexe 3 Attestation') == ['annex']
    assert kind_of(t, 'Par le Roi') == ['signature']
    assert 'Annexe' not in [x for k, x in leaves(t) if k == 'provision'][-1]


def test_long_annex_line_after_minister_line_ends_article():
    t = HEAD + "La Ministre de l'Emploi, Mme X\n\n" + BODY2
    assert kind_of(t, 'Annexe 2 Temps') == ['annex']


def test_annex_line_after_bare_article_head_is_article_text():
    t = HEAD + "### Artikel 5.\n\n" + "Bijlage 1 bij het besluit van 3 maart 2002 wordt vervangen door " + "de tekst " * 30
    assert kind_of(t, "Bijlage 1 bij") == ["provision"]


def test_annex_line_after_quotation_intro_stays_quoted():
    lines = ["Arrête :", "", "Article 1er. Les annexes sont remplacées comme suit :", "",
             "« Annexe 1 " + "modèle de formulaire " * 12 + "»", "", "Art. 2. B."]
    zn = L.zones(lines)
    assert not zn[4].startswith("ann:")


@pytest.mark.parametrize('line', ['Bruxelles, le 1er décembre 2016.', 'Par le Collège : La Présidente du Collège, Mme X',
                                  "Vu pour être annexé à l'arrêté royal du 10 février 2000."])
def test_signature_ends_article(line):
    t = HEAD + line + "\n\nLa Ministre, Mme X\n\nAnnexe à l'arrêté du 1er décembre 2016\n\nArticle 1er. C."
    assert kind_of(t, line) == ['signature']


def test_definition_stays_in_article():
    t = HEAD + "Par le Gouvernement, on entend le Gouvernement wallon.\n\nArt. 3. C."
    assert kind_of(t, "on entend") == ["provision"]


def test_division_title_after_closing_quote():
    t = ("Arrête :\n\nArt. 66. Dans le même arrêté, il est inséré un article 36undecies rédigé comme suit : «\n\n"
         "Art. 36undecies. Le montant est fixé à 10 euros. » Sous-section 2. - Soins dentaires des enfants\n\n"
         "Art. 67. D.")
    assert kind_of(t, "Sous-section 2. - Soins dentaires") == ["heading"]
    assert kind_of(t, "36undecies. Le montant") == ["provision"]
    _, nodes = nodes_of(t)
    assert next(n for n in nodes if n["kind"] == "heading")["parent_key"] == "root"
    assert [n["parent_key"] for n in nodes if n["kind"] == "provision"][1] != "root"


def test_arrete_with_chapter_on_one_line():
    t = ("Le Gouvernement de la Communauté française, Vu le décret du 3 juillet 1991; Arrête : "
         "CHAPITRE 1er. - Organisation de l'alternance\n\nArticle 1er. A.\n\nArt. 2. B.")
    lv = leaves(t)
    assert lv[1] == ('enacting_words', 'Arrête :')
    assert lv[2] == ('heading', "CHAPITRE 1er. - Organisation de l'alternance")


def test_chapters_without_article_heads():
    t = ('Circulaire.\n\nChapitre 1er. - Dispositions communes Section 1re. - Objet\n\nObjet.\n\n'
         'Chapitre 2. - Autres dispositions\n\nTexte.\n\nAnnexe 2 : Modèle\n\n' + BODY3)
    assert kind_of(t, 'Dispositions communes') == ['heading']
    assert kind_of(t, 'Autres dispositions') == ['heading']
    assert kind_of(t, 'Annexe 3') == ['annex']


def test_heading_inside_outer_quote_not_detached():
    t = ('Art. 3. Le texte est remplacé comme suit : «\n\nArt. 4. Le mot « autre » Section 2. - Exemple\n\n'
         'Art. 5. Dernière disposition. »\n\nArt. 4. Fin.')
    _, nodes = nodes_of(t)
    assert not any(n['kind'] == 'heading' and n['parent_key'] == 'root' for n in nodes)


@pytest.mark.parametrize('line', ['Section 2. - Mesures générales', 'Onderafdeling 1 - Toepassing'])
def test_unquoted_section_ends_article(line):
    assert kind_of(HEAD + line + '\n\nArt. 3. C.', line) == ['heading']


def test_section_in_running_sentence_stays_in_article():
    line = 'Section 2 du titre IV est abrogée.'
    assert kind_of(HEAD + line + '\n\nArt. 3. C.', line) == ['provision']


def test_long_annex_after_intro():
    lines = ['Arrête :', 'Art. 1er. Les annexes sont remplacées comme suit :', '', BODY2]
    assert not L.zones(lines)[3].startswith('ann:')


def test_circular_glued_chapter_section_and_prose():
    t = ('Circulaire relative aux annonces.\n\n'
         'Chapitre II. - Organisation Section 1re. - Introduction Les autorités publient ' + 'les avis ' * 52 +
         '.\n\nSection 2. - Publicité Les autorités publient ' + 'les annonces ' * 40 + '.\n\n' + BODY2)
    data, nodes = nodes_of(t)
    assert kind_of(t, 'Chapitre II.') == ['heading']
    assert kind_of(t, 'Introduction') == ['heading']
    assert kind_of(t, 'Les autorités') == ['provision', 'provision']
    assert kind_of(t, 'Annexe 2') == ['annex']
    assert [v for k, v in leaves(t) if k == 'heading'] == [
        'Chapitre II. - Organisation', 'Section 1re. - Introduction', 'Section 2. - Publicité']
    assert len({n['ext']['provision_candidate'] for n in nodes if n['kind'] == 'provision'}) == 3
    end = 0
    for n in nodes:
        _, a, b, _ = n['segments'][0]
        assert end <= a < b and not data[end:a].strip()
        end = b
    assert not data[end:].strip()


def test_chapter_mention_alone_does_not_divide_text():
    t = 'Une référence au\n\nChapitre XI du présent titre.'
    assert leaves(t) == [('provision', t)]


@pytest.mark.parametrize('title', [
    'Section 5. - Spécifications techniques et normes',
    'Section VII. - Conditions d’octroi de l’intervention majorée',
    'Section II - Obligation annuelle de notification des données de\n\nplanification',
    'CHAPITRE 1er. - Règles générales', 'CHAPITRE Ier. - Principes',
    'Sous-section Ire - Champ', 'TITRE III. - Effets',
    'Onderafdeling 1 – Toepassing', 'Abschnitt IV — Zulassung',
])
def test_final_division_glued_to_sentence(title):
    text = 'Art. 5. La pièce est transmise par voie électronique.'
    assert leaves(text + ' ' + title + '\n\nArt. 6. A.') == [
        ('provision', text), ('heading', title), ('provision', 'Art. 6. A.')]


def test_contiguous_hierarchy_and_markdown_wrap():
    caps = ['CHAPITRE X. - Dispositions particulières', 'Section Ire. - Règles',
            'Sous-section 2. - Conditions']
    p = 'Art. 1. Fin.'
    assert leaves(p + ' ' + ' '.join(caps) + '\n\nArt. 2. A.')[1:-1] == [('heading', x) for x in caps]
    t = '### CHAPITRE VI. - Mesures de protection\n\nsanitaire'
    assert kind_of(p + '\n\n' + t + '\n\nArt. 2. A.', 'sanitaire') == ['heading']


@pytest.mark.parametrize('tail', [
    'Sont fixés au CHAPITRE 2. - Conditions.',
    'La mention « Section 2. - Conditions » est supprimée.',
    'Il est écrit : « Fin. Section 2. - Conditions ».',
    'Fin. Section 2 du présent acte.',
])
def test_no_detachment_on_reference_or_index(tail):
    assert kind_of('Art. 1. ' + tail + '\n\nArt. 2. B.', 'Section' if 'Section' in tail else 'CHAPITRE') == ['provision']


def test_glued_article_not_relabelled_as_heading():
    text = 'Art. 1. A. Section 2. - Mesurages Art. VI.3-17.- Le contrôle est effectué.'
    assert kind_of(text, 'contrôle') == ['provision']


def test_toc_leaders_not_a_detached_heading():
    assert 'heading' not in kind_of('Art. 1. Index. Section 2. - Conditions .... 14\n\nArt. 2. B.', 'Conditions')


def test_glued_code_article_after_division():
    text = ('Art. VI.3-16.- Surveillance. CHAPITRE VI. - Mesurages Art. VI.3-17.- Le contrôle est effectué.\n\n'
            'Art. VI.3-18.- Les données sont enregistrées.')
    assert leaves(text)[1:3] == [('heading', 'CHAPITRE VI. - Mesurages'),
                                 ('provision', 'Art. VI.3-17.- Le contrôle est effectué.')]
