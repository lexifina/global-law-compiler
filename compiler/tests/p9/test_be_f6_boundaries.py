"""F6 (18 Dec 2026): successor articles behind Justel no-break separators, captions printed before an
article, printed annex labels, the sign-off at the end of the last provision."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

from compiler.frontends.multilang import adapter as A


def nodes(text):
    data = text.encode()
    return data, A._be_text('t', 'root', sha256(data).hexdigest(), data, text, 'fr',
                            {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                            {'_seen': {}}, SimpleNamespace(node_key=lambda t, p: str(p)), Counter())


def rows(text):
    data, ns = nodes(text)
    return [(n['kind'], n.get('label_raw'), data[n['segments'][0][1]:n['segments'][-1][2]].decode().strip())
            for n in ns]


def test_nbsp_separated_successor_articles():
    nb = '\xa0\xa0'
    text = ('Arrête :\n\nArt. 1er. Le service est créé.' + nb + 'Art. 2. § 1er. Le service propose les mesures.'
            + nb + 'Il exécute la politique.' + nb + 'Art. 3. Le service dispose de crédits.' + nb
            + 'Art. 5. Ce renvoi reste dans l\'article 3.\n\nDonné à Bruxelles, le 2 mai 2024.')
    provs = [(lab, t) for k, lab, t in rows(text) if k == 'provision']
    assert [lab for lab, _ in provs] == ['Art. 1er', 'Art. 2', 'Art. 3']
    assert provs[1][1].endswith('Il exécute la politique.')
    assert provs[2][1].endswith("reste dans l'article 3.")       # not the exact successor: stays


def test_nbsp_inside_quotation_is_not_split():
    nb = '\xa0\xa0'
    text = ('Arrête :\n\nArt. 1er. L\'article 4 est remplacé par ce qui suit : « Le texte.' + nb
            + 'Art. 2. Texte cité. »\n\nArt. 2. Le présent arrêté entre en vigueur.')
    assert [lab for k, lab, _ in rows(text) if k == 'provision'] == ['Art. 1er', 'Art. 2']


def test_dotted_sentence_is_not_a_contents_row():
    text = ('Arrête :\n\nArt. 21. La Commission peut entendre des experts.\n\n'
            'Art. 22. Lors de ses travaux et de ses délibérations, la Commission se réfère notamment au Code de '
            'bonnes pratiques, aux rapports biennaux fournis par les entreprises, aux rapports d\'inspection, etc....\n\n'
            'Art. 23. Le présent arrêté entre en vigueur.')
    assert [lab for k, lab, _ in rows(text) if k == 'provision'] == ['Art. 21', 'Art. 22', 'Art. 23']
    toc = ('Arrête :\n\nArt. 1er. Objet.\n\nArt. 2. Définitions générales applicables à toutes les dispositions '
           'du présent arrêté et de ses annexes . . . . . . . . . . . . . . . . . 12\n\nArt. 3. Fin.')
    assert 'Art. 2' not in [lab for k, lab, _ in rows(toc) if k == 'provision']


def test_run_of_empty_articles_in_sequence():
    body = 'Art. 11.\n\nLes fonctions sont exercées par un magistrat.\n\n'
    body += ''.join('Art. %d.\n\n' % n for n in range(12, 16))
    body += 'Art. 16. Le juge statue.'
    labs = [lab for k, lab, _ in rows('Arrête :\n\n' + body) if k == 'provision']
    assert labs == ['Art. 11'] + ['Art. %d' % n for n in range(12, 17)]


def test_caption_before_next_article_is_a_heading():
    text = ('Arrête :\n\nArt. 6. Les services collaborent avec la direction.\n\nMissions des Entités fédérées\n\n'
            'Art. 7. Les services aident les détenus.\n\nDOEL\n\nArt. 8. Le but est fixé.\n\n'
            'Art. 9. Opgeheven bij het decreet.\n\nPour la consultation du tableau, voir image\n\n'
            'Art. 10. Fin.')
    r = rows(text)
    assert ('heading', None, 'Missions des Entités fédérées') in r
    assert ('heading', None, 'DOEL') in r
    assert next(t for k, lab, t in r if lab == 'Art. 6').endswith('la direction.')
    # a publisher's image note stays with the article that it belongs to
    assert next(t for k, lab, t in r if lab == 'Art. 9').endswith('voir image')


def test_bare_label_line_keeps_its_text():
    text = 'Arrête :\n\nArt. 4.\n\nOpgeheven\n\nArt. 5. Le présent arrêté entre en vigueur.'
    assert ('provision', 'Art. 4', 'Art. 4.\n\nOpgeheven') in rows(text)


def test_printed_annex_label():
    body = ('Les données minimales suivantes sont enregistrées dans le registre tenu par le responsable du site '
            'de production, mises à jour chaque année et communiquées au service compétent sans délai. ') * 4
    text = ('Arrête :\n\nArt. 1er. Les annexes sont jointes.\n\nDonné à Bruxelles, le 3 mai 2003.\n\nALBERT\n\n'
            'Par le Roi :\n\nLe Ministre, J. TAVERNIER\n\nAnnexe 1re 1. DONNEES REQUISES ' + body.strip()
            + '\n\nVu pour être annexé à Notre arrêté du 3 mai 2003.')
    data, ns = nodes(text)
    assert [n.get('label_raw') for n in ns if n['kind'] == 'annex'] == ['Annexe 1re']


def test_signoff_at_end_of_last_provision():
    text = ('Arrête :\n\nArt. 1er. La circulaire est applicable.\n\nArt. 2. Elle entre en vigueur.\n\n'
            'Bruxelles, le 26 septembre 2008.\n\nLe Ministre de la Justice,\n\nJ. VANDEURZEN')
    r = rows(text)
    assert r[-1][0] == 'signature' and r[-1][2].startswith('Bruxelles, le 26 septembre 2008.')
    assert r[-2] == ('provision', 'Art. 2', 'Art. 2. Elle entre en vigueur.')
