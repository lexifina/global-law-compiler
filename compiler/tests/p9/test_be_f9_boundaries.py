"""F9 (18 Dec 2026): an unclosed quotation ends at the act's next article; successor articles on
dotted lines (short lines, inside a quotation, decimal numbers); joined Latin labels; annex captions
as annex nodes (review ruling); run-in contents kept whole; a sign-off ends at its attachments."""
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


def test_unclosed_quotation_ends_at_next_article():
    # 2002031029: "Art. 7. ... est complété par l'alinéa suivant : « Pour l'exercice ..." never closes
    text = ('Arrête :\n\nArt. 6. Le mot "francs" est remplacé par le mot "euro".\n\n'
            'Art. 7. L\'article 2 du même arrêté est complété par l\'alinéa suivant : « Pour l\'exercice 2002, '
            'les modifications suivantes sont apportées aux formulaires.\n\n'
            'En dessous, la mention suivante est ajoutée : « Montants en euro ». Section III. - Concernant les '
            'taxes\n\nrégionales sur les sites abandonnés\n\n'
            'Art. 8. A l\'article 35 de l\'ordonnance du 13 avril 1995, le montant est remplacé.\n\n'
            'Art. 9. Le présent arrêté entre en vigueur le 1er janvier 2002.')
    assert provs(text) == [('Art. 6', 'root'), ('Art. 7', 'root'), ('Art. 8', 'root'), ('Art. 9', 'root')]


def test_division_title_before_the_next_article_leaves_the_quotation():
    text = ('Arrête :\n\nArt. 6. Texte.\n\nArt. 7. L\'article 2 est complété par l\'alinéa suivant : « Pour l\'exercice '
            '2002, les formulaires sont modifiés.\n\nTITRE 2. - Dispositions finales\n\n'
            'Art. 8. Le présent arrêté entre en vigueur le 1er janvier 2002.')
    out = rows(text)
    assert ('heading', None, 'root', 'TITRE 2. - Dispositions finales') in out
    assert [lab for lab, par in provs(text) if par == 'root'] == ['Art. 6', 'Art. 7', 'Art. 8']


def test_article_after_amending_formula_stays_quoted():
    # an unclosed quotation whose next line is introduced by "comme suit :" is the inserted text
    text = ('Arrête :\n\nArt. 5. Dans la loi, l\'article 6 est rédigé comme suit : «\n\n'
            'Art. 6. Le texte inséré.\n\nArt. 7. Le présent arrêté entre en vigueur.')
    out = provs(text)
    assert [lab for lab, _ in out[:2]] == ['Art. 5', 'Art. 6'] and out[1][1] != 'root'


def test_quotation_closed_later_keeps_inserted_article():
    text = ('Arrête :\n\nArt. 5. Dans la loi, il est inséré un article 6 rédigé comme suit : « Texte.\n\n'
            'Art. 6. Le texte inséré.\n\nLa suite du texte inséré. »\n\nArt. 6. Le présent arrêté entre en vigueur.')
    out = provs(text)
    assert [lab for lab, _ in out] == ['Art. 5', 'Art. 6', 'Art. 6']
    assert out[1][1] != 'root' and out[2][1] == 'root'      # the quoted article is the host's child


def test_stray_guillemet_inside_a_word_does_not_quote_the_act():
    # 1984921225: "particulier«res" (a mistyped è) opened a quotation over the act's next 28 articles
    text = ('Arrête :\n\nArt. 10. (Si le règlement prévoit, en raison de circonstances particulier«res, une '
            'cotisation réduite, celle-ci est prise en considération.)\n\nArt. 11. Les délégués sont désignés.\n\n'
            'Art. 12. L\'agrément est accordé par le Ministre.')
    assert provs(text) == [('Art. 10', 'root'), ('Art. 11', 'root'), ('Art. 12', 'root')]


def test_joined_latin_label():
    h = L.heading("Article 72quater.A l'article 13, § 1er, de l'arrêté")
    assert (h['key'], h['label_raw'], h['rest'][:12]) == ('72quater', 'Article 72quater', "A l'article ")
    assert L.heading('Article 13ter.A partir de l\'année 2022')['key'] == '13ter'
    assert L.heading('Art. 1.A.')['key'] == '1.a'                   # a mixed label stays whole


def test_short_dotted_successor_articles():
    text = ('Arrête :\n\nArt. 20. Le collège statue.\n\nArt. 21. ( ..... ) <ORD 16-6-1976, art. 8>\n\n'
            'Art. 22. Cette convention entre en vigueur le ........................ 20 ........\n\n'
            'Art. 23. Le présent arrêté entre en vigueur.')
    assert [lab for lab, _ in provs(text)] == ['Art. 20', 'Art. 21', 'Art. 22', 'Art. 23']
    toc = 'Arrête :\n\nArt. 1er. Objet.\n\nArt. 2. Définitions . . . . . . . 4\n\nArt. 3. Fin.'
    assert 'Art. 2' not in [lab for lab, _ in provs(toc)]       # a contents row: leader, page number


def test_dotted_decimal_successor_inside_quotation():
    text = ('Arrête :\n\nArt. 15. Au même arrêté, il est inséré ce qui suit : «\n\nArt. 5.43.3.14. Le texte.\n\n'
            'Art. 5.43.3.15. En dérogation aux valeurs, vermeld au tableau . . . . . . 20 mg, gelden voor '
            'stookinstallaties de volgende waarden in de periode van 1 januari 2016 tot 30 juni 2020. »\n\n'
            'Art. 16. Le présent arrêté entre en vigueur.')
    out = provs(text)
    assert [lab for lab, _ in out] == ['Art. 15', 'Art. 5.43.3.14', 'Art. 5.43.3.15', 'Art. 16']
    assert out[1][1] == out[2][1] != 'root'


def test_article_introducing_a_table_is_not_a_cell():
    # 2017014210: "Art. 5.43.3.15. In afwijking ..., uitgedrukt in mg/Nm3:" then the pipe table
    text = ('Arrête :\n\nArt. 1. Objet.\n\nArt. 2. In afwijking van de geldende waarden gelden voor de installaties '
            'de volgende emissiegrenswaarden, uitgedrukt in mg/Nm3:\n\n|\n\n| NOX | 200 |\n\nArt. 3. Fin.')
    assert [lab for lab, _ in provs(text)] == ['Art. 1', 'Art. 2', 'Art. 3']


def test_agreement_caption_after_signature_is_an_annex():
    # 2004012122: "Annexe Commission paritaire ..." then the agreement's articles from 1
    text = ('Arrête :\n\nArt. 1er. La convention est rendue obligatoire.\n\nArt. 2. Le Ministre est chargé.\n\n'
            'Donné à Bruxelles, le 4 mai 2004.\n\nALBERT\n\n'
            'Annexe Commission paritaire pour les employés du commerce international\n\n'
            'CHAPITRE Ier. - Champ d\'application\n\nArticle 1er.La présente convention s\'applique.\n\n'
            'Art. 2. Fin.')
    out = rows(text)
    i = next(n for n, r in enumerate(out) if r[3].startswith('Annexe Commission'))
    assert out[i][:3] == ('annex', 'Annexe', 'root')
    assert out[i + 1][0] == 'heading'


def test_annex_caption_continuing_the_act_stays_a_heading():
    text = ('Arrête :\n\nArt. 1er. Objet.\n\nArt. 2. Texte.\n\n### Annexe\n\nArt. 3. Texte.\n\nArt. 4. Fin.')
    assert ('heading', None, 'root', '### Annexe') in rows(text)


def test_second_caption_of_one_annex_is_not_labelled_twice():
    text = ('Arrête :\n\nArt. 1er. Objet.\n\nDonné à Bruxelles, le 2 mai 2024.\n\n'
            'Annexe 4 à l\'arrêté royal du 2 mai 2024\n\nAnnexe 4 - RID\n\nLe texte de l\'annexe.')
    out = [r for r in rows(text) if r[3].startswith('Annexe 4')]
    assert [r[:2] for r in out] == [('annex', 'Annexe 4'), ('heading', None)]


def test_caption_and_its_annex_text_are_one_labelled_annex():
    # 2007023085 "Annexe II Pour la consultation du tableau, voir image" (one line);
    # 2017040795 "### Bijlage 2", a title, then "Bijlage 2. - Criteria ...": the annex piece keeps the label
    one = ('Arrête :\n\nArt. 1er. Objet.\n\nDonné à Bruxelles, le 2 mai 2024.\n\n'
           'Annexe II Pour la consultation du tableau, voir image\n\nVu pour être annexé à Notre arrêté.')
    two = ('Besluit :\n\nArtikel 1. Doel.\n\n### Bijlage 2\n\nBijlage 2 bij het ministerieel besluit van 21 december '
           '2007\n\nBijlage 2. - Criteria, vermeld in artikel 1\n\nDe tekst.')
    for text, lab, body in ((one, 'Annexe II', 'Annexe II Pour la consultation'), (two, 'Bijlage 2', 'Bijlage 2')):
        out = rows(text)
        labelled = [(r[1], r[3]) for r in out if r[0] == 'annex' and r[1]]
        assert len(labelled) == 1 and labelled[0][0] == lab and labelled[0][1].startswith(body)
        assert not any(r[0] == 'annex' and not r[1] and r[3].startswith(lab) for r in out)   # no unlabelled twin


def test_run_in_contents_are_one_note():
    # 2025007996: "TABLE DES MATIERES" then each part with its entries on one line
    text = ('Arrête :\n\nArt. 1er. Objet.\n\nAnnexe\n\nLe règlement.\n\nTABLE DES MATIERES\n\n'
            'Partie 1 Dispositions générales 1.1 Champ d\'application 1.1.1 Structure 1.1.2 Exemptions\n\n'
            'Partie 2 Classification 2.1 Dispositions générales 2.1.1 Introduction 2.1.2 Principes')
    out = rows(text)
    assert [r[0] for r in out if r[3].startswith('Partie')] == ['note', 'note']
    assert not any(r[3].startswith('1.1') for r in out)


def test_signoff_ends_at_attached_annexes():
    # 2007029364: the annexed decision's sign-off, then its annexes "AN. 1. 2.", "An. 1.4."
    form = ('CONDITIONS LEGALES D\'ACCES A LA FONCTION Les conditions visées au cadre 2 de l\'appel aux '
            'candidats sont les suivantes : ' + 'être titulaire d\'un titre requis; ' * 10)
    text = ('Arrête :\n\nArt. 5. La présente décision entre en vigueur.\n\nArt. 6. Fin.\n\n'
            'Fait à Bruxelles, le 13 juillet 2007.\n\nParties signataires de la présente décision : D. X, F. Y\n\n'
            + form + '\n\nAN. 1. 2.\n\n' + form + '\n\nAn. 1.6bis.\n\n' + form)
    out = rows(text)
    assert [r[:2] for r in out[3:]] == [('signature', None), ('annex', None), ('annex', 'AN. 1. 2'),
                                         ('annex', 'An. 1.6bis')]
    assert out[3][3].endswith('F. Y')
