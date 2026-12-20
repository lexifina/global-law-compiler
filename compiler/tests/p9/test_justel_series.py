"""Justel series: neighbouring structural evidence, with negative controls."""
from compiler.frontends.multilang.labels import segment
from p9.test_be_draw2 import nodes, owner


def parts(t):
    data, out = nodes(t)
    end = 0
    for n in out:
        for _, a, b, _ in n['segments']:
            assert end <= a < b and not data[end:a].strip()
            end = b
    assert not data[end:].strip()
    return data, out


def test_spaced_in_compact_series():
    t = 'Art. 90.1. Texte.\nArt. 90. 2. Deux.\nArt. 90. 4. Quatre.\nArt. 91. 1. Alinéa.'
    r = segment(t, 'fr')
    assert [x['key'] for x in r] == ['90.1', '90.2', '90.4', '91']
    assert r[2]['label_raw'] == 'Art. 90. 4'
    assert not any(x['suffix'] for x in r)


def test_not_decimal():
    for t in ('Art. 2. 1. Le traité.', 'Art. 2.2. Voici.\nArt. 2. 1. Texte.',
              'Art. 2.1. Texte.\nAnnexe\nArt. 2. 2. Texte.'):
        assert segment(t, 'fr')[-1]['label_raw'] == 'Art. 2'


def test_regional_frame():
    frame = '++++++++++\nCOMMUNAUTES ET REGIONS\n======================'
    t = 'Art. 3. Texte.\n' + frame + '\n\nArt. 3. § 1er. (REGION WALLONNE)\nLe texte.'
    data, out = parts(t)
    pos, (kind, a, n) = owner(data, out, frame)
    assert kind == 'heading' and a == pos
    assert n['segments'][0][2] == pos + len(frame)
    r = segment(t, 'fr')[-1]
    assert r['key'] == '3/alt:region-wallonne'
    assert r['label_raw'] == 'Art. 3. § 1er. (REGION WALLONNE)'


def test_linked_articles():
    t = ('<a name="Art.1er"></a>Article <a href="#Article2">1er</a>. Objet\nLe texte.\n\n'
         '<a name="Article2" href="#Art.1er">Article</a> <a href="#LNK0001"> 2</a>. Portée\nLa suite.\n'
         '<a name="LNK0001" href="#LNKR0001">ANNEXE.</a>\n<a name="Art.N" href="#Article2">Art.</a> N. Texte.')
    data, out = parts(t)
    assert [n['ext']['label_key'] for n in out if n['kind'] == 'provision'] == ['1', '2', 'n']
    assert owner(data, out, 'ANNEXE.')[1][0] == 'annex'       # review ruling (18 Dec)
    assert owner(data, out, 'ANNEXE.')[1][2]['label_raw'] == 'ANNEXE'   # its printed label
    assert owner(data, out, 'Portée')[1][2]['label_raw'] == '2'
    assert segment(t)[-1]['scope'][0].startswith('ann:')


def test_not_an_article_link():
    t = 'Art. 1. Le texte.\n<a href="#Article2">Article</a> <a href="#LNK0001"> 2</a>.'
    assert len(segment(t)) == 1


def test_lettered_subsection():
    for title in ['Sous-section B. - Accidents', 'Onderafdeling A. - Regels']:
        t = 'Art. 1. Texte.\n' + title + '\n\nArt. 2. Texte.'
        assert owner(*parts(t), title)[1][0] == 'heading'


def test_series_of_captioned_annex_articles():
    t = ('Annexe 1. - Règlement\nArt. 1. Texte.\nSéances\n\nArt. 2. Texte.\n'
         'Finances\n\nArt. 3. Texte.\nLivres et archives\n\nArt. 4. Texte.')
    data, out = parts(t)
    for cap in ('Séances', 'Finances', 'Livres et archives'):
        assert owner(data, out, cap)[1][0] == 'heading'
    assert owner(*parts(t.split('Finances')[0]), 'Séances')[1][0] == 'provision'


def test_quoted_heading_then_article():
    for intro, title in [('toegevoegd, dat luidt als volgt:', 'Hoofdstuk 7. Delegatie'),
                         ('vervangen door wat volgt:', 'Afdeling 5. Regels')]:
        t = ('### Artikel 8.\n\nIn het besluit wordt dit ' + intro + '\n\n"' + title +
             '\n\nArt. 4.46. Het besluit geldt.".\n\n### Artikel 9.\n\nSlot.')
        data, out = parts(t)
        main, sub, after = [n for n in out if n['kind'] == 'provision']
        assert sub['parent_key'] == main['node_key'] != after['parent_key']
        assert sub['ext']['scope'] == ['art:8', 'quote:_1']
        _, (kind, a, n) = owner(data, out, title)
        assert kind == 'heading' and n['parent_key'] == main['node_key']


def test_link_series():
    tag = '<a name="LNK0003" href="#LNKR0003">{0}.</a>'
    ann = tag.format('ANNEXES')
    for w in ('Chapitre 2', 'Section IV', 'Sous-section 1re', 'Afdeling III'):
        title = tag.format(w) + ' - Portée'
        t = 'Art. 1. Objet.\n' + title + '\nArt. 2. Délais.\n' + ann + '\nArt. N. Liste.'
        data, out = parts(t)
        assert owner(data, out, title)[1][0] == 'heading'
        assert owner(data, out, ann)[1][0] == 'annex'     # review ruling (18 Dec): annex caption
        assert segment(t)[-1]['scope'][0].startswith('ann:')
        assert owner(*parts(t.replace('LNKR0003', 'LNKR0002')), w)[1][0] == 'provision'


def test_quoted_title_chain():
    for mark, end in [('«', '»'), ('“', '”'), ('"', '"')]:
        t = ('Art. 2. Il est inséré un titre, rédigé comme suit :\n\n' + mark +
             ' Titre VIbis. Contrats\n\nChapitre Ierbis. Définitions\nSection 4/1. - Règles\n\n'
             'Art. 20. Voici.' + end + '.\nArt. 3. Fin.')
        data, out = parts(t)
        top, sub, tail = [n for n in out if n['kind'] == 'provision']
        assert sub['parent_key'] == top['node_key'] != tail['parent_key']
        assert sub['ext']['scope'] == ['art:2', 'quote:_1']
        for w in ['Titre', 'Chapitre', 'Section']:
            _, (kind, _, n) = owner(data, out, w)
            assert kind == 'heading' and n['parent_key'] == top['node_key']


def test_quoted_division_and_point():
    t = ('### Artikel 9.\n\nAfdeling I wordt vervangen door wat volgt :\n'
         '« Afdeling II. Regeling\n140. De regeling. »\n### Artikel 10.\nSlot.')
    data, out = parts(t)
    assert owner(data, out, '« Afdeling')[1][0] == 'heading'
    assert owner(data, out, '140.')[1][2]['parent_key'] == owner(data, out, 'Artikel 9')[1][2]['node_key']


def test_replacement_disposition():
    for mark in ('"', ''):
        t = ('Art. 1. Le texte est remplacé par la disposition suivante : ' + mark +
             '\n\nArticle 1er.§ 1er. Texte.' + mark + '\nArt. 2. Fin.')
        assert segment(t)[1]['scope'] == ['art:1', 'quote:_1']
        assert segment(t)[2]['scope'] == []


def test_separate_insertions():
    t = ('Art. 2. Un chapitre est inséré dans la même ordonnance :\n\n'
         '" CHAPITRE IIbis. - Régime. ".\n" Art. 16bis. Première. ".\n'
         '" Art. 16ter. Deuxième.\nTexte. ".\n\nArt. 3. Suite.')
    data, out = parts(t)
    top, sub, sub2, tail = [n for n in out if n['kind'] == 'provision']
    assert top['node_key'] == sub['parent_key'] == sub2['parent_key'] != tail['parent_key']
    assert all(n['ext']['scope'] == ['art:2', 'quote:_1'] for n in (sub, sub2))
    assert owner(data, out, 'CHAPITRE')[1][0] == 'heading'
    assert len(segment(t.replace('est inséré', 'est cité'))) == 2


def test_joined_linked_annex():
    ann = '<a name="LNK0001" href="#LNKR0001">ANNEXES.</a>'
    t = ('<a name="Art.3" href="#Art.2">Art.</a> 3. Exécution.' + ann +
         '\n\n<a name="Art.N" href="#Art.3">Art.</a> N. Tableau.')
    data, out = parts(t)
    assert owner(data, out, ann)[1][0] == 'heading'
    assert segment(t)[-1]['scope'][0].startswith('ann:')
    assert not segment(t.replace('LNKR0001', 'LNKR0002'))[-1]['scope']


def test_insert_after_link():
    t = ('<a name="Art.3" href="#Art.2">Art.</a> 3. Il est ajouté un titre, rédigé comme suit:\n'
         '"Titre VIbis. Règles\nChapitre 1er. Objet\nArt. 24. La règle.".')
    data, out = parts(t)
    assert owner(data, out, 'Titre VI')[1][0] == 'heading'
    assert segment(t)[-1]['scope'] == ['art:3', 'quote:_1']


def at(t, token, role):
    p, (k, a, n) = owner(*parts(t), token)
    assert (k, a) == (role, p), (token, k, p - a)
    return n


def test_execution_in_unnumbered_and_grafted_endings():
    for mark in ['Bruxelles, le 17 avril 2014.', 'Namur, le 12 octobre 2000.',
                 'Bruxelles le 13 juin 2014.', 'Donné à ****, le 19 décembre 2011.',
                 'Bruxelles, le 13 novembre (octobre d’après le titre) 1995.']:
        for start in ['Le montant est fixé ci-dessus.\n\n', 'Art. 3. Voir image. ']:
            at(start + mark + '\n\nLe Ministre, X.', mark, 'signature')
    for mark in ['Promulguons le présent décret, ordonnons sa publication.',
                 'Vu pour être annexé à notre arrêté du 14 octobre 2001.']:
        at('Art. 7. Pour la consultation du tableau, voir image ' + mark, mark, 'signature')


def test_no_closing_inside_citation_or_replacement():
    for body in ['fait à Bruxelles, le 17 avril 2014.', 'signé à Bruxelles, le 17 avril 2014.',
                 '« Bruxelles, le 17 avril 2014.\n\nLe Ministre, X. »',
                 'suit :\n\n« Promulguons le présent décret et ses annexes. »']:
        _, out = parts('Art. 2. Texte ' + body)
        assert not any(n['kind'] == 'signature' for n in out)


def test_inline_sole_variants():
    for lead in ['Nous sanctionnons ce qui suit: ', 'Prend la décision suivante : ',
                 'Modification du CHAPITRE IV. - Dispositions spéciales ']:
        at(lead + 'Article unique. Le taux est nul.', 'Article unique.', 'provision')


def test_post_signature_table_pointer():
    ptr = 'Pour la consultation du tableau, voir image'
    at('Art. 3. Entrée en vigueur.\n\nNamur, le 20 mai 2008.\n\nX. ' + ptr, ptr, 'annex')


def test_translated_annex_recital_date_wrap():
    text = ('Art. 1. Texte.\n\nBijlage 7 - Annexe 7 MINISTERIUM DER FINANZEN 24. JUNI 2002 - Erlass '
            'Der Minister der Finanzen, Aufgrund des Erlasses vom 5.\n\n'
            'März 1996, 16. Oktober 1998, 27. November 1998;\n\nAufgrund der Stellungnahme;')
    at(text, 'Aufgrund des', 'recital')
    assert owner(*parts(text), 'März')[1][0] == 'recital'


def test_form_blank_continues_attestation():
    text = ('Art. 1. Le modèle est annexé.\n\nAnnexe 2 COMMUNAUTE FRANÇAISE ' + 'Enseignement ' * 45 +
            'Il délivre le présent titre.\n\nDonné à . . . . . 10 le . . . . . 11 Le (La) Titulaire.\n\n'
            'Sceau du Ministère, Vu pour être annexé à notre arrêté.')
    data, out = parts(text)
    assert owner(data, out, 'Donné')[1][:2] == owner(data, out, 'délivre')[1][:2]
    at(text, 'Vu pour', 'signature')


def test_embedded_replacement_schedules():
    text = ('Article 1er. Les annexes sont remplacées comme suit :\n\n'
            'Annexe 1 - Tarif des taxes. Pour la consultation du tableau, voir image '
            'Annexe 2. - Tarif des droits. Pour la consultation du tableau, voir image\n\nArt. 2. Texte.')
    for tok in ['Annexe 1', 'Annexe 2']:
        at(text, tok, 'annex')


def test_personnel_schedule_after_execution_not_plain_level():
    start = 'Art. 3. X is belast met de uitvoering van dit besluit.\n\nNIVEAU I\n\n'
    at(start + 'Afdeling A: Administratief personeel\n\nRang 16: Directeur\n\nRang 15: Adjunct',
       'NIVEAU I', 'heading')
    assert owner(*parts(start + 'Geen tekst.'), 'NIVEAU I')[1][0] == 'provision'


def test_report_opinion_and_disposition():
    text = ("Rapport au Roi.\n\nArticle 1er. Observations.\n\nPar ces motifs, Vu les circonstances, avis.\n\n"
            "Le secrétaire, X. AVIS DU CONSEIL D'ETAT Le Conseil d'Etat, section de législation, constate.")
    at(text, 'Par ces motifs', 'note')
    at(text, 'AVIS DU', 'heading')
    at(text, 'Le Conseil', 'note')


def test_opinion_after_instrument_heading():
    t = ("10 DECEMBRE 1998. - Arrêté royal autorisant le traitement\n\nRapport au Roi\n\n"
         "Considérations.\n\nPar ces motifs, Vu la demande.\n\nLe secrétaire. AVIS DU CONSEIL D'ETAT "
         "Le Conseil d'Etat, section de législation, constate.")
    at(t, 'Par ces motifs', 'note')
    at(t, 'AVIS DU', 'heading')
    at(t, 'Le Conseil', 'note')


def test_line_date_before_separately_identified_byline():
    for date, by in [('Donné à Bruxelles, le 9 mai 2016.', 'PHILIPPE Par le Roi : Le Ministre, X.'),
                     ('Bruxelles, le 12 janvier 1999.', 'Par le Gouvernement de la Communauté, X.')]:
        at('Art. 2. Le ministre est chargé de l’exécution. ' + date + '\n\n' + by, date, 'signature')


def test_local_date_rejects_prose_and_quoted_bylines():
    from compiler.frontends.multilang.adapter import _signed_end
    for t in ['Texte. Bruxelles, le 2 mai 2000.\n\nLes conditions restent en vigueur.',
              'Formule : « Texte.\n\nBruxelles, le 2 mai 2000.\n\nLe Ministre, X.']:
        assert not list(_signed_end(t, False))


def test_circular_with_notes_checklist():
    t = ('Chapitre I. - Objet\n\nTexte.\n\nChapitre II. - Décision\n\nTexte final.\n\n'
         'Bruxelles, le 16 mai 2014.\n\nLe Premier Ministre, X.\n\nNote « non close.\n\n')
    check = 'Annexe 1re : Liste de contrôle dans le cadre de la prospection du marché.'
    at(t + 'Fin de la circulaire. ' + check, check, 'annex')
    for lead in ('« Note. ', 'comme suit : '):
        assert owner(*parts(t + lead + check), check)[1][0] != 'annex'
