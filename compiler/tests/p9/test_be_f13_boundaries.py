"""F13 (18 Dec 2026), V10's classes at 58e1e8e5: a Markdown title after the execution article opens the
annex the act cites; quoted replacement articles that repeat the act's next numbers stay quoted when the
act's own next article follows the closing mark; a deliberation's "Article N :" items in the preamble are
recitals, and a quotation opened in the recitals ends before the enacting formula; a table row naming an
annex is a cell, not an annex title."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

from compiler.frontends.multilang import adapter as A
from compiler.frontends.multilang import labels as L


def nodes(text):
    data = text.encode()
    return data, A._be_text('t', 'root', sha256(data).hexdigest(), data, text, 'fr',
                            {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                            {'_seen': {}}, SimpleNamespace(node_key=lambda t, p: str(p)), Counter())


def rows(text):
    data, ns = nodes(text)
    return [(n['kind'], n.get('label_raw'), n['parent_key'],
             data[n['segments'][0][1]:n['segments'][-1][2]].decode().strip()) for n in ns]


EXEC_MD = ('### Artikel 1.\n\nAan de graden wordt de weddeschaal verbonden die als bijlage bij dit besluit is gevoegd.\n\n'
           '### Artikel 2.\n\nDe Vlaamse minister bevoegd voor tewerkstellingsbeleid is belast met de uitvoering van dit besluit.\n\n'
           '### Deel 1\n\nDERDE ARBEIDSCIRCUIT\n\n0101\n\n|\n\nDAC/10-1\n\n|\n\n### Tabel 1\n\nGraad\n\n|\n\nOmschrijving\n\n|')


def test_markdown_title_after_execution_article_opens_the_annex():
    # 1995036053: "### Deel 1", "### Tabel 1" after Artikel 5 (execution) are the annex, not its text
    r = rows(EXEC_MD)
    art2 = next(t for k, lab, _, t in r if lab == 'Artikel 2')
    assert art2.endswith('uitvoering van dit besluit.')
    assert ('heading', None, 'root', '### Deel 1') in [(k, lab, p, t) for k, lab, p, t in r]
    assert any(k == 'annex' and t.startswith('DERDE ARBEIDSCIRCUIT') for k, _, _, t in r)


def test_markdown_title_before_the_next_article_stays():
    # the act's own next article after the title: the execution article is not the last one
    text = EXEC_MD.replace('### Tabel 1', '### Artikel 3.\n\nDit besluit treedt in werking.\n\n### Tabel 1')
    zn = L.zones(text.split('\n'))
    assert not any(z.startswith('ann:') for z in zn)


def test_report_title_after_execution_article_is_no_annex():
    text = EXEC_MD.replace('### Deel 1', '### Advies 79.171/4 van de Raad van State')
    zn = L.zones(text.split('\n'))
    i = text.split('\n').index('### Advies 79.171/4 van de Raad van State')
    assert not zn[i].startswith('ann:')


def test_table_row_naming_an_annex_is_a_cell():
    # 2025005435: "Bijlage 3, 3.3, zesde lid, 4° |" and "Bijlage VII |" are rows of the attached list
    lines = ['### Artikel 6.', '', 'Het niet voldoen aan de volgende verplichtingen: |', '51, eerste lid |',
             'Zangwedstrijden worden gemeld. |', '', 'Bijlage 3, 3.3, zesde lid, 4° |', 'Voor de vallen gelden: |',
             '', 'Bijlage VII |', 'GEGEVENS |']
    assert L.zones(lines) == [''] * len(lines)
    assert L.zones(['Art. 1. Tekst.', '', 'Bijlage 1', '', 'Tabel']) == ['', '', 'ann:1', 'ann:1', 'ann:1']


REPLACED = ('Article 1. Les articles 1 à 3 de l\'arrêté royal du 7 avril 1995 sont remplacés par les dispositions suivantes:\n'
            '"Article 1, § 1. Le cadre du Secrétariat général est fixé comme suit:\n\nNiveau 1\n\n'
            'Secretaire general ........ 1\n\n### II. Administration de la trésorerie.\n\n'
            'Art. 2.\n§ 1. Le cadre de l\'Administration de la trésorerie est fixé comme suit:\n\nNiveau 1 ........ 1\n\n'
            '### III. Monnaie royale.\n\nArt. 3. § 1. Le cadre de la Monnaie Royale est fixé comme suit:\n\n'
            'Chef d\'atelier ........ 3".\n\n'
            'Art. 2. A l\'article 4 du même arrêté, les mots "Technicien 6" sont remplacés.\n\n'
            'Art. 3. Le présent arrêté entre en vigueur le 1er juillet 1995.')


def test_quoted_articles_repeating_the_next_numbers_stay_quoted():
    # 1996003378: "Art. 2." and "Art. 3." inside the quotation, then the act's own Art. 2 and Art. 3
    top = [(lab, t[:12]) for k, lab, p, t in rows(REPLACED) if k == 'provision' and p == 'root']
    assert top == [('Article 1', 'Article 1. L'), ('Art. 2', 'Art. 2. A l\''), ('Art. 3', 'Art. 3. Le p')]


def test_next_number_without_repeat_still_ends_the_quotation():
    # no repeat of "Art. 2." after the closing mark: the act's own Art. 2 ends the text (unchanged)
    text = REPLACED.replace('Art. 2. A l\'article 4 du même arrêté, les mots "Technicien 6" sont remplacés.\n\n', '')
    text = text.replace('Art. 3. Le présent', 'Art. 4. Le présent')
    lines = text.split('\n')
    i = next(k for k, x in enumerate(lines) if x.startswith('"Article 1, § 1.'))
    assert not L._lead_closes(lines, L.zones(lines), i, 1)


DELIB = ('2 MAI 2024. - Arrêté du Gouvernement arrêtant le plan\n\nLe Gouvernement,\n\n'
         'Vu l\'avis de la commune : « LE CONSEIL, réuni en séance publique,\n\nVu l\'arrêté ;\n\nDécide :\n\n'
         'Article 1 : D\'envoyer cet avis au gouvernement.\n\n'
         'Article 2 : La présente délibération sera transmise à l\'autorité de tutelle. » XI. Avis de la Commission : « 1. AVIS\n\n'
         'Le plan vise à densifier la zone « Défense.\n\nVu l\'avis de l\'Inspecteur des Finances ;\n\n'
         'Sur la proposition du Ministre ;\n\nAprès délibération, Arrête :\n\n'
         'Article 1er. Le plan est arrêté.\n\nArt. 2. Le plan entre en vigueur.\n\nArt. 3. Le Ministre est chargé de l\'exécution du présent arrêté.')


def test_deliberation_items_in_the_preamble_are_recitals():
    # 2024006603: the commune's "Article 1 :" and "Article 2 :" are not the decree's articles, and an
    # opinion quoted in the recitals whose marks never close ends before "Arrête :"
    top = [(lab, p) for k, lab, p, t in rows(DELIB) if k == 'provision']
    assert top == [('Article 1er', 'root'), ('Art. 2', 'root'), ('Art. 3', 'root')]


def test_colon_articles_after_the_formula_stay():
    text = DELIB.replace('Article 1er. Le plan est arrêté.', 'Article 1 : Le plan est arrêté.')
    top = [lab for k, lab, p, t in rows(text) if k == 'provision' and p == 'root']
    assert top[-3:] == ['Article 1', 'Art. 2', 'Art. 3']


def test_replaced_chapter_after_vervangen_door_is_quoted():
    # 2018010451: '... wordt vervangen door:' then '"HOOFDSTUK VI/1. - ...' and 'Art. 7/1.' up to '".'
    text = ('### Artikel 3.\n\nHoofdstuk VI/1 van het ministerieel besluit van 11 maart 2008 betreffende de opleidingen, '
            'dat bestaat uit artikel 7/1, wordt vervangen door:\n\n"HOOFDSTUK VI/1. - Erkenning van de exameninstellingen\n\n'
            'Art. 7/1. Om erkend te worden dient de instelling een aanvraag in.\n\nHet agentschap doet uitspraak over de aanvraag.".\n\n'
            '### Artikel 4.\n\nDit besluit treedt in werking.')
    top = [(lab, p) for k, lab, p, _ in rows(text) if k == 'provision']
    assert ('Art. 7/1', 'root') not in top and ('Artikel 4', 'root') in top


def test_replaced_section_title_on_the_formula_line_opens_the_quotation():
    # 1999009733: '... remplacée par les dispositions suivantes : "Section II. - Traducteurs et interprètes.'
    text = ('Article 1er.La section II du Règlement est remplacée par les dispositions suivantes : "Section II. - Traducteurs.\n\n'
            'Art. 5. Les traductions sont payées par page.\n\nArt. 6. Par page traduite, il est alloué 10 francs".\n\n'
            'Art. 2. Le présent arrêté entre en vigueur le 1er juillet 1999.')
    top = [lab for k, lab, p, _ in rows(text) if k == 'provision' and p == 'root']
    assert top == ['Article 1er', 'Art. 2']


def test_mistyped_closer_after_a_sentence_closes_the_quotation():
    # 2002035850: '... cette autre fonction est exercée.«' ends the inserted section
    stack = L._marks('Art. 71. La partie XIV est complétée par une section : « Section 3. Le membre est exercée.«', [])
    assert stack == []
    assert L._marks('Le titre est remplacé par « Subventions «', []) == ['»']


def test_annex_on_the_signer_line_leaves_the_signature():
    # 2024204535: "W. BORSUS Annexe Annexe à l'arrêté ministériel du 17 avril 2024 ..."
    text = ('Article unique. L\'annexe 3 est remplacée par l\'annexe jointe au présent arrêté.\n\nNamur, le 17 avril 2024.\n\n'
            'W. BORSUS Annexe Annexe à l\'arrêté ministériel du 17 avril 2024 remplaçant l\'annexe n°3 ' + 'tableau ' * 40 + '\n')
    kinds = [(k, t[:12]) for k, _, _, t in rows(text)]
    assert ('annex', 'Annexe Annex') in kinds
    assert any(k == 'signature' and t.endswith('W. BORSUS') for k, _, _, t in rows(text))


def test_lettered_title_after_a_is_a_caption():
    # 2002012598: "B. Prépension à mi-temps à l'âge de 55 ans" after "CHAPITRE III. - Dispositions A. ..."
    text = ('CHAPITRE III. - Dispositions A. Prépension conventionnelle à 58 ans\n\nArt. 3. § 1er. Le régime existant reste en vigueur.\n\n'
            'B. Prépension à mi-temps à l\'âge de 55 ans\n\nArt. 4. § 1er. Le régime existant est prolongé.')
    assert ('heading', None, 'root', 'B. Prépension à mi-temps à l\'âge de 55 ans') in rows(text)
