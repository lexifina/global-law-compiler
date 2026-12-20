"""A dated execution block, appended act, or annex is not operative article text."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

import pytest
from compiler.frontends.multilang import adapter as A


def parts(text):
    data = text.encode()
    nodes = A._be_text('t', 'root', sha256(data).hexdigest(), data, text, 'fr',
                       {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                       {'_seen': {}}, SimpleNamespace(node_key=lambda t, p: str(p)), Counter())
    result = []
    end = 0
    for n in nodes:
        for _, a, b, _ in n['segments']:
            assert end <= a < b and not data[end:a].strip()
            result.append((n['kind'], data[a:b].decode(), n['parent_key']))
            end = b
    assert not data[end:].strip()
    return result


@pytest.mark.parametrize('date', [
    'Donné à Bruxelles, le 30 mai 2001.', 'Donné à Bruxelles le 1er mai 2001.',
    'Gegeven te Brussel, 30 mei 2001.', 'Gegeben zu Brüssel, den 12. August 2001.',
])
def test_date_after_unclosed_replacement(date):
    text = ('Art. 1. Le texte est remplacé par : «\n\nArt. 30. Texte inséré.\n\n'
            'Art. 4. Le ministre est chargé du présent arrêté.\n\n' + date)
    assert parts(text)[-1] == ('signature', date, 'root')


def test_real_closing_quote():
    txt = 'Art. 1. Le modèle est remplacé par : «\n\nArt. 3. Modèle.\n\nDonné à Bruxelles, le 30 mai 2001.\n\n».'
    assert not any(k == 'signature' for k, _, _ in parts(txt))


def test_early_sign_and_midline_annex():
    article = 'Art. 2. Notre Ministre est chargé de l’exécution du présent arrêté.'
    sign = 'Donné à Bruxelles, le 1 mars 2004.\n\nPar le Roi : […]'
    annex = 'Bijlage 1 - Annexe 1 MINISTERIUM DES INNERN\n\nDer König und Wir sanktionieren es:'
    body = 'Artikel 1 - Das Gesetz gilt.'
    rows = parts('\n\n'.join([article, sign, annex + ' ' + body]))
    assert rows[:2] == [('provision', article, 'root'), ('signature', sign, 'root')]
    assert rows[-1] == ('provision', body, 'root')
    assert not any('Bijlage' in x for k, x, _ in rows if k == 'provision')


@pytest.mark.parametrize('formula,body', [
    ('Arrête : ', 'Article unique. Toute personne est habilitée.'),
    ('Arrête :\n\n', 'Article unique. Toute personne est habilitée.'),
    ('Besluit :\n\n', '### Enig.\n\nDe erkenning is geldig.'),
])
def test_sole_article(formula, body):
    sig = 'Donné à Bruxelles, le 17 mars 2012.'
    text = 'Considérant le texte,\n\n' + formula + body + '\n\n' + sig
    rows = parts(text)
    assert [x for k, x, _ in rows if k == 'provision'] == [body]
    assert rows[-1] == ('signature', sig, 'root')


@pytest.mark.parametrize('suffix', ['1decies', '1sedecies', '1sepdecies', '1octadecies', '2undevicies',
                                    '16sexiesdecies', '17quinquiesdecies', '16duodevicies', '16tricies'])
def test_full_suffix(suffix):
    body = '### Artikel ' + suffix + '.\n\nDit geldt.'
    rows = parts('### Artikel 1.\n\nDit geldt.\n\n' + body)
    assert rows[-1] == ('provision', body, 'root')


@pytest.mark.parametrize('sep', [' ', '\n\n'])
def test_report_to_act(sep):
    date = '4 SEPTEMBRE 2023. - Arrêté royal relatif à la procédure'
    text = ('RAPPORT AU ROI\n\nArt. 3. Texte du projet. La date est inconnue.' + sep + date +
            '\n\nVu la loi,\n\nArrête :\n\nArticle 1er. Le présent arrêté entre en vigueur.')
    rows = parts(text)
    assert ('heading', date, 'root') in rows
    assert [x for k, x, _ in rows if k == 'provision'][0].endswith('inconnue.')


def test_title_reference_inside_body():
    txt = 'Art. 5. Voir « 4 SEPTEMBRE 2023. - Arrêté royal relatif à la procédure ».'
    assert parts(txt) == [('provision', txt, 'root')]


def test_chapter_starts_annex_text_on_same_line():
    txt = ('Annexe\n\nArt. 1. Le diplôme est requis.\n\n'
           'CHAPITRE II. - Diplômes étrangers § 1er - Sont admis les diplômes étrangers.')
    rows = parts(txt)
    assert [x for k, x, _ in rows if k == 'provision'][0].endswith('requis.')
    assert ('heading', 'CHAPITRE II. - Diplômes étrangers', 'root') in rows


def test_quoted_report_citation():
    txt = ('RAPPORT AU ROI\n\nArt. 3. Voir « 4 SEPTEMBRE 2023. - Arrêté royal relatif à la procédure ».\n\n'
           'Vu la loi,\n\nArrête :\n\nArticle 1er. Le présent arrêté entre en vigueur.')
    assert [x for k, x, _ in parts(txt) if k == 'provision'][0].endswith('procédure ».')


@pytest.mark.parametrize('title', [
    'Afdeling 1 Algemene bepalingen',
    'Afdeling 1. Algemene bepalingen',
    'Sous-section II Compétences',
    'TITRE VI - Modalités spéciales du\nprésent Arrêté',
    '### Section 6.',
    '### CHAPITRE III/1. [¹ - Dispositions communes ]¹',
    '### Section IV. [¹ - Accès ]¹',
])
def test_separate_physical_division(title):
    edit = '\n\n----------\n(1)<Inséré par L 2017-07-01>' if '¹' in title else (
        '\n\n<Abrogé par AR 2017-11-20>' if title.endswith('6.') else '')
    rows = parts('Art. 1. Exécution.\n\n' + title + edit + '\n\nArt. 2. Délai.')
    assert rows[0][1] == 'Art. 1. Exécution.'
    assert ('heading', title, 'root') in rows
    assert rows[-1][1] == 'Art. 2. Délai.'


@pytest.mark.parametrize('text', [
    'Afdeling 2.2.3 wordt opgeheven.',
    'Sous-section II du chapitre 2 est remplacée.',
    'Section 2 La disposition est modifiée.',
    'Promulguons autre chose.',
    'Art. 3. Tarif ................... 42',
])
def test_not_a_physical_division(text):
    body = 'Art. 1. Modification.\n\n' + text
    assert parts(body + '\n\nArt. 2. Délai.')[0][1] == body


def test_quoted_heading_before_quoted_article():
    intro = 'Art. 1. Le chapitre est remplacé par : «'
    rows = parts(intro + '\n\nSection 15 - Gestion\n\nArt. 3. Délai. »')
    assert rows[0][1] == intro
    assert rows[1][:2] == ('heading', 'Section 15 - Gestion')
    assert rows[1][2] == rows[2][2] != 'root'


def test_next_annex_amendment_after_unclosed_quote():
    rows = parts('Art. 5. Le texte est remplacé par : «\n\nArt. 20. Texte inséré.\n\n'
                 'Art. 6. Dans le même Code, l’annexe 18 est remplacée par la présente annexe.\n\n'
                 'Art. 7. Le ministre est chargé du présent arrêté.\n\nDonné à Bruxelles, le 30 mai 2001.\n\n'
                 'Par le Roi :\n\n(1) Texte cité ». ».')
    assert rows[-1][0] == 'signature'
    assert rows[-1][2] == 'root'
    assert next(p for _, t, p in rows if t.startswith('Art. 6.')) == 'root'


@pytest.mark.parametrize('label', ['ANNEX II', 'ANNEXE A.', 'Annexe B'])
def test_long_annex_after_dateline(label):
    ann = label + ' Tarifs ' + 'A. Liste des prix. ' * 40
    rows = parts('Art. 1. Texte.\n\nDonné à Bruxelles, le 30 mai 2001.\n\n' + ann)
    assert rows[-1] == ('annex', ann, 'root')


def test_flat_instrument_followed_by_annex():
    rows = parts('Disposition.\n\n### Bijlage\n\nTarief per uur.')
    assert rows[0] == ('provision', 'Disposition.', 'root')
    # review ruling (18 Dec): the annex caption after the instrument is an annex node
    assert rows[1:] == [('annex', '### Bijlage', 'root'), ('annex', 'Tarief per uur.', 'root')]


def test_article_with_two_dotted_form_fields():
    rows = parts('Art. 6. Texte.\n\nArt. 7. Versements au compte ..........., auprès de la banque ..........\n\n'
                 'Art. 8. Texte.')
    assert rows[1][1].startswith('Art. 7.')


@pytest.mark.parametrize(('title', 'article'), [
    ('TITRE 2 MESURES', 'Article VI.2-1.- Le présent titre règle le contrôle.'),
    ('Section 12 SPF Justice', 'Art. 2.12.1 § 1 Les crédits sont répartis.'),
    ('Part I. - General Provisions', 'Article 1 Scope 1. The provisions apply to transport.'),
])
def test_compound_under_division(title, article):
    ns = parts(f'Art. 1. Texte.\n\n{title} {article}\n\nArt. 3. Fin.\n')
    assert [(k, t) for k, t, _ in ns[1:3]] == [('heading', title), ('provision', article)]


@pytest.mark.parametrize('body', [
    '### Titre II. - Dispositions.\n\n### CHAPITRE 1er.\n\n<Abrogé par AR 2025-02-17, art. 1.>',
    "### TITRE III. - Administration.\n\nA. Conseil d'administration.",
    '### CHAPITRE I. - Budget.\n\n(Tableau A).\n\n§ 1. Engagements.',
    '### CHAPITRE IX. - Conseil.\n\n### CHAPITRE IX. (Région Wallonne)\n\n[¹ - Le Conseil wallon.]¹*\n'
    '\n----------\n\n(1)<DRW 2015-01-22, art. 1>\n\n### CHAPITRE IX. REGION_DE_BRUXELLES-CAPITALE.\n'
    '\n*[¹ - Le Conseil bruxellois.]¹\n\n----------\n\n(1)<ORD 2016-03-24, art. 2>',
])
def test_headed_division_then_annotations(body):
    ns = parts(f'Art. 1. Texte.\n\n{body}\n\nArt. 2. Fin.\n')
    assert ns[0][:2] == ('provision', 'Art. 1. Texte.')
    assert [t for k, t, _ in ns if k == 'heading' and t.startswith('###')] == [
        x for x in body.splitlines() if x.startswith('###')]


def test_lowercase_numbered_markdown_annex():
    ns = parts('Artikel 18. Tekst.\n\n### bijlage 1.\n\nEnige bijlage bij het besluit.\n\n'
               'Hoofdstuk XX. Gegevens\n\nRecordtype A.\n')
    assert ns[0][:2] == ('provision', 'Artikel 18. Tekst.')
    assert ns[1][:2] == ('heading', '### bijlage 1.')


@pytest.mark.parametrize('close', ['', '\n\n»'])
def test_numeric_table_ends_replacement_before_effective_date(close):
    ns = parts("Art. 2. L'article 3 est remplacé par ce qui suit : «\n\nArt. 3. Tableau.\n\n"
               f"TOTAL TOTAAL 4,81{close}\n\nArt. 3. Le présent arrêté entre en vigueur demain.\n")
    assert [par == 'root' for k, _, par in ns if k == 'provision'] == [True, False, True]


def test_keep_quoted_final_in_table():
    ns = parts('Art. 2. Il est inséré : «\n\nArt. 3. Tableau.\n\nTOTAL 4,81\n\n'
               'Art. 3. Le présent arrêté entre en vigueur demain. »\n')
    assert [par == 'root' for k, _, par in ns if k == 'provision'] == [True, False, False]


@pytest.mark.parametrize('first', ['Article M.\nEn cause : le recours.', 'Texte.', 'Art. 8. Exemple.'])
def test_published_disposition_outside_article(first):
    ns = parts(f"# 2 mai 2001. - Extrait de l'arrêt n° 45/2001\n\n{first}\n\n"
               'Par ces motifs,\nla Cour\nrejette le recours.\n\nAinsi rendu en langue française.\n')
    assert ns[-2:] == [('note', 'Par ces motifs,\nla Cour\nrejette le recours.', 'root'),
                       ('signature', 'Ainsi rendu en langue française.', 'root')]


@pytest.mark.parametrize('title,tail', [
    ('Arrêté royal', 'la Cour rejette le recours.'),
    ('Arrêt n° 12/2001', "Vu l'absence de précisions."),
])
def test_disposition_needs_title_and_formula(title, tail):
    ns = parts(f'# 2 mai 2001. - {title}\n\nArt. 8. Texte.\n\nPar ces motifs, {tail}\n')
    assert ns[-1][0] == 'provision' and tail in ns[-1][1]


def test_scope_across_markdown_table_in_quoted_replacement():
    text = ('### Artikel 3.\n\nArtikel 2 en 3 worden vervangen door wat volgt :\n\n'
            '"Art. 2. Als maatstaf gelden de volgende waarden :\n' + '5 |\n' * 500 +
            'Art. 3. Als maatstaf gelden andere waarden :\n' + '8 |\n' * 510 +
            '\n### Artikel 4.\n\nSlotbepalingen.')
    rows = A.L.segment_ex(text, 'nl')[0]
    assert [(r['key'], r['scope']) for r in rows] == [
        ('3', []), ('2', ['art:3', 'quote:_1']), ('3', ['art:3', 'quote:_1']), ('4', [])]
    assert [p for k, _, p in parts(text) if k == 'provision'] == ['root', '[1, 1]', '[1, 1]', 'root']


@pytest.mark.parametrize('formula,article', [
    ('De artikelen worden vervangen door wat volgt :', 'Artikel 8. De tekst.'),
    ('Les articles sont remplacés par ce qui suit :', 'Article 8. Le texte.'),
    ('Les articles sont remplacés par ce qui suit :', 'Art. 8. Le texte.'),
])
def test_straight_quote_after_line_break(formula, article):
    text = ('Art. 1. ' + formula + '\n\n" ' + article + '\n\nArt. 9. Texte.".\n\nArt. 2. Texte.')
    ps = [(s, p) for k, s, p in parts(text) if k == 'provision']
    assert [p for _, p in ps] == ['root', '[1, 1]', '[1, 1]', 'root']
    assert ps[1][0] == '" ' + article
    assert ps[2][0].endswith('".')


@pytest.mark.parametrize('formula,tail', [
    ('La définition est la suivante :', '"Art. 2 du décret".'),
    ('Le texte est remplacé par ce qui suit :', '"Une référence à l’article 2".'),
    ('La définition est modifiée.', '"Art. 2. Une citation."'),
    ('De artikelen worden vervangen door wat volgt :', '"Art. 8. Afgebroken tekst.'),
])
def test_unbounded_or_unrelated_straight_mark(formula, tail):
    text = 'Art. 1. ' + formula + '\n' + tail + '\nArt. 2. Texte.'
    assert [p for k, _, p in parts(text) if k == 'provision'] == ['root', 'root']


@pytest.mark.parametrize('n', ['14', '28'])
def test_bare_justel_compound_numbers(n):
    lines = [f'### Artikel {n}duodecies.', f'### {n}ter decies.', f'### {n}quater decies.',
             f'### Artikel {int(n)+1}.']
    text = '\n\n'.join(x + '\n\n§ 1. Tekst.' for x in lines)
    rows, _, _ = A.L.segment_ex(text, 'nl')
    assert [r['key'] for r in rows] == [n + 'duodecies', n + 'terdecies', n + 'quaterdecies',
                                          str(int(n)+1)]
    assert rows[1]['label_raw'] == n + 'ter decies'
    assert [s.splitlines()[0] for k, s, _ in parts(text) if k == 'provision'] == lines


@pytest.mark.parametrize('line', ['### 123.', '28ter decies.', '### 28ter decies. Schema'])
def test_bare_numbers_not_automatically_provisions(line):
    rows, _, _ = A.L.segment_ex('### Artikel 2.\n\nTekst.\n\n' + line, 'nl')
    assert len(rows) == 1


@pytest.mark.parametrize(('label', 'sep'), [('Seul article', '. '), ('Article unique', ' - '),
                                            ('Article unique', ' — '), ('Article unique', '. ')])
def test_inline_unicum_variants(label, sep):
    art = label + sep + 'Le présent arrêté est applicable.'
    ns = parts('Vu le décret, Arrête : ' + art + '\n\nBruxelles, le 3 avril 2020.')
    assert [(k, t) for k, t, _ in ns[1:]] == [('enacting_words', 'Arrête :'), ('provision', art),
                                             ('signature', 'Bruxelles, le 3 avril 2020.')]


def test_no_article_from_citation_of_unique():
    text = 'Vu la décision « Arrête : Article unique - La mesure est prolongée. »'
    assert parts(text) == [('provision', text, 'root')]


def test_unaccented_report_to_enactment():
    text = ('Rapport au Roi\n\nArticle 1er. Observations.\n\nSur la proposition, Nous avons arrete et arretons :'
            '\n\nArticle 1er.Le champ est élargi.')
    assert A.L.zones(text.splitlines())[-1] == ''
    assert not any('arretons' in t for k, t, _ in parts(text) if k == 'provision')


def test_justel_budget_composite_label_no_period():
    title = 'Section 16 Ministère de la Défense'
    article = 'Art 2.16.1 Par dérogation aux règles de la section.'
    ns = parts(f'Art. 1. Texte.\n\n{title} {article}\n\nArt. 3. Fin.')
    assert [(k, t) for k, t, _ in ns[1:3]] == [('heading', title), ('provision', article)]
    assert A.L.mid_heading(f'{title} {article}')['label_raw'] == 'Art 2.16.1'
    assert A.L.mid_heading('Section 9 Renvoi à Art 2.16.1 de la loi.') is None


@pytest.mark.parametrize('title', [
    '### CHAPITRE IIBIS REGION_FLAMANDE. [¹ - Portée.]¹', '### CHAPITRE II_[¹ Champ]¹',
    '### CHAPITRE IVsepties- Voies de recours', '### Section 3_REGION_DE_BRUXELLES-CAPITALE.',
    '### [-1 Sous-section 5]-1. [¹ Transport.]¹', '### [-1 TITRE 6]-1. [¹ Dispositions finales.]¹',
    '### ANNEXES.<',
])
def test_justel_editorial_label_before_revision_note(title):
    text = f'Art. 1. Texte.\n\n{title}\n\n----------\n\n(1)<L 2020-01-01, art. 2>\n\nArt. 2. Fin.'
    ns = parts(text)
    assert ns[0][:2] == ('provision', 'Art. 1. Texte.')
    assert ns[1][:2] == ('heading', title)


def test_justel_explanation_block():
    ns = parts('Artikel 3. Tekst.\n\n### Toelichting\n\nToelichting.\n\nDe toelichting omvat de verwijzingen.')
    assert [k for k, _, _ in ns] == ['provision', 'heading', 'note']


@pytest.mark.parametrize('sep', ['\n\n', ' '])
@pytest.mark.parametrize('title', [
    'Annexe Commission paritaire des entreprises Convention collective de travail du 1er mars 2000',
    'Annexe/Bijlage : Allocation de base/Basisallocatie',
    'Beilage Paritätische Kommission Kollektives Arbeitsabkommen vom 10. Januar 1999',
    'ANNEXE 1. Tarifs pour usages domestiques', 'Annexe à l’arrêté royal du 1er janvier 2000',
    'Annexe. Masters complémentaires', 'Annexe MINISTERIUM DER JUSTIZ',
])
def test_signature_before_attached_document(title, sep):
    tail = title + ' Dépôt de la convention.' * 23
    ns = parts('Art. 1. Texte.\n\nDonné à Bruxelles, le 20 juin 2000.\n\nPar le Roi, le Ministre.' + sep + tail)
    assert ns[-1] == ('annex', tail, 'root')
    assert ns[-2][0] == 'signature'


@pytest.mark.parametrize('words', ['La circulaire se réfère à l’Annexe II.',
                                  'Le Ministre chargé de l’application de l’Annexe 2.'])
def test_no_attachments_from_citations(words):
    ns = parts('Art. 1. Texte.\n\nDonné à Bruxelles, le 20 juin 2000.\n\n' + words)
    assert ns[-1][0] == 'signature' and ns[-1][1].endswith(words)


@pytest.mark.parametrize('body,tail', [
    ('Le service est réorganisé.', 'Annexe Modèle du rapport visé à l’article premier'),
    ('Le service est réorganisé. (Voir note.)', 'Annexes Pour la consultation du tableau, voir image'),
    ('Le service est réorganisé.\n\nLes signataires : Pour les travailleurs :',
     'Annexe à la décision du 6 septembre 2004'),
])
def test_terminal_attachment(body, tail):
    tail += " Texte du document joint." * 24
    ns = parts('Art. 5. ' + body + '\n\n' + tail)
    assert ns[0] == ('provision', 'Art. 5. ' + body, 'root')
    assert ns[1] == ('annex', tail, 'root')


def test_attached_replacement_preserved():
    text = 'Art. 4. Le modèle est remplacé par :\n\n« Texte.\n\nAnnexe Modèle du rapport visé à l’article premier. »'
    assert parts(text) == [('provision', text, 'root')]


@pytest.mark.parametrize('publication', [
    'MINISTERIUM DER JUSTIZ 25. MAI 2002 - Königlicher Erlass zur Änderung der Verordnung',
    '22 NOVEMBRE 2006. - Avis AB-20061122-50 du service de régulation relatif au quota',
    'SERVICE PUBLIC FEDERAL JUSTICE 10 MAI 2002. - Arrêté royal portant réorganisation',
])
def test_publication_after_execution(publication):
    sign = 'Donné à Bruxelles, le 20 juin 2000.\n\nPar le Roi, le Ministre.'
    ns = parts('Art. 1. Texte.\n\n' + sign + '\n\n' + publication)
    assert ns[-2] == ('signature', sign, 'root')
    assert ns[-1][1:] == (publication, 'root') and ns[-1][0] not in ('signature', 'provision')


def test_treaty_restart():
    en = 'Article 13 Final provisions. A final notice shall be sent.'
    done = 'Done in duplicate in the English language.'
    fr = 'Accord entre le Gouvernement du Royaume de Belgique et le Gouvernement de la République'
    h = 'Ire PARTIE. - DISPOSITIONS GENERALES'
    art = 'Article 1er Portée 1. Les dispositions s’appliquent.'
    ns = parts('\n\n'.join([en, done, fr, 'Ont convenu ce qui suit;', h + ' ' + art]))
    assert any(t.startswith(fr) and k != 'provision' for k, t, _ in ns)
    assert ns[-2:] == [('heading', h, 'root'), ('provision', art, 'root')]


def test_ministry_reference_after_execution():
    sign = 'Donné à Bruxelles, le 20 juin 2000.\n\nSERVICE PUBLIC FEDERAL JUSTICE'
    assert parts('Art. 1. Texte.\n\n' + sign)[-1] == ('signature', sign, 'root')


_AGREEMENT = (
    'Article 1er. La demande est acceptée.\nArt. 2. Exécution.\n'
    'Donné à Bruxelles, le 1er mars 2004.\n\nPar le Roi : le Ministre. '
    'Beilage Paritätische Kommission Kollektives Arbeitsabkommen vom 2. März 2003 '
    '(Abkommen eingetragen am 4. März 2003 unter der Nummer 2300/CO/999) '
    'Artikel 1 - Das vorliegende Abkommen ist auf die Arbeitnehmer und die Arbeitgeber anwendbar.\n'
    'Art. 2 - Vorliegendes Abkommen ist für die Arbeitnehmer in Kraft.\n'
    'Traduction Sous-commission paritaire pour les entreprises Convention collective de travail du 2 mars 2003\n'
    'Article 1er. La présente convention est applicable aux travailleurs et aux employeurs.\n'
    'Art. 2. La présente convention est en vigueur pour les travailleurs.')


def test_parallel_agreement_numbering():
    rows = A.L.segment(_AGREEMENT, 'fr')
    assert [(r['block_lang'], r['key']) for r in rows] == [
        (lg, n) for lg in ('fr', 'de', 'fr') for n in ('1', '2')]
    assert not any(r['suffix'] for r in rows)
    ns = parts(_AGREEMENT)
    assert [s.split()[0] for kind, s, _ in ns if kind == 'provision'] == [
        'Article', 'Art.', 'Artikel', 'Art.', 'Article', 'Art.']
    assert not any('Traduction' in s for k, s, _ in ns if k == 'provision')
    assert next(s for k, s, _ in ns if k == 'signature').endswith('le Ministre.')
    assert next(s for k, s, _ in ns if k == 'annex').endswith('/CO/999)')


def test_no_agreement_restart_in_citation():
    t = _AGREEMENT.replace('Kollektives Arbeitsabkommen vom', 'Hinweis zum Vertrag vom')
    assert not any(r['label_raw'] == 'Artikel 1' for r in A.L.segment(t, 'fr'))


@pytest.mark.parametrize('spelling', ['AUTORITE FLAMANDE', 'AUTORITÉ FLAMANDE'])
def test_competent_authority_variant(spelling):
    label = f'Art. 2. ({spelling})'
    row, = A.L.segment(label + ' Une demande.', 'fr')
    assert (row['label_raw'], row['key']) == (label, '2/alt:autorite-flamande')


@pytest.mark.parametrize('line,raw,key', [
    ('Art. 42.*(Région wallonne)', 'Art. 42.*(Région wallonne)', 'region-wallonne'),
    ('*Art. 1. (Communauté française)', 'Art. 1. (Communauté française)', 'communaute-francaise'),
    ('Art. 2. (Autorité flamande)', 'Art. 2. (Autorité flamande)', 'autorite-flamande'),
    ('Art. 5. (Région de Bruxelles-Capitale)', 'Art. 5. (Région de Bruxelles-Capitale)',
     'region-de-bruxelles-capitale'),
])
def test_regional_caption(line, raw, key):
    r, = A.L.segment(line + ' Le texte est modifié.', 'fr')
    assert r['label_raw'] == raw and r['key'].endswith('/alt:' + key)


def test_no_regional_caption_in_body():
    r, = A.L.segment('Art. 1. (Commission de recours) Le texte est modifié.', 'fr')
    assert r['label_raw'] == 'Art. 1'


def test_attached_ministerial_record():
    pub = ('Annexe FÖDERALER ÖFFENTLICHER DIENST MOBILITÄT 9. DEZEMBER 2004 - '
           'Ministerieller Erlass zur Anpassung der Berechnungsregeln' + ' der Verwaltung' * 36)
    sign = 'Donné à Bruxelles, le 20 juin 2005.\n\nPar le Roi, le Ministre.'
    ns = parts('Art. 1. Texte.\n\n' + sign + '\n\n' + pub + '\n\nAufgrund der Regelung ...')
    assert ns[1] == ('signature', sign, 'root')
    assert ns[2][1].startswith(pub) and ns[2][0] not in ('signature', 'provision')


@pytest.mark.parametrize('body', [
    "A l'article 1er de la décision le tableau est modifié : employé . . . . . 4.",
    "Le cadre organique de complément est fixé : directeur . . . . . 1",
    "§ 1er. Le cadre de l'administration est fixé : assistant . . . . . 4",
    '67 périodes-professeurs supplémentaires sont accordées pour le nouveau cours.',
    '110.000 certificats verts additionnels sont attribués au titre de la période.',
    'S2Z Formation est désignée pour la formation en gestion.',
    'RESA, dont le siège social est établi à Bruxelles, est désignée.',
])
def test_first_article_joined_after_formula(body):
    s = 'Nous avons arrêté et arrêtons :\n\nArticle 1er.' + body + '\n\nArt. 2. Exécution.'
    a, b = A.L.segment(s, 'fr')
    assert (a['key'], a['label_raw'], a['text'], b['key']) == ('1', 'Article 1er', 'Article 1er.' + body, '2')
    ns = parts(s)
    assert next(t for k, t, _ in ns if k == 'provision') == 'Article 1er.' + body


def test_first_article_guard_keeps_contents_line_and_mixed_label():
    s = 'Sommaire\nArticle 1er.Le cadre organique de la direction . . . . 2\nArt. 2. Exécution.'
    assert [r['key'] for r in A.L.segment(s, 'fr')] == ['2']
    s = 'Arrête :\nArticle 1er.67. Portée\nArt. 2. Exécution.'
    assert A.L.segment(s, 'fr')[0]['label_raw'] == 'Article 1er.67'


# The publisher puts both a two-article decree and another instrument in
# one record.  A language change here does not make them parallel texts.
_OFFICIAL = (
    'Article 1er.Le texte annexé au présent arrêté constitue la traduction officielle en langue allemande '
    'de la décision relative aux établissements.\n\n'
    "Art. 2. Notre Ministre est chargé de l'exécution du présent arrêté.\n\n"
    'Donné à Bruxelles, le 9 juin 2001.\n\n'
    'Aufgrund des Gesetzes vom 2. September 1995;\n\n')
_DE = ('Art. 2. Die Voraussetzungen für die Anwendung dieser Verordnung sind erfüllt.\n'
       'Art. 3. Die Beträge werden für die betreffenden Einrichtungen festgesetzt.')


@pytest.mark.parametrize('start', ['', 'Artikel 1. Die Bestimmungen sind für die Einrichtungen anwendbar.\n'])
def test_official_version_not_decree_twin(start):
    rows = A.L.segment(_OFFICIAL + start + _DE, 'fr')
    assert [r['scope'] for r in rows[:2]] == [[], []]
    assert len(rows) == (5 if start else 4)
    for r in rows[2:]:
        assert (r['scope'], r['block_lang'], r['suffix']) == (['seq:2'], 'de', 0)


def test_registered_instrument_scope_in_both_languages():
    rows = A.L.segment(_AGREEMENT, 'fr')
    assert [r['scope'] for r in rows] == [[], []] + [['seq:2']] * 4
    assert [r['block_lang'] for r in rows] == ['fr', 'fr', 'de', 'de', 'fr', 'fr']


def test_agreement_first_visible_at_two():
    decree = _OFFICIAL.replace('Le texte annexé au présent arrêté constitue la traduction officielle en langue allemande',
                               'Est rendue obligatoire la convention collective de travail')
    rows = A.L.segment(decree + _DE, 'fr')
    assert [r['scope'] for r in rows] == [[], [], ['seq:2'], ['seq:2']]


def test_do_not_restart_on_reference_alone():
    rows = A.L.segment(_OFFICIAL.split('Donné')[0] + _DE, 'fr')
    assert all(not r['scope'] for r in rows)
