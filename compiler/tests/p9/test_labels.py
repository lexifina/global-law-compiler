"""P9 labels: BE per-act segmentation, scopes and counted suffixes (cases modelled on held acts)."""
from compiler.frontends.multilang import labels as LB


def seg(text, lang="fr"):
    return LB.segment(text, lang)


def keys(rows):
    """(scope path / label key, counted suffix); keys are label parts under the act."""
    return [("/".join(r["scope"] + [r["key"]]), r["suffix"]) for r in rows]


def test_plain_articles_no_suffix():
    t = "Article 1er. Le présent arrêté règle.\nArt. 2. Le ministre est chargé.\nArt. 2bis. Texte.\n"
    rows = seg(t)
    assert [r["key"] for r in rows] == ["1", "2", "2bis"]
    assert all(r["suffix"] == 0 for r in rows)


def test_report_before_formula_is_report_scope():
    t = ("RAPPORT AU ROI\nSire,\nArticle 1er. Cet article définit les notions.\n"
         "Article 2. L'article 2 mentionne le ministre.\nPHILIPPE, Roi des Belges,\nNous avons arrêté et arrêtons :\n"
         "Article 1er. Définitions.\nArt. 2. Le ministre.\n")
    rows = seg(t)
    ks = keys(rows)
    assert ("rpt:1/1", 0) in ks and ("1", 0) in ks and ("2", 0) in ks
    assert all(s == 0 for _, s in ks)


def test_opinion_quoting_amendment_does_not_end_report():
    # an opinion quotes "wat volgt :" amendments; only a sovereign formula ends the report
    t = ("VERSLAG AAN DE KONING\nSire,\nArt. 3. Artikel 3 wordt aangevuld met wat volgt :\n"
         "Art. 4. Het tweede lid.\nFILIP, Koning der Belgen,\nBesluit :\n"
         "Artikel 1. Definities.\nArt. 3. Tekst.\nArt. 4. Tekst.\n")
    rows = seg(t, "nl")
    ks = keys(rows)
    assert ("rpt:1/4", 0) in ks and ("4", 0) in ks
    assert all(s == 0 for _, s in ks)


def test_long_report_heading_line_opens_report():
    t = ("RAPPORT AU ROI Sire, " + "le présent projet vise à exécuter la loi. " * 20 + "\n"
         "Article 1er. Cet article précise le champ.\nNous avons arrêté et arrêtons :\nArticle 1er. Champ.\n")
    ks = keys(seg(t))
    assert ("rpt:1/1", 0) in ks and ("1", 0) in ks


def test_in_text_contents_list_dropped():
    t = ("Art. 1.\nArt. 2.\nArt. 3.\nArt. 4.\n"
         "Art. 1. Premier texte.\nArt. 2. Deuxième texte.\nArt. 3. Troisième.\nArt. 4. Quatrième.\n")
    rows = seg(t)
    assert [r["key"] for r in rows] == ["1", "2", "3", "4"]
    assert all(r["suffix"] == 0 for r in rows)


def test_quoted_article_gets_quote_scope():
    t = ("Art. 1. L'article 5 de la loi est remplacé par ce qui suit :\n"
         "« Le nouveau texte :\nArt. 5. Nouveau.\nArt. 6. Encore. »\nArt. 2. Entrée en vigueur.\n"
         "Art. 5. Texte propre.\n")
    ks = keys(seg(t))
    assert ("quote:_1/5", 0) in ks or ("art:1/quote:_1/5", 0) in ks, ks
    assert ("5", 0) in ks
    assert all(s == 0 for _, s in ks)


def test_straight_quote_closes_curly_quote():
    t = ('Art. 1. Le nom “Thomas More Kempen" est remplacé.\nArt. 2. Texte.\nArt. 3. Texte.\n')
    rows = seg(t)
    assert [r["scope"] for r in rows] == [[], [], []]


def test_unclosed_quote_beyond_qmax_is_not_a_quote():
    filler = "\n".join("ligne %d du texte." % i for i in range(LB.QMAX + 5))
    t = "Art. 1. Il est dit « sans fermeture.\n" + filler + "\nArt. 2. Texte.\nArt. 3. Texte.\n"
    rows = seg(t)
    assert [r["scope"] for r in rows] == [[], [], []]


def test_bilingual_annex_heading_opens_annex():
    t = ("Art. 1. Texte.\nArt. 2. Texte.\nAnnexe - Bijlage\nArt. 1. Modèle.\nArt. 2. Modèle.\n")
    ks = keys(seg(t))
    assert all(s == 0 for _, s in ks)
    assert sum(1 for k, _ in ks if k.startswith("ann:")) == 2


def test_formula_followed_by_partie_on_long_line():
    t = ("ALBERT II, Roi des Belges, " + "Vu la loi du 1er janvier 2000; " * 25
         + "Nous avons arrêté et arrêtons : PARTIE Ire. Dispositions générales.\n"
         "Article 1er. Champ.\nArt. 2. Texte.\n")
    rows = seg(t)
    assert [r["key"] for r in rows] == ["1", "2"]
    assert all(r["scope"] == [] for r in rows)


def test_source_duplicate_numbering_keeps_counted_suffix():
    # the source itself numbers two articles "Art. 11": a counted suffix, never a silent merge
    t = "Art. 10. Texte.\nArt. 11. Premier.\nArt. 11. Second.\nArt. 12. Texte.\n"
    rows = seg(t)
    assert [r["suffix"] for r in rows] == [0, 0, 2, 0]


def test_table_cell_heading_is_not_a_provision():
    # a concordance table in pipe cells: "Art. 3.13.1.4.1" followed by "|" is a cell, not a heading
    t = "Art. 1. Texte.\nArt. 2. Texte.\n\nArt. 3.13.1.4.1\n|\n\n|\n\nArt. 327\n|\nArt. 3.13.1.4.1\n|\n"
    assert keys(seg(t)) == [("1", 0), ("2", 0)]


def test_concordance_row_is_not_a_provision():
    t = "Art. 1. Texte.\nArt. 2. Texte.\nArt. 1 : Art. 250\nArt. 2 : modif. L. 22.VI.1976 Art. 301\n"
    assert keys(seg(t)) == [("1", 0), ("2", 0)]


def test_letter_prefix_joins_number():
    # Walloon code "Art. R. 2.", Flemish "Art. VI 30quater."; written label kept
    t = "Art. R. 1. Texte.\nArt. R. 2. Texte.\nArt. VI 30quater. Texte.\nArt. VI 31. Texte.\n"
    rows = seg(t)
    assert keys(rows) == [("r.1", 0), ("r.2", 0), ("vi.30quater", 0), ("vi.31", 0)]
    assert rows[0]["label_raw"] == "Art. R. 1"


def test_letter_prefix_prose_reference_is_not_a_heading():
    t = "Art. 1. Texte.\nArtikel V 51 van hetzelfde besluit wordt vervangen door wat volgt :\n"
    assert keys(seg(t)) == [("1", 0)]


def test_colon_label():
    t = "Art. 3:6. Texte.\nArt. 3:135. Texte.\n"
    assert keys(seg(t)) == [("3%3A6", 0), ("3%3A135", 0)]


def test_multilevel_point_under_article():
    t = "Art. 1. Texte.\nArt. 2. 01.3 Le ministre peut.\nArt. 2. 33.4 Par dérogation.\n"
    assert keys(seg(t)) == [("1", 0), ("2/pt:01.3", 0), ("2/pt:33.4", 0)]


def test_second_sequence_restarting_at_one_opens_scope():
    # an annexed regulation numbered again from article 1, after the signature
    t = ("Article 1er. Texte.\nArt. 2. Entre en vigueur.\nBruxelles, le 31 décembre 1997.\n"
         "Règlement de l'épreuve\nArticle 1er. Définitions.\nArt. 2. Demande.\nArt. 3. Partie.\n")
    assert keys(seg(t)) == [("1", 0), ("2", 0), ("seq:2/1", 0), ("seq:2/2", 0),
                            ("seq:2/3", 0)]


def test_same_key_repeat_without_restart_keeps_suffix():
    # without a new article 1 the counted suffix stays (no silent new scope)
    t = "Art. 1. A.\nArt. 2. B.\nArt. 3. C.\nArt. 2. D.\n"
    assert [r["suffix"] for r in seg(t)] == [0, 0, 0, 2]


def test_codex_letter_segments():
    t = "Art. LI.TII.2. Le rang.\nArt. LI.TII.5. Les grades.\n"
    assert keys(seg(t)) == [("li.tii.2", 0), ("li.tii.5", 0)]


def test_regional_variant_is_alt_key():
    # Justel prints one article per Region or Community: "(REGION WALLONNE)"
    t = ("Art. 4. Texte.\nArt. 4. (REGION FLAMANDE) Texte.\nArt. 4. (REGION WALLONNE)\n"
         "Art. 2. (COMMUNAUTE FRANÇAISE) (Abrogé)\n")
    assert keys(seg(t)) == [("4", 0), ("4/alt:region-flamande", 0), ("4/alt:region-wallonne", 0),
                            ("2/alt:communaute-francaise", 0)]


def test_inserted_numbered_article_under_amending_article():
    t = "Art. 1. Texte.\nArt. 2. 2-2. - § 1er. Les éditeurs.\nArt. 2. 2-3. - § 1er. L'exercice.\nArt. 3. 5 - Coopération.\nArt. 3. 6 - Droits.\n"
    assert keys(seg(t)) == [("1", 0), ("2/pt:2-2", 0), ("2/pt:2-3", 0), ("3/pt:5", 0), ("3/pt:6", 0)]


def test_latin_with_trailing_number():
    t = "Art. 259bis -1 § 1er. Le Conseil.\nArt. 259bis -3 § 1er. Les membres.\nArt. 723bis1. A.\nArt. 723bis2. B.\n"
    assert keys(seg(t)) == [("259bis-1", 0), ("259bis-3", 0), ("723bis1", 0), ("723bis2", 0)]


def test_underscore_codex_prefix():
    t = "Art. D_II.8.COMMUNAUTE_GERMANOPHONE. * Texte.\nArt. D_II.21.COMMUNAUTE_GERMANOPHONE. * Texte.\n"
    assert [k for k, _ in keys(seg(t))] == ["d.ii.8/alt:communaute-germanophone",
                                            "d.ii.21/alt:communaute-germanophone"]


def test_side_by_side_translation_same_number():
    t = ("Article 5.Indemnité de déplacement\n\n0,47\n\nArtikel 5. Kilometervergoeding\n\n"
         "Art. 7. Il est alloué pour le prélèvement de sang et pour l'examen des pièces\n\n"
         "Art. 7. Er wordt toegekend voor het afnemen van bloed of urine op een levend persoon\n")
    rows = seg(t)
    assert [r["suffix"] for r in rows] == [0, 0, 0, 0]
    assert rows[1]["block_lang"] != rows[0]["block_lang"]


def test_same_number_same_language_still_counted():
    t = ("Art. 3. Le présent arrêté entre en vigueur le jour de sa publication.\n\n"
         "Art. 3. Le ministre est chargé de l'exécution du présent arrêté.\n")
    assert [r["suffix"] for r in seg(t)] == [0, 2]


def test_future_law_variant():
    t = "Art. 94.[1 Par dérogation à l'article 7.]1\n\nArt. 94 DROIT FUTUR. <Abrogé par DCFL 2025-12-19/57>\n"
    assert [k for k, _ in keys(seg(t))] == ["94", "94/alt:droit-futur"]


def test_side_by_side_pairs_after_first_confirmed_pair():
    t = ("Article 5. Il est alloué une indemnité de déplacement pour les experts.\n\n"
         "Artikel 5. Er wordt een kilometervergoeding toegekend aan de deskundigen.\n\n"
         "Art. 9. 12,50\n\nArt. 9. 12,50\n\nArt. 10. 7,00\n\nArt. 10. 7,00\n")
    rows = seg(t, "und")                     # BE files carry no reliable language tag
    assert [r["suffix"] for r in rows] == [0] * 6
    assert [r["block_lang"] for r in rows] == ["fr", "nl", "fr", "nl", "fr", "nl"]


def test_no_pair_without_confirmed_translation():
    t = "Art. 9. 12,50\n\nArt. 9. 12,50\n"
    assert [r["suffix"] for r in seg(t, "und")] == [0, 2]


def test_label_joined_to_text_without_space():
    """Held BE texts (e.g. arrete/securite-sociale/2016/2016022416): "Article 1er.A l'annexe I ..."."""
    t = ("Article 1er.A l'annexe I de l'arrêté royal, l'inscription est remplacée.\n"
         "Art. 2.L'article 5 est abrogé.\nArt. 3.S'il y a lieu, le ministre statue.\n"
         "Art. 4.M. D. REYNDERS est nommé.\nArt. 5. Le ministre est chargé.\n")
    rows = seg(t)
    assert [r["key"] for r in rows] == ["1", "2", "3", "4", "5"]
    assert all(r["suffix"] == 0 for r in rows)


def test_joined_letter_label_kept():
    assert LB.heading("Art. 1.A.")["key"] == "1.a"
    assert LB.heading("Art. 3.A. Le ministre")["key"] == "3.a"
    assert LB.heading("Art. 1.B l'x") is None
    assert LB.heading("Art. 5 de la loi du 3 mai") is None


def test_point_and_version_label_witnesses():
    # Prefixes alone are identical on adjacent budget items and regional versions.
    rows = seg('Art. 2. 01.3 Le ministre peut.\nArt. 2. 01.4 Le ministre doit.\n'
               'Art. 3. (REGION WALLONNE)\nCas.\nArt. 3_REGION_FLAMANDE DROIT FUTUR.*\nCas.\n'
               'Art. 4 DROIT FUTUR. Texte.')
    assert [r['label_raw'] for r in rows] == ['Art. 2. 01.3', 'Art. 2. 01.4', 'Art. 3. (REGION WALLONNE)',
                                               'Art. 3_REGION_FLAMANDE DROIT FUTUR', 'Art. 4 DROIT FUTUR']
    assert rows[3]['key'] == '3/alt:region-flamande-droit-futur'


def test_staffing_columns_in_article_and_forms():
    forms = [
        'Article 1er.§ 1er. Le cadre organique du service est fixé comme suit : Directeur . . . . . 1',
        'Article 1er.Le plan du personnel est fixé comme suit : Niveau A . . . . . 1',
        'Art. 3. Le tableau est remplacé par : Personnel . . . . . . 6',
        'Art. 4. De leertrajectbegeleider oefent zijn opdracht uit in de werkgebieden................',
        'Art. 5. (.....) <AR 2000-01-01/44, art. 2, 002>',
    ]
    assert [LB.heading(s)['key'] for s in forms] == ['1', '1', '3', '4', '5']
    for toc in ['Art. 1er. Dispositions ... . 9', 'Art. 5...........Art. 42',
                'Art. 3. Le cadre du personnel et les règles de procédure . . . . . 120']:
        assert LB.heading(toc) is None


def test_justel_word_after_joined_full_stop():
    for s in ['Article 1er.II est créé une commission.', 'Article 1er.I1 est fixé une limite.']:
        assert LB.heading(s)['label_raw'] == 'Article 1er'
    assert LB.heading('Article 1er.II. Règle.')['key'] == '1.ii'


def test_table_after_prose_and_cell():
    line = 'Art. 11. In dit artikel worden de minimumweddeschalen bepaald.'
    assert [r['key'] for r in seg(line + '\n\n|\n\nArt. 12.\n\n|')] == ['11']


def test_parallel_agreement_labels():
    assert LB.heading('ARTICLE 2.')['label_raw'] == 'ARTICLE 2'
    assert LB.heading('ARTIKEL 11. Titel')['key'] == '11'
    assert LB.heading('Art 4. Le ministre est chargé.')['label_raw'] == 'Art 4'
    assert LB.heading('Art 4 de la loi') is None
    assert LB.mid_heading('Chapitre II. - Portée Art 24. § 1er. Les services...')['key'] == '24'
