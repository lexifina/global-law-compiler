"""F12 (18 Dec 2026), V7's classes at ee7993d7 and F9's remainder: Justel concordance cells are not
articles; an attached document printed right after the signers ends the signature; the document's own
part titles and the act's report chapter titles end the text before them; a schedule title before a
restart; a sentence after a bare article is not an annex; quoted new text after a straight mark at a
line start; an article label at the end of a division title line; prose that cites dates is no sign-off."""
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


def provs(text):
    return [(lab, par) for k, lab, par, _ in rows(text) if k == 'provision']


def test_concordance_cells_after_justel_annex_are_not_articles():
    # 1987800433: "Art. 42" alone, "Art. 11 : abr. ...", "Art. 14 Art. 105" in annex III's concordance table
    text = ('Art. 41. Texte.\n\nArt. 42. Texte.\n\nArt. 60. Texte.\n\nArt. 61. Fin.\n\n'
            'Art. N1. ANNEXE I : TABLE DE CONCORDANCE\n\nArt. 1er : modif. L. 6.VII.73 Art. 54\n\n'
            'Art. 42\n\nArt. 6BIS, § 2, 6° : ins. L. 27.VI.78 Art. 43\n\nArt. 60\n\n'
            'Art. 11 : abr. l\'ARN60 du 22.VII.82\n\nArt. 14 Art. 105\n\nArt. 20 Disposition non reprise')
    assert [lab for lab, _ in provs(text)] == ['Art. 41', 'Art. 42', 'Art. 60', 'Art. 61', 'Art. N1']


def test_justel_annex_articles_with_a_stop_stay():
    text = ('Art. 1er. Texte.\n\nArt. 2. Fin.\n\nArt. N1. ANNEXE I. Convention\n\n'
            'Art. 1. Objet de la convention.\n\nArt. 2. Durée de la convention.')
    assert len(provs(text)) == 5


SIGNED = ('Arrêtent :\n\nArticle 1er. Les montants figurent dans le tableau joint en annexe.\n\n'
          'Bruxelles, le 28 janvier 2013.\n\nLa Ministre de l\'Intérieur, Mme J. MILQUET\n\n')


def test_uncaptioned_annex_table_after_signers_ends_the_signature():
    # 2013000084: the annex table follows the signers with no caption; its attestation ends it
    text = (SIGNED + 'Numéro de la zone Zonenummer\n\nNom de la zone Naam van de zone\n\n5267\n\nGenappe / Nivelles\n\n'
            '423.759\n\nVu pour être annexé à l\'arrêté ministériel du 28 janvier 2013.\n\n'
            'La Ministre de l\'Intérieur, Mme J. MILQUET')
    out = rows(text)
    kinds = [k for k, _, _, _ in out]
    assert kinds[-3:] == ['signature', 'annex', 'signature']
    assert out[-3][3].endswith('Mme J. MILQUET') and out[-2][3].startswith('Numéro de la zone')


def test_attached_document_after_signers_is_an_annex():
    body = 'Les sommes précitées doivent être versées, pour les dates précitées, au compte indiqué par le bénéficiaire. ' * 12
    out = rows(SIGNED + body)
    assert [k for k, _, _, _ in out][-2:] == ['signature', 'annex']


def test_publication_note_after_signers_stays():
    note = 'Documents parlementaires. - Chambre des représentants : session ordinaire 2012-2013, n° 53-2600/1. ' * 12
    out = rows(SIGNED + note)
    assert 'annex' not in [k for k, _, _, _ in out]


def test_prose_citing_dates_is_no_signoff():
    assert not L.CLOSING.match('Les lois des 20 décembre 2024, 25 mars 2025 et 30 juin 2025 fixent les crédits.')
    assert L.CLOSING.match('Bruxelles, le 28 janvier 2013.')


def test_next_roman_part_title_ends_an_unclosed_quotation():
    # 2006036230: "« In geval van ..." never closes; "IV. PARLEMENTAIRE CONTROLE ..." follows "III. ..."
    lines = ['I. ALGEMENE BEPALINGEN', '', 'Tekst.', '', 'II. ONDERRICHTINGEN', '', 'Tekst.', '',
             'III. KANTONHOOFDBUREAUS', '', '« In geval van gelijktijdige verkiezingen, kan de Regering bepalen.', '',
             'Meer tekst.', '', 'IV. PARLEMENTAIRE CONTROLE VAN DE STEMMING', '', 'De wet stelt een controle in.']
    qd = L.quote_depth(lines, [''] * len(lines))
    assert qd[12] and not qd[14] and not qd[16]


def test_schedule_title_before_a_restart_is_a_heading():
    # 2011009015: the fee schedule's title after the last article, then CHAPITRE Ier and Article 1er
    text = ('Arrête :\n\nArticle 76. Texte.\n\nArticle 77.\n\n31,28\n\nBAREME DES HONORAIRES EN MATIERE REPRESSIVE\n\n2011\n\n'
            'SCHAAL DER HONORARIA IN STRAFZAKEN\n\nCHAPITRE Ier. - Expertises médicales\n\n'
            'Article 1er. Il est alloué : 1° pour l\'examen 30 euros.')
    out = rows(text)
    assert ('heading', None, 'root', 'BAREME DES HONORAIRES EN MATIERE REPRESSIVE\n\n2011\n\n'
            'SCHAAL DER HONORARIA IN STRAFZAKEN') in out
    assert next(t for k, lab, _, t in out if lab == 'Article 77') == 'Article 77.\n\n31,28'


def test_report_chapter_title_followed_by_prose_ends_the_article_comment():
    # 2022033489: "HOOFDSTUK 2. - ..." then its own introduction, inside the comment on Artikel 1
    text = ('VERSLAG AAN DE VLAAMSE REGERING\n\nHOOFDSTUK 1. - Inleidende bepaling\n\n'
            'Artikel 1\n\nDit artikel stelt het toepassingsgebied vast.\n\n'
            'HOOFDSTUK 2. - Wijzigingen van titel II van het VLAREM\n\n'
            'Voor een overzicht wordt naar de algemene toelichting verwezen.\n\n'
            'Artikel 2\n\nDit artikel wijzigt artikel 1.1.2.')
    out = rows(text)
    assert ('heading', None, 'root', 'HOOFDSTUK 2. - Wijzigingen van titel II van het VLAREM') in out
    assert next(t for k, lab, _, t in out if lab == 'Artikel 1').endswith('toepassingsgebied vast.')


def test_sentence_after_bare_article_is_not_an_annex():
    # 2013035346: "### Artikel 30." then "Bijlage 4.4.2 van hetzelfde besluit ... wordt vervangen ..."
    lines = ['Besluit :', '', '### Artikel 29. Tekst.', '', '### Artikel 30.', '',
             'Bijlage 4.4.2 van hetzelfde besluit wordt vervangen door de bijlage die als bijlage I bij dit besluit is gevoegd.',
             '', '### Artikel 31. Tekst.']
    assert not any(z.startswith('ann:') for z in L.zones(lines))


def test_straight_mark_at_line_start_quotes_new_text_up_to_its_closer():
    # 2019014484: "... dont la teneur suit :" then '" Section III. - ...' and the inserted articles
    text = ('Arrête :\n\nArticle 7. Il est rétabli une section III comprenant les articles 18 et 19 dont la teneur suit :\n\n'
            '" Section III. - Des résidences d\'artistes\n\nArt. 18. Par résidence, il faut entendre l\'accueil.\n\n'
            'Art. 19. Le Gouvernement arrête un appel. "\n\nArticle 8. Le présent décret entre en vigueur.')
    out = provs(text)
    assert [lab for lab, par in out if par == 'root'] == ['Article 7', 'Article 8']


def test_straight_mark_at_line_start_without_closer_before_next_article():
    # 1995011014: the replacement text has no closing mark; the act's own Art. 3 is not quoted
    text = ('Arrête :\n\nArt. 2. L\'article 1 du même arrêté est remplacé par la disposition suivante :\n\n'
            '"Article 1. Le contrat couvre les accidents du travail.\n\n'
            'Art. 3. L\'article 4 est remplacé par la disposition suivante : "Les frais de sauvetage."\n\n'
            'Art. 4. Le présent arrêté entre en vigueur.')
    assert [lab for lab, par in provs(text) if par == 'root'] == ['Art. 2', 'Art. 3', 'Art. 4']


def test_article_label_ending_a_division_title_line():
    # 1999022439: "CHAPITRE VIII. - Disposition finale Art. 12." with the article's text on the next line
    text = ('Arrête :\n\nArt. 11. Sera punie une infraction.\n\nCHAPITRE VIII. - Disposition finale Art. 12.\n\n'
            'Les articles 3 et 8 entrent en vigueur six mois après.')
    out = rows(text)
    assert [lab for lab, _ in provs(text)] == ['Art. 11', 'Art. 12']
    assert ('heading', None, 'root', 'CHAPITRE VIII. - Disposition finale') in out


def test_bare_articles_after_left_out_ones_are_kept():
    # 2002022265: "Article 14." with text, then bare "Article 17." to "Article 20.", then "Article 21."
    text = ('Arrête :\n\nArticle 14. Texte.\n\nArticle 17.\n\nArticle 18.\n\nArticle 19.\n\nArticle 20.\n\n'
            'Article 21. Simplifications administratives')
    assert [lab for lab, _ in provs(text)] == ['Article 14', 'Article 17', 'Article 18', 'Article 19',
                                              'Article 20', 'Article 21']
