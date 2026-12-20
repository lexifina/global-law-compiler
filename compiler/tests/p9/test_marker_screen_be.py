"""Collapsed BE leaves found by the marker screen (coach 1038): a starred regional version
("*Art. 51.(REGION FLAMANDE)"), an article whose sentence carries a dotted amount column, and an
annex contents list ended by the annex's own articles ("Art. 1N. PARTIE I."). Each starts its own
provision; contents lines and prose stay as they were."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

from compiler.frontends.multilang import labels
from compiler.frontends.multilang.adapter import _be_text


def nodes(text):
    data = text.encode()
    out = _be_text('t', 'root', sha256(data).hexdigest(), data, text, 'fr',
                   {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                   {'_seen': {}}, SimpleNamespace(node_key=lambda t, p: str(p)), Counter())
    prev = 0
    rows = []
    for n in out:
        for _, a, b, _ in n['segments']:
            assert prev <= a < b and not data[prev:a].strip()
            prev = b
        rows.append((n['kind'], (n.get('ext') or {}).get('label_key'), data[n['segments'][0][1]:n['segments'][-1][2]].decode()))
    assert not data[prev:].strip()
    return rows


def test_starred_regional_version():
    h = labels.heading('*Art. 51.(REGION FLAMANDE)')
    assert h['key'] == '51/alt:region-flamande' and h['label_raw'] == 'Art. 51.(REGION FLAMANDE)'
    assert labels.heading('*Article 1. (REGION FLAMANDE)')['key'] == '1/alt:region-flamande'
    t = ('Vu la loi. Arrête :\n\nArt. 51.(Voir NOTES) Il doit être âgé.\n\n'
         '*Art. 51.(REGION FLAMANDE)\n[¹ ...]¹\nL\'assemblée fixe son traitement.\n\n'
         'Art. 52. Il prête serment.')
    keys = [k for kind, k, _ in nodes(t) if kind == 'provision']
    assert keys == ['51', '51/alt:region-flamande', '52']


def test_starred_controls():
    assert labels.heading('*** Art. 5.') is None          # not a starred heading
    assert labels.heading('*Art. 5 de la loi du 3 mai') is None   # prose stays prose


def test_dotted_amount_in_article_sentence():
    line = ("Art. 2. Pour l'année budgétaire 2009, les recettes de l'Agglomération de Bruxelles sont "
            "évaluées à : En milliers d'euros pour les recettes courantes . . . . . 173.440 pour les "
            "recettes en capital . . . . - soit ensemble . . . . . . 173.440 conformément au tableau ci-annexé.")
    assert labels.heading(line)['key'] == '2'
    t = ("Arrête :\n\nArticle 1er.Le présent règlement règle les matières.\n\n" + line +
         "\n\nArt. 3. Les taxes sont perçues.")
    assert [k for kind, k, _ in nodes(t) if kind == 'provision'] == ['1', '2', '3']


def test_contents_lines_stay_out():
    assert labels.heading('Art. 2. Définitions . . . . . . . . 12') is None
    assert labels.heading('Art. 3. Champ d\'application ........ 14') is None
    assert labels.heading('Art. 4 . . . . . . . . . . . . . . . . . 15') is None


def test_annex_contents_list_ends_at_annex_article():
    t = ('Arrête :\n\nArt. 32. Notre Ministre est chargé de l\'exécution.\n\n### ANNEXE.\n\n'
         'Art. N. ANNEXE I. Normes et protocoles. <Inséré par AR 2004-03-04/30>\n'
         'Table des matières\nIntroduction et principes généraux\nPARTIE I : Exigences du dossier\n\n'
         'Introduction. Le texte.\n\n'
         'Art. 1N. PARTIE I. Exigences du dossier. <Inséré par AR>\n1. MODULE 1 : X.\n\n'
         'Art. 2N. PARTIE II. Dossiers. <Inséré par AR>\nCertains médicaments.')
    rows = nodes(t)
    keys = [k for kind, k, _ in rows if kind == 'provision']
    assert keys[-2:] == ['1n', '2n']
    assert any(kind == 'note' and text.startswith('Table des matières') and 'Art. 1N' not in text
               for kind, _, text in rows)


def test_main_contents_table_unchanged():
    # a contents table outside an annex still holds its article lines (no provisions there)
    t = ('Arrête :\n\nArt. 1. A.\n\nTable des matières\nArt. 1. Objet\nArt. 2. Champ\n')
    keys = [k for kind, k, _ in nodes(t) if kind == 'provision']
    assert keys == ['1']


# coach 1038, second round: 2006003586, 2000012863, 2010029470

def test_guillemet_closed_by_straight_quote():
    # « ... " closes the quotation: the articles after it are real articles
    t = ('Vu la décision du Comité « Gouvernement fédéral - Régions" du 16 novembre 2005;\n\n'
         'Arrête :\n\nArticle 1er. Le texte.\n\nArt. 2. Le texte deux.\n\nArt. 3. Le texte trois.')
    keys = [k for kind, k, _ in nodes(t) if kind == 'provision']
    assert keys == ['1', '2', '3']


def test_upper_case_annex_to_the_decree():
    t = ('Arrête :\n\nArt. 1. Le texte.\n\nArt. 2. Le Ministre est chargé de l\'exécution.\n\n'
         'Donné à Bruxelles, le 20 janvier 2006.\n\nALBERT\n\n'
         'ANNEXE III A L\'ARRETE ROYAL D\'EXECUTION DU CODE Barèmes et règles\n\n'
         'Art. 1. Le précompte est calculé.')
    rows = nodes(t)
    i = next(n for n, r in enumerate(rows) if r[2].startswith('ANNEXE III'))
    assert rows[i][0] == 'annex'          # review ruling (18 Dec): caption after the signature
    assert [k for kind, k, _ in rows[:i] if kind == 'provision'] == ['1', '2']


def test_glued_next_article():
    t = ('Arrête :\n\nArt. 5. Le montant pour la période visée Art.6. Le présent arrêté est '
         'applicable aux revenus payés.\n\nArt. 7. Le Ministre est chargé.')
    rows = [(k, x) for kind, k, x in nodes(t) if kind == 'provision']
    assert [k for k, _ in rows] == ['5', '6', '7']
    assert rows[1][1].startswith('Art.6. Le présent arrêté')


def test_glued_non_successor_stays():
    t = ('Arrête :\n\nArt. 5. Le montant visé Art.9. Le présent arrêté.\n\nArt. 6. Fin.')
    keys = [k for kind, k, _ in nodes(t) if kind == 'provision']
    assert keys == ['5', '6']


def test_annex_in_signature_run():
    t = ('Arrête :\n\nArt. 1. La convention est rendue obligatoire.\n\n'
         'Art. 2. Notre Ministre est chargé de l\'exécution.\n\nDonné à Bruxelles, le 17 novembre 2000.\n\n'
         'ALBERT Par le Roi : La Ministre, Mme L. ONKELINX Note (1) Moniteur belge du 15 janvier 1969. '
         'Annexe Commission paritaire Convention collective de travail du 25 mai 1999\n\n'
         'Article 1er.La présente convention s\'applique aux employeurs.\n\nArt. 2. Fin.')
    rows = nodes(t)
    i = next(n for n, r in enumerate(rows) if r[2].startswith('Annexe Commission'))
    assert rows[i][0] == 'annex'          # review ruling (18 Dec): the agreement's caption
    assert 'Annexe' not in rows[i - 1][2]


def test_form_blanks_are_not_contents_leaders():
    assert labels.heading('Article 4 : La présente convention prend cours le . . . . . '
                          'et se terminera le . . . . .')['key'] == '4'
    assert labels.heading('Article 5 : L\'établissement scolaire désigne Madame/Monsieur : . . . . .')['key'] == '5'
    t = ('Convention de stage\n\nArticle 1 : Objet.\n\nArticle 2 : Les objectifs.\n\n'
         'Article 3 : L\'entreprise s\'engage.\n\n'
         'Article 4 : La présente convention prend cours le . . . . . et se terminera le . . . . .\n\n'
         'Article 5 : L\'établissement scolaire désigne Madame/Monsieur : . . . . .\n\nArticle 6 : Fin.')
    keys = [k for kind, k, _ in nodes(t) if kind == 'provision']
    assert keys[-4:] == ['3', '4', '5', '6']


def test_guillemet_closed_by_straight_quote_depth():
    # 2006003586 l.13: « ... " with no » after it on the line closes the quotation
    ls = ['Vu la loi;', '',
          'Vu la décision du Comité de concertation « Gouvernement fédéral - Gouvernements des '
          'Communautés et des Régions" du 16 novembre 2005;', '',
          'Sur la proposition de Notre Ministre;', '', 'Nous avons arrêté et arrêtons :', '',
          'Article 1er. Le texte.', '', 'Art. 2. Le texte deux.']
    assert labels.quote_depth(ls, labels.zones(ls)) == [0] * len(ls)
    # a guillemet pair after the straight quote keeps the old pairing
    ls2 = ['Art. 1. Les mots « le Comité » et « la Commission » sont remplacés.', '', 'Art. 2. Fin.']
    assert labels.quote_depth(ls2, labels.zones(ls2)) == [0, 0, 0]
