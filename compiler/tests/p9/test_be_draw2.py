"""BE draw 2 (FLAG-10298/10299/10300/10302): a short dash-titled annex line in an annex zone
is a heading; a sole article ("Enig art.") is one provision with its annex headings outside it;
a dotted form blank before a comma, bracket or lower-case word is no contents leader; a quoted
inserted part ("Art. XIbis 1.") is nested under the enacted article that quotes it."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

from compiler.frontends.multilang import labels
from compiler.frontends.multilang.adapter import _be_text


def nodes(text, lang='fr'):
    data = text.encode()
    return data, _be_text('t', 'root', sha256(data).hexdigest(), data, text, lang,
                          {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                          {'_seen': {}}, SimpleNamespace(node_key=lambda t, p: str(p)), Counter())


def owner(data, out, token):
    pos = data.index(token.encode())
    own = [(n['kind'], a, n) for n in out if n['kind'] != 'instrument'
           for _, a, b, _ in n['segments'] if a <= pos < b]
    assert len(own) == 1, own
    return pos, own[0]


def test_form_blank_is_not_contents_leader():
    assert labels.heading('Art. 15. Je soussigné, . . . . . (nom, prénom), déclare')['key'] == '15'
    assert labels.heading('Art. 2. Définitions . . . . . . 12') is None
    assert labels.heading('Art. 4 . . . . . . . 15') is None


def test_roman_latin_prefix_label():
    assert labels.heading('Art. XIbis 1. §1. Dit deel is van toepassing')['key'] == 'xibis.1'
    assert labels.heading('Art. Xbis van de wet') is None


def test_quoted_part_nested_under_enacting_article():
    t = ('Besluit.\n\nDE VLAAMSE REGERING BESLUIT:\n\n### Artikel 1.\n\n'
         'In het besluit wordt een deel XIbis ingevoegd, dat luidt als volgt:\n\n'
         '\u201cDeel XIbis. Specifieke voorwaarden.\n\nTitel 1. Toepassingsgebied\n\n'
         'Art. XIbis 1. Dit deel is van toepassing op de personeelsleden.\n\n'
         'Titel 2. Definities\n\nHoofdstuk 1. Begrippen\n\n'
         'Art. XIbis 2. In dit deel wordt verstaan onder: de dienst.\n\n'
         'Art. XIbis 3. De ambtenaar wordt benoemd.\n\n'
         '### Artikel 2.\n\nDit besluit treedt in werking op 1 januari 2024.\n')
    data, out = nodes(t, 'nl')
    _, (kind, a, art1) = owner(data, out, '### Artikel 1.')
    assert kind == 'provision' and art1['parent_key'] == 'root'
    for tok in ('Art. XIbis 1.', 'Art. XIbis 2.', 'Art. XIbis 3.'):
        pos, (kind, a, n) = owner(data, out, tok)
        assert kind == 'provision' and a == pos and n['parent_key'] == art1['node_key'], tok
    pos, (kind, a, n) = owner(data, out, 'Hoofdstuk 1.')
    assert kind == 'heading' and a == pos and n['parent_key'] == art1['node_key']
    _, (kind, a, art2) = owner(data, out, '### Artikel 2.')
    assert kind == 'provision' and art2['parent_key'] == art1['parent_key']
    assert (art2['ext'] or {}).get('label_key') == '2'


def test_sole_article_with_markdown_annexes():
    t = ('# Besluit van de Vlaamse Regering\n\nDE VLAAMSE REGERING BESLUIT:\n\n### Enig art.\n\n'
         'De bijlagen 1 en 2 worden vervangen door de bijlagen bij dit besluit.\n\n'
         'Brussel, 1 maart 2016.\n\nDe minister-president,\n\nG. BOURGEOIS\n\n'
         '### Bijlage 1\n\nTabel van de bedragen.\n\n### Bijlage 2\n\nLijst van de gemeenten.\n')
    data, out = nodes(t, 'nl')
    pos, (kind, a, n) = owner(data, out, 'De bijlagen 1 en 2')
    assert kind == 'provision' and (n['ext'] or {}).get('label_key') == 'text'
    for tok in ('### Bijlage 1', '### Bijlage 2'):
        pos, (kind, a, n) = owner(data, out, tok)
        assert kind in ('annex', 'heading') and a == pos, tok


def test_annex_dash_title_is_heading():
    t = ('Arrêté royal.\n\nArrête :\n\nArticle 1er. Les annexes 1re et 4 sont jointes au présent arrêté.\n\n'
         'Art. 2. Le ministre est chargé de l\'exécution.\n\nDonné à Bruxelles, le 1er mars 2025.\n\nPHILIPPE\n\n'
         'Annexe 1re\n\nLes marchandises dangereuses sont classées comme suit, selon les règles de la convention.\n\n'
         'Annexe 4 - RID\n\nLe règlement concernant le transport international ferroviaire.\n')
    data, out = nodes(t)
    pos, (kind, a, n) = owner(data, out, 'Annexe 4 - RID')
    assert kind in ('annex', 'heading') and a == pos
    pos, (kind, a, n) = owner(data, out, 'Art. 2.')
    assert kind == 'provision' and a == pos


def test_quoted_section_heading_not_in_preceding_article():
    t = ('Besluit.\n\nDE VLAAMSE REGERING BESLUIT:\n\n### Artikel 1.\n\n'
         'In het besluit wordt een deel XIbis ingevoegd, dat luidt als volgt:\n\n'
         '\u201cDeel XIbis. Specifieke voorwaarden.\n\n'
         'Art. XIbis 1. Dit deel is van toepassing op de personeelsleden.\n\n'
         'Hoofdstuk 3. Bevordering\n\nAfdeling 1. Algemene bepalingen\n\n'
         'Art. XIbis 2. Een bevorderingsbetrekking is een statutaire betrekking.\n\n'
         'Onderafdeling 8. Gezagvoerderstoelage\n\n'
         'Art. XIbis 3. Het personeelslid krijgt een toelage.\n\n'
         '### Artikel 2.\n\nDit besluit treedt in werking op 1 januari 2024.\n')
    data, out = nodes(t, 'nl')
    for tok in ('Hoofdstuk 3.', 'Afdeling 1.', 'Onderafdeling 8.'):
        pos, (kind, a, n) = owner(data, out, tok)
        assert kind != 'provision', (tok, kind)
    pos, (kind, a, n) = owner(data, out, 'Art. XIbis 2.')
    assert kind == 'provision' and a == pos


def test_quoted_repeated_chapter_rubric_and_running_prose():
    # A repeated chapter number is a rubric followed by commentary.
    t = ('Rapport au Roi.\n\nArticle 1er. Le Conseil d\'Etat a donn\u00e9 l\'avis suivant:\n\n'
         '\u00abArticle 45 Les mots "Sans pr\u00e9judice de l\'article 63" doivent \u00eatre omis.\n\n'
         'Article 54 Aux 3\u00b0 et 4\u00b0, il est impropre de parler de "sous-clause".\n\n'
         'Chapitre III Au chapitre III, section 3, la sous-section relative \u00e0 '
         'l\'"Organisation pratique et contr\u00f4le de la vente aux ench\u00e8res" est la '
         'sous-section 4, et non pas 3.\n\n'
         'Article 63 La premi\u00e8re phrase doit \u00eatre revue.\u00bb\n\n'
         'Article 2. Le pr\u00e9sent arr\u00eat\u00e9 entre en vigueur le jour de sa publication.\n')
    data, out = nodes(t, 'fr')
    pos, (kind, a, n) = owner(data, out, 'Chapitre III Au chapitre')
    assert (kind, a) == ('heading', pos)
    assert owner(data, out, 'Au chapitre')[1][0] == 'note'
    plain = t.replace('Chapitre III Au chapitre', 'Au chapitre')
    data, out = nodes(plain, 'fr')
    assert owner(data, out, 'Au chapitre')[1][:2] == owner(data, out, 'Article 54 Aux')[1][:2]


def test_quoted_pieces_inside_lead_in_extent():
    """The enacted article that holds quoted pieces marks its own segment lead_in, so its extent
    holds the children: glcv C02 content model, C02 roles and C03 inside-parent all pass."""
    from compiler.tests.glcv import checks
    t = ('Besluit.\n\nDE VLAAMSE REGERING BESLUIT:\n\n### Artikel 1.\n\n'
         'In het besluit wordt een deel XIbis ingevoegd, dat luidt als volgt:\n\n'
         '\u201cDeel XIbis. Specifieke voorwaarden.\n\nTitel 1. Toepassingsgebied\n\n'
         'Art. XIbis 1. Dit deel is van toepassing op de personeelsleden.\n\n'
         'Hoofdstuk 1. Begrippen\n\n'
         'Art. XIbis 2. De ambtenaar wordt benoemd.\u201d\n\n'
         '### Artikel 2.\n\nDit besluit treedt in werking op 1 januari 2024.\n')
    data, out = nodes(t, 'nl')
    th = out[0]['segments'][0][0]
    root = dict(tree_id='t', node_key='root', parent_key=None, ord=1, kind='instrument',
                segments=[[th, 0, len(data), None]])
    rows = {'node': [root] + [n for n in out if n['node_key'] != 'root'], 'tree': [], 'text': [],
            'source': [], 'acquisition': []}
    b = SimpleNamespace(rows=lambda name: rows.get(name, []), blobs={th: data})
    ix = checks.Index(b)
    holders = {n['parent_key'] for n in out if n['parent_key'] != 'root'}
    assert holders, 'quoted pieces nested'
    for f in (checks.c02_content_model, checks.c02_roles, checks.c03_inside_parent):
        r = f(ix)
        assert r["num"] == r["den"] and r["ok"], (r["check"], r["examples"][:3])
