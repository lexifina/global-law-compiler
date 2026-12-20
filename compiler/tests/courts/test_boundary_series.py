"""Controls for printed addresses, order runs and post-ruling materials."""
import pytest
from compiler.frontends.courts import adapter, ident


def rows(tmp_path, court, text, header='Titel\n\n'):
    out = {}
    info = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    raw = (header + text).encode()
    adapter.emit(out, court, info, 'doc.txt', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    return [(n['kind'], n.get('label_raw'), raw[a:b].decode())
            for n in out['node'] for _, a, b, *_ in n['segments']]


@pytest.mark.parametrize('cue, labels, sep', [
    ('D E C I D E :\n--------------\n\n', ('Article 1er', 'Article 2', 'Article 3'), '\n'),
    ('DÉCIDE :\n', ('Article premier', 'Article 1er bis', 'Article 2'), '\n\n'),
    ('DÉCIDE : ', ('ARTICLE 1ER', 'ARTICLE 2', 'ARTICLE 3'), ' '),
])
def test_fr_distinct_orders(tmp_path, cue, labels, sep):
    items = [lab + ' : Rejet.' for lab in labels]
    r = rows(tmp_path, 'fr-ce', 'Considérant que la demande est tardive ;\n' + cue + sep.join(items))
    if '---' in cue:
        assert ('furniture', None, '--------------') in r
    assert [(m, s) for k, m, s in r if k == 'paragraph' and s.startswith(('Article', 'ARTICLE'))] == list(zip(labels, items))


def test_quoted_order_not_labelled(tmp_path):
    r = rows(tmp_path, 'fr-ce', 'Considérant que la demande est tardive ;\nDÉCIDE :\n'
             'Le code dispose : «\nArticle 1er : A.\nArticle 2 : B.\n».')
    assert not any(m for _, m, _ in r)


NL = 'Overwegingen\n\n' + 'Het beroep wordt behandeld. ' * 24 + '\n\nBeslissing\n\nHet beroep is ongegrond.\n\n'


@pytest.mark.parametrize('court, signer, cue', [
    ('nl-rvs', 'Aldus vastgesteld.', 'BIJLAGE'),
    ('nl-rvs', 'Aldus vastgesteld.', '17.  BIJLAGE'),
    ('nl-rvs', 'Aldus vastgesteld.', '282-886.  BIJLAGE - Wettelijk kader'),
    ('nl-crvb', 'Deze uitspraak is gedaan door de kamer.', 'Bijlage: bij deze uitspraak'),
])
def test_nl_signature_ends(tmp_path, court, signer, cue):
    end = signer + '\n\nUitgesproken in het openbaar op 2 mei 2024\n\n'
    law = '\n\nWet\n\nArtikel 4\n\n1. De wet.'
    r = rows(tmp_path, court, NL + end + cue + law)
    marker = cue[cue.lower().index('bijlage'):]
    assert [s for k, _, s in r if k == 'signature'] == [end.rstrip()]
    if cue != marker:
        assert ('furniture', None, cue[:cue.index(marker)].strip()) in r
    assert ('heading', None, marker) in r
    assert ('annex', None, marker + law) in r
    assert ('paragraph', None, 'Artikel 4') in r


def test_nl_reference_not_annex(tmp_path):
    r = rows(tmp_path, 'nl-rvs', NL + 'Bijlage 2 bij de wet is genoemd.\n\nAldus vastgesteld.')
    assert not any(k == 'annex' for k, _, _ in r)


@pytest.mark.parametrize('court,labels,sep', [
    ('pt-stj', ['3)', '4)'], ' '), ('pt-tc', ['W)', 'X)'], ' '),
    ('pt-tc', ['IX)', 'X)'], ' '), ('nl-rvs', ['i.', 'j.'], '\xa0 '),
    ('nl-crvb', ['1.1.', '1.2.'], ''),
])
def test_printed_labels(tmp_path, court, labels, sep):
    r = rows(tmp_path, court, '\n\n'.join(lab + sep + 'Texto.' for lab in labels))
    assert [m for k, m, s in r if k == 'paragraph' and s != 'Titel'] == labels


def test_cz_wrapped_reference(tmp_path):
    r = rows(tmp_path, 'cz-us', 'Rozhodnutí č. j.\n\n29\nCo   407/99-62, a rozsudek.\n\n29\nRozhodnutí.')
    assert not any(m for _, m, s in r if '407/99' in s)
    assert ('paragraph', '29', '29\nRozhodnutí.') in r


def test_nl_long_tail(tmp_path):
    end = 'Aldus vastgesteld.\n\nUitgesproken in het openbaar op 5 mei 2023\n\n123.\n\n'
    law = '\n\nArtikel 2\n\n' + ('Tekst. ' * 200).rstrip()
    r = rows(tmp_path, 'nl-rvs', NL + end + 'BIJLAGE I' + law + '\n\nBIJLAGE II' + law)
    assert [s for k, _, s in r if k == 'signature'] == [end.rstrip()]
    assert [s for k, _, s in r if k == 'annex'] == ['BIJLAGE I' + law, 'BIJLAGE II' + law]
    assert ('heading', None, 'Beslissing') in r


def test_fr_inline_stops(tmp_path):
    r = rows(tmp_path, 'fr-ce', 'DÉCIDE : ARTICLE 1ER - Rejet. ARTICLE 2. - Notification.')
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['ARTICLE 1ER', 'ARTICLE 2']


def test_fr_inline_contrast(tmp_path):
    r = rows(tmp_path, 'fr-ce', 'DÉCIDE :\nArticle 1er : Rejet. Voir Article 2.1 du code.\nArticle 2 : Notification.')
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['Article 1er', 'Article 2']


def test_fr_legacy_suffix(tmp_path):
    r = rows(tmp_path, 'fr-ce', 'DÉCIDE : ARTICLE 1ERâ - Rejet. ARTICLE 2â - Notification.')
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['ARTICLE 1ER', 'ARTICLE 2']


def test_nl_postscript(tmp_path):
    marker = 'Bijlage bij ' + 'de bepaling en ' * 11 + 'de uitspraak:'
    end = 'Aldus gegeven door de kamer.\n\n(get.)\n\n(get.)'
    r = rows(tmp_path, 'nl-crvb', NL + end + '\n\n' + marker + '\n\nArtikel 1\nDe wet.\nArtikel 2\nHet besluit.')
    assert ('signature', None, end) in r
    assert ('heading', None, marker) in r
    assert ('paragraph', None, 'Artikel 2\nHet besluit.') in r


def test_nl_article_extract(tmp_path):
    end = 'Deze uitspraak is gedaan door de Raad.'
    law = 'Artikel 4\n\nBepaling.'
    r = rows(tmp_path, 'nl-rvs', NL + end + '\n\n' + law)
    assert ('signature', None, end) in r
    assert ('annex', None, law) in r
    assert ('paragraph', None, 'Artikel 4') in r


def test_nl_article_prose(tmp_path):
    end = 'Aldus vastgesteld.\n\nArtikel 4 wordt genoemd.'
    r = rows(tmp_path, 'nl-rvs', NL + end)
    assert ('signature', None, end) in r


@pytest.mark.parametrize('court, lines, labels', [
    ('pt-sta', ['A - Texto.', 'B - Texto.', 'C - Texto.'], ['A -', 'B -', 'C -']),
    ('pt-stj', ['i. Texto.', 'ii. Texto.', 'iii. Texto.'], ['i.', 'ii.', 'iii.']),
    ('pt-stj', ['A - Texto.', 'Texto.', 'B - Texto.', 'Texto.', 'C - Texto.'], ['A -', 'B -', 'C -']),
    ('pt-tc', ['Z) Texto.', 'AA) Texto.', 'BB) Texto.', 'CC) Texto.'], ['Z)', 'AA)', 'BB)', 'CC)']),
    ('pt-stj', ['A - Texto.', 'Texto.', 'I - Exemplo.', 'v. o acórdão.', 'CC) Texto.'], []),
    ('nl-rvs', ['i. Tekst.', 'j. Tekst.', 'j. Tekst.'], ['i.', 'j.', 'j.']),
])
def test_address_peers(tmp_path, court, lines, labels):
    r = rows(tmp_path, court, '\n\n'.join(lines))
    assert [m for k, m, _ in r if m] == labels


@pytest.mark.parametrize('court', ['pt-sta', 'pt-stj'])
def test_summary_context(tmp_path, court):
    text = '## Sumário\n\nUma decisão.\n\n## Texto Integral\n\nDecisão.'
    r = rows(tmp_path, court, text)
    assert ('heading', None, '## Sumário') in r
    assert ('header', None, '## Sumário\n\nUma decisão.') in r
    assert ('heading', None, '## Texto Integral') in r


def test_nl_subheadings(tmp_path):
    r = rows(tmp_path, 'nl-rvs', 'Overwegingen\n\n1. Tekst.\n\nHET PLAN\n\nToetsingskader\n\n2. Tekst.')
    assert [s for k, _, s in r if k == 'heading'] == ['Overwegingen', 'HET PLAN', 'Toetsingskader']


def test_nl_caps_contrast(tmp_path):
    r = rows(tmp_path, 'nl-rvs', 'HET PLAN\n\nOverwegingen\n\n1. Tekst.\n\nGEEN BESLUIT.\n\n2. Tekst.')
    assert [s for k, _, s in r if k == 'heading'] == ['Overwegingen']


@pytest.mark.parametrize('series', [('AA)', 'BB)', 'CC)'), ('i.', 'ii.', 'iii.'), ('A -', 'B -', 'C -')])
def test_no_implied_header_inside_series(tmp_path, series):
    r = rows(tmp_path, 'pt-stj', '\n\n'.join(x + ' Texto.' for x in series), header='')
    assert tuple(m for k, m, _ in r if m) == series


@pytest.mark.parametrize('cue, first, relief', [
    ('', 'Article ler', 'La requête est rejetée.'),
    ('', 'Article ler', 'Le jugement est annulé.'),
    ('', 'Article ler', "Il n'y a pas lieu de statuer."),
    ('', 'Article premier', 'Le jugement est annulé.'),
    ('DÉCIDE :\n', 'Article ler', 'Rejet.'),
    ('DÉCIDE :\n', 'ARTICLE LER', 'Rejet.'),
])
def test_first_order_glyph(tmp_path, cue, first, relief):
    # Older editions confuse the digit one and a letter. Keep exactly the
    # printed glyph; only its position in an operative series is inferred.
    tail = first + ' : ' + relief + '\nArticle 2 : La présente décision sera notifiée.'
    r = rows(tmp_path, 'fr-ce', 'Vu la demande ;\nConsidérant la demande ;\n' + cue + tail)
    assert any(k == 'operative_part' and s.endswith(tail) for k, _, s in r)
    assert [m for k, m, s in r if k == 'paragraph' and m] == [first, 'Article 2']


@pytest.mark.parametrize('change', ['quoted', 'skip', 'no_notice', 'no_relief'])
def test_first_glyph_not_an_order(tmp_path, change):
    text = 'Article ler : La requête est rejetée.\nArticle 2 : La présente décision sera notifiée.'
    text = {'quoted': '«\n' + text + '\n»', 'skip': text.replace('Article 2', 'Article 4'),
            'no_notice': text.replace('sera notifiée', 'est citée'),
            'no_relief': text.replace('La requête est rejetée', 'Texte cité')}[change]
    r = rows(tmp_path, 'fr-ce', 'Vu la demande ;\nConsidérant la demande ;\n' + text)
    assert not any(k == 'operative_part' for k, m, s in r)


@pytest.mark.parametrize('court', ['nl-rvs', 'nl-crvb'])
@pytest.mark.parametrize('one,two', [('BIJLAGE 1 - Wet', 'BIJLAGE 2 - Besluit'),
                                     ('Bijlage 1', 'Bijlage 2'), ('Bijlage I: Wet', 'Bijlage II: Regels'),
                                     ('Bijlage 1- Wettelijk kader', 'Bijlage 2')])
def test_nl_numbered_tails(tmp_path, court, one, two):
    end = 'Aldus vastgesteld.\n\nUitgesproken in het openbaar op 5 mei 2023\n\n123.'
    text = '\n\nBijlage 3 bij de wet wordt genoemd.'
    r = rows(tmp_path, court, NL + end + '\n\n' + one + text + '\n\n' + two + text)
    assert [s for k, _, s in r if k == 'signature'] == [end]
    assert [s for k, _, s in r if k == 'annex'] == [one + text, two + text]


@pytest.mark.parametrize('stop', ['.-', ' -', '. -'])
def test_old_abbreviated_order(tmp_path, stop):
    t = 'DECIDE : ART. 1ER' + stop + ' REJET. ART. 2' + stop + ' NOTIFICATION.'
    r = rows(tmp_path, 'fr-ce', 'CONSIDERANT LES MOTIFS ; ' + t)
    assert any(k == 'operative_part' and s.startswith(t) for k, _, s in r)
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['ART. 1ER', 'ART. 2']


@pytest.mark.parametrize('action', ["Il est donné acte du désistement.", "L'intervention est admise.",
                                    "Il sera sursis à l'exécution.", "Il n'y a lieu de statuer."])
@pytest.mark.parametrize('notice', [': la présente décision sera notifiée.', ': La présente ordonnance sera notifiée.',
                                    ': : La présente décision sera notifiée.', '. - La présente décision sera notifiée.',
                                    ': La présente décison sera notifiée.', ': La présent décision sera notifiée.',
                                    ': La présente décision est notifiée.'])
def test_final_relief_notice(tmp_path, action, notice):
    tail = 'Article ler : ' + action + '\nArticle 2 ' + notice
    r = rows(tmp_path, 'fr-ce', 'Considérant la demande ;\n' + tail)
    assert any(k == 'operative_part' and s.endswith(tail) for k, _, s in r)
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['Article ler', 'Article 2']


@pytest.mark.parametrize('notice', ['La présente décison sera notifiée.', 'La présente ordonnance sera notifiée.'])
def test_no_relief_variant(tmp_path, notice):
    text = 'Article 1er : Texte cité.\nArticle 2 : ' + notice
    r = rows(tmp_path, 'fr-ce', 'Considérant la demande ;\n' + text)
    assert not any(k == 'operative_part' for k, _, _ in r)


@pytest.mark.parametrize('notice', [
    'La présente décision sera notifée à', 'La présente décisin sera notifiée à',
    'La présente décision sera notfiée à', 'La présente décision sera notifiéeà',
    'La présente décision sera notiiée à', 'La présene décision sera notifiée à',
    'La présentée décision sera notifiée à', 'La présentedécision sera notifiée à',
    'La présente décision sra notifiée à', 'L présente décision sera notifiée à',
    'La présente décision sera communiquée à', 'La présente décision sera transmise à',
    'Expédition de la présente décision sera transmise à', 'Le présent arrêt sera notifié à'])
def test_dispatch_notice_requires_relief(tmp_path, notice):
    text = 'Article 1er : La demande est rejetée.\nArticle 2 : ' + notice + ' la commune.'
    for change in ('', 'skip', 'quote', 'no relief'):
        tail = {'': text, 'skip': text.replace('Article 2', 'Article 4'), 'quote': '«\n' + text + '\n»',
                'no relief': text.replace('La demande est rejetée', 'Texte cité')}[change]
        r = rows(tmp_path, 'fr-ce', 'Considérant la mesure ;\n' + tail)
        assert any(k == 'operative_part' and s.endswith(tail) for k, _, s in r) == (not change)
        if change:
            assert not any(k == 'operative_part' for k, _, _ in r)


@pytest.mark.parametrize('action', ["L'amende est ramenée à 100.", 'Les motifs sont modifiés.',
                                    'La somme est portée à 300.', "L'intervention n'est pas admise.",
                                    'Le bénéfice est attribué.', 'Il est rétabli au rôle.',
                                    "Il n'y a plus lieu à statuer.", 'Avant de statuer, il sera procédé à un examen.'])
def test_adjustment_and_notice(tmp_path, action):
    tail = 'Article ler : ' + action + '\nArticle 2 : La présente décision sera notifiée.'
    r = rows(tmp_path, 'fr-ce', 'Considérant la mesure ;\n' + tail)
    assert any(k == 'operative_part' and s.endswith(tail) for k, _, s in r)
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['Article ler', 'Article 2']


@pytest.mark.parametrize('sep', ['<br>', '\n'])
def test_initial_decision_title(tmp_path, sep):
    text = sep.join(['DECISÃO', 'Vistos.', 'Art. 5º da Constituição Federal.', 'Decido.', 'DECISÃO', 'Rejeito.'])
    r = rows(tmp_path, 'br-stj', text, '')
    assert ('heading', None, 'DECISÃO') in r
    assert any(k == 'header' and s.startswith('DECISÃO') for k, _, s in r)
    assert not any(k == 'paragraph' and s.startswith('DECISÃO') for k, _, s in r)
    assert any(k == 'paragraph' and 'Art. 5º da Constituição Federal.' in s for k, _, s in r)
    contrast = rows(tmp_path, 'br-stj', 'DECISÃO RECORRIDA' + sep + 'Vistos.', '')
    assert not any(k == 'heading' for k, _, _ in contrast)


@pytest.mark.parametrize('court', ['pt-stj', 'pt-tc', 'pt-sta'])
@pytest.mark.parametrize('sep', ['\n', '\n\n'])
def test_pt_dash_peers(tmp_path, court, sep):
    text = sep.join(['1- Texto.', '2– Texto.', '3— Texto.', '5- Outro.', '6-01-2021'])
    r = rows(tmp_path, court, text)
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['1-', '2–', '3—']


def test_de_masthead_debris(tmp_path):
    r = rows(tmp_path, 'de-bgh', '6\nOL\n\nBUNDESGERICHTSHOF\n\nBESCHLUSS', '')
    assert ('furniture', None, '6\nOL') in r
    r = rows(tmp_path, 'de-bgh', '6\nDieser Absatz bleibt nummeriert.\n\nBUNDESGERICHTSHOF', '')
    assert ('paragraph', '6', '6\nDieser Absatz bleibt nummeriert.') in r


@pytest.mark.parametrize('ref', ['par.', 'ch.'])
def test_ch_cross_line_reference(tmp_path, ref):
    r = rows(tmp_path, 'ch-bger', 'Selon art. 8 ' + ref + '\n2 de la loi.\n2. Considérant ceci.')
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['2.']


@pytest.mark.parametrize('gap', ['\n', '\n\n                    - 11 -\n\n\f\n'])
def test_de_division_reference(tmp_path, gap):
    text = 'Die Gründe zu' + gap + 'I. 5. und\nI. 7. des Urteils.\nI. 8. Neue Gründe.'
    r = rows(tmp_path, 'de-bgh', text)
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['I.']


@pytest.mark.parametrize('start', ['Cons. que la cour', '- Cons. qu’il', 'Considerant que la cour',
                                   'considerant que la cour', ''])
def test_plea_reasons(tmp_path, start):
    plea = 'Sur le moyen tiré de ' + 'la conformité de la décision ' * (11 if not start else 1) + ':'
    r = rows(tmp_path, 'fr-ce', 'Considérant les faits ;\n' + plea + ' ' + start + '\nSuite.')
    assert ('heading', None, plea) in r
    r = rows(tmp_path, 'fr-ce', 'Considérant les faits ;\n' + plea + ' Conseil et avis.')
    assert not any(k == 'heading' and t.startswith('Sur le moyen') for k, _, t in r)


@pytest.mark.parametrize('prefix', ['DECIDE : - ', 'DECIDE : /', ''])
def test_order_chain(tmp_path, prefix):
    text = ('Considérant les faits ; ' + prefix + 'Article 1er - La requête est rejetée. '
            'Article 2 - Le surplus est rejeté.\nArticle 3 - La présente décision sera notifiée.')
    r = rows(tmp_path, 'fr-ce', text)
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['Article 1er', 'Article 2', 'Article 3']
    if not prefix:
        for modified in [text.replace('rejetée.', 'transcrite.'), text.replace('Article 2', 'Article 4'),
                         text.replace('; ', '; « ') + ' »']:
            r = rows(tmp_path, 'fr-ce', modified)
            assert not any(k == 'operative_part' for k, _, _ in r)


@pytest.mark.parametrize('title', ['II – Fundamentação', 'II. Fundamentos', 'Fundamentos'])
@pytest.mark.parametrize('link', ['Cumpre decidir.', '5. Cumpre apreciar e decidir.\n\n*',
                                  'Fundamentação da sentença impugnada.'])
def test_pt_direct_title(tmp_path, title, link):
    r = rows(tmp_path, 'pt-tc', link + '\n\n' + title + '\n\n3. O recurso.')
    assert [s for k, _, s in r if k == 'heading'] == [title]


def test_pt_fallback_title(tmp_path):
    r = rows(tmp_path, 'pt-stj', 'Cumpre decidir.\n\n3. O recurso.')
    assert ('heading', None, 'Cumpre decidir.') in r


def test_pt_compound_titles(tmp_path):
    h = ['I. — RELATÓRIO', 'II. — FUNDAMENTAÇÃO', 'III. — DECISÃO']
    r = rows(tmp_path, 'pt-stj', '\n\nTexto.\n\n'.join(h) + '\n\nNega-se provimento.')
    assert [s for k, _, s in r if k == 'heading'] == h


@pytest.mark.parametrize('prior', ['«Relata-se:\n\nII – Fundamentação\n\nTexto.»',
                                   '> II – Fundamentação\n> Texto.'])
@pytest.mark.parametrize('before', [True, False])
def test_pt_quoted_prior(tmp_path, prior, before):
    quote = 'Lê-se no acórdão anterior:\n\n' + prior
    direct = 'Cumpre decidir.\n\nII. Fundamentos\n\nTexto.'
    r = rows(tmp_path, 'pt-tc', '\n\n'.join([quote, direct] if before else [direct, quote]))
    assert [s for k, _, s in r if k == 'heading'] == ['II. Fundamentos']
    r = rows(tmp_path, 'pt-tc', quote)
    assert not any(k == 'heading' for k, _, _ in r)


@pytest.mark.parametrize('court', ['pt-tc', 'pt-stj'])
@pytest.mark.parametrize('sep', ['\n', '\n\n'])
def test_pt_mixed_dash_peers(tmp_path, court, sep):
    r = rows(tmp_path, court, sep.join(['1 - Texto.', '2– Texto.', '3 — Texto.']))
    assert [m for k, m, _ in r if k == 'paragraph' and m] == ['1', '2–', '3']


@pytest.mark.parametrize('sep', ['\n', '<br>', '\n\n'])
def test_br_statutory_run_keeps_prefix(tmp_path, sep):
    parts = ['Art. 168. Texto.', 'Art. 169. Outro.', 'Art. 170. Fim.']
    result = rows(tmp_path, 'br-stj', 'Dispõe:' + sep + sep.join(parts))
    paras = [v for k, _, v in result if k == 'paragraph']
    assert all(v in paras for v in parts)


def test_br_long_statutory_prefix(tmp_path):
    text = 'A regra ' * 212 + 'diz o Art. 85. Segundo o texto ' + 'vale ' * 600
    result = rows(tmp_path, 'br-stj', text)
    assert any(k == 'paragraph' and 'Art. 85. Segundo' in v for k, _, v in result)


@pytest.mark.parametrize('ff', ['', '\f'])
def test_de_folio_no_blank_line(tmp_path, ff):
    text = 'Gründe:\n\nEs gilt 10 - 7 - 1.\n' + ff + '- 7 -\nAuch hier.\n- 8 -'
    result = rows(tmp_path, 'de-bgh', text)
    assert [v for k, _, v in result if k == 'furniture'] == ['- 7 -', '- 8 -']
    assert any(k == 'paragraph' and '10 - 7 - 1.' in v for k, _, v in result)


@pytest.mark.parametrize('court', ['cz-ns', 'cz-us'])
@pytest.mark.parametrize('heading', ['O d ů v o d n ě n í (§ 243f odst. 3 o. s. ř.) :', 'Odůvodnění (§ 42):'])
def test_cz_heading_with_authority(tmp_path, court, heading):
    result = rows(tmp_path, court, 'takto:\n\nII. Text.\n' + heading + '\nVěc.\n')
    assert ('heading', None, heading) in result
    assert not any(k == 'heading' and '§' in v for k, _, v in rows(
        tmp_path, court, 'Odůvodnění (§ 42) se nepodává.\n\nText.'))


@pytest.mark.parametrize('court', ['pt-stj', 'pt-tc', 'pt-sta'])
@pytest.mark.parametrize('inner, current', [
    ('«a decisão”.', True), ('«a decisão».', True), ('«a decisão com “citação”.', False),
    ('«primeiro”. «segundo”. «terceiro.', False), ('«primeiro”. «terceiro “segundo»”.', False),
])
def test_pt_transition_after_nested_quote(tmp_path, court, inner, current):
    title = 'II – Fundamentação'
    text = ('«Parecer: ' + inner + '\n\nTermos».\n\nCumpre apreciar e decidir.\n\n' + title +
            '\n\n6. Texto».\n\n7. Fim».\n\nIII – Decisão')
    assert (('heading', None, title) in rows(tmp_path, court, text)) is current


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
@pytest.mark.parametrize('docket', ['19 196 WIA, 20/1779 WW', '18 1234 WMO15', '20 4567 ZW-V'])
def test_dutch_docket_not_address(tmp_path, court, docket):
    r = rows(tmp_path, court, docket + '\n\nOverwegingen\n\n19. 196 WIA\n\n19 De Raad volgt dit.')
    assert ('paragraph', None, docket) in r
    assert ('paragraph', '19.', '19. 196 WIA') in r
    assert ('paragraph', '19', '19 De Raad volgt dit.') in r


@pytest.mark.parametrize('title', ['Inleiding', 'Het oordeel van de Raad', 'Conclusie en gevolgen',
                                   'Aangevallen uitspraak', 'Beoordeling door de Raad'])
def test_dutch_printed_titles(tmp_path, title):
    out = {}
    raw = ('<doc><title>Gegevens</title><uitspraak><uitspraak.info><para>Gegevens</para>'
           '<bridgehead>SAMENVATTING</bridgehead></uitspraak.info>\n\n<para>Kort.</para>'
           '<section><title>OVERWEGINGEN</title><section><title>' + title + '</title>'
           '<para>1. De Raad overweegt.</para><para>Bijlage II</para><para>Artikel 1.</para></section>'
           '<para>Citaat: Inleiding</para></section><section><title>BESLISSING</title>'
           '<para>Het beroep is ongegrond.</para><para>Deze uitspraak is gedaan door de kamer.</para></section>'
           '<section><title>Bijlage</title><title>Inkomstenbesluit militairen</title>'
           '<para>Artikel 4</para><para>De regel.</para></section></uitspraak></doc>').encode()
    adapter.emit(out, 'nl-crvb', dict(decision_id='doc', source='snapshot commit ' + 'a' * 40),
                 'doc.xml', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    data = adapter.strip_markup(raw).encode()
    heads = [data[a:b].decode() for n in out['node'] if n['kind'] == 'heading' for _, a, b, *_ in n['segments']]
    assert not {'Gegevens', 'Bijlage II', 'Citaat: Inleiding'} & set(heads)
    assert title in heads and 'SAMENVATTING' in heads and 'Inkomstenbesluit militairen' in heads


@pytest.mark.parametrize('p', ['4', '17', '109'])
def test_repeated_page_number(tmp_path, p):
    text = f'Gründe:\n\n- {p} -\n\n\fTE\n\n- {p}--\n\nText.\n\n- 88--\n\n10 - 4-- 1.'
    r = rows(tmp_path, 'de-bgh', text)
    assert ('furniture', None, f'- {p}--') in r
    assert not any('88--' in v or '10 -' in v for k, _, v in r if k == 'furniture')


@pytest.mark.parametrize('service', ['Publique-se e intimem-se.', 'Publique-se. Intimem -se.',
                                     'Publique-se. Comunique-se.', 'Publique-se.\nIntime-\u200ese.',
                                     'Publique-se.\nIntimem-se.\nCumpra-se.'])
def test_terminal_service_only(tmp_path, service):
    date = 'Brasília (DF), 5 de maio de 2026.'
    base = 'VOTO\n' + 'Texto. ' * 90 + 'Decisão.\n'
    for quote in [False, True]:
        tail = ('\nMais fundamentos.' if quote else '') + '\n\n' + date
        r = rows(tmp_path, 'br-stj', base + service + tail)
        assert [v for k, _, v in r if k == 'signature'] == [date if quote else service + tail]


@pytest.mark.parametrize('sep', ['\n', '\n\n', '<br>', '<br/>', ' <BR> '])
@pytest.mark.parametrize('intro', ['EMENTA', 'VOTO'])
def test_br_summary_heads(tmp_path, sep, intro):
    titles = ['I. CASO EM EXAME', 'II. QUESTÕES EM DISCUSSÃO',
              'III. Razões de decidir:', 'IV. Dispositivo e tese']
    items = ['1. Trata-se de recurso.', '2. Discute-se a regra.', '3. Segue o parecer.', '4. Recurso desprovido.']
    series = sep.join(p for pair in zip(titles, items) for p in pair)
    r = rows(tmp_path, 'br-stj', intro + '\nRecurso. Art. 1. Texto.' + sep + series + '\nRELATÓRIO\nFatos.')
    assert [s for k, _, s in r if k == 'heading' and s in titles] == titles
    assert not any(k == 'operative_part' and 'Dispositivo' in s for k, _, s in r)
    for t in items:
        assert ('paragraph', t[:2], t) in r
    assert not any(m == '1.' and s.endswith('Texto.') for _, m, s in r)


@pytest.mark.parametrize('s', ['III. Dispositivo', 'III . DISPOSITIVO', 'IV. DISPOSITIVO E TESE DE JULGAMENTO'])
def test_br_summary_short(tmp_path, s):
    r = rows(tmp_path, 'br-stj', 'EMENTA\n3. Fundamentação.<br>' + s + '<br>4) Agravo desprovido.\nRELATÓRIO\nFatos.')
    assert ('heading', None, s) in r
    assert ('paragraph', '4)', '4) Agravo desprovido.') in r


def test_br_summary_joined(tmp_path):
    text = ('VOTO\nDecisão anterior. I. CASO EM EXAME1. Recurso. II. QUESTÃO EM DISCUSSÃO 2. Objeto.'
            'III. RAZÕES DE DECIDIR3. Razões. IV. DISPOSITIVO E TESE 4. Agravo desprovido.')
    r = rows(tmp_path, 'br-stj', text)
    for t in ('I. CASO EM EXAME', 'II. QUESTÃO EM DISCUSSÃO', 'III. RAZÕES DE DECIDIR', 'IV. DISPOSITIVO E TESE'):
        assert ('heading', None, t) in r
    assert ('paragraph', '3.', '3. Razões.') in r
    assert ('paragraph', '4.', '4. Agravo desprovido.') in r


@pytest.mark.parametrize('sentence', ['Vide III. Dispositivo', 'III. Dispositivo do acórdão anterior.',
                                      'A decisão menciona IV. DISPOSITIVO E TESE 4. Recurso.',
                                      'I. Caso em exame não demonstrado.', 'IV. Dispositivos'])
def test_br_summary_inline_reference(tmp_path, sentence):
    r = rows(tmp_path, 'br-stj', 'VOTO\nFatos.<br>' + sentence + '<br>Continua.')
    assert not any(k == 'heading' and ('dispos' in s.lower() or 'caso' in s.lower()) for k, _, s in r)


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
@pytest.mark.parametrize('title', ['Inleiding', 'Het oordeel van de Raad', 'Bijlage II'])
def test_dutch_repeated_title(tmp_path, court, title):
    raw = ('<doc><inhoudsindicatie>Tekst.</inhoudsindicatie><uitspraak><section>'
           '<title>OVERWEGINGEN</title><para>' + title + '</para><para>Vervolg.</para>'
           '<section><title>' + title + '</title><para>1. Eerste punt.</para>'
           '<para>2. Beoordeling van het hoger beroep</para><para>2.1. Tweede punt.</para>'
           '<para>2.2. De beoordeling volgt later.</para><para>3. Inleiding</para><para>3.1. Slot.</para>'
           '</section></section></uitspraak></doc>').encode()
    out = {}
    adapter.emit(out, court, dict(decision_id='doc', source='snapshot commit ' + 'a' * 40),
                 'doc.xml', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    data = adapter.strip_markup(raw).encode()
    leaves = [(n['kind'], data[a:b].decode()) for n in out['node'] for _, a, b, *_ in n['segments']]
    assert [k for k, s in leaves if s == title] == ['paragraph', 'heading']
    assert ('heading', '2. Beoordeling van het hoger beroep') in leaves
    assert ('heading', '3. Inleiding') in leaves
    assert ('paragraph', '2.2. De beoordeling volgt later.') in leaves


@pytest.mark.parametrize('court', ['de-bgh', 'ch-bger'])
def test_shared_german_calendar(tmp_path, court):
    r = rows(tmp_path, court, 'Ergebnis.\n12. Jänner 2021\n\n13. Regel')
    assert not any(m == '12.' for _, m, _ in r)
    assert ('paragraph', '13.', '13. Regel') in r


def test_shared_page_requires_dashes(tmp_path):
    r = rows(tmp_path, 'de-bgh', 'Gründe:\n\nText.\n—   9   —\nText.\n\n10\n\nText.')
    assert ('furniture', None, '—   9   —') in r
    assert not any(k == 'furniture' and v == '10' for k, _, v in r)


def test_br_summary_parenthesis_run(tmp_path):
    r = rows(tmp_path, 'br-stj', 'EMENTA\nI. Caso em exame<br>1) Pedido.<br>2) Fatos.<br>'
             'II. Questão em discussão<br>3) Questão.')
    for text in ('1) Pedido.', '2) Fatos.', '3) Questão.'):
        assert ('paragraph', text[:2], text) in r


@pytest.mark.parametrize('sep', ['<br>', ' <BR/> ', '\n'])
def test_br_summary_statute_continuation(tmp_path, sep):
    r = rows(tmp_path, 'br-stj', 'VOTO\nI. Caso em exame<br>1. Nos termos do Art.' + sep + '85. Conforme o texto.')
    assert any(k == 'paragraph' and 'Art.' + sep + '85.' in v for k, _, v in r)


def test_br_glued_point(tmp_path):
    r = rows(tmp_path, 'br-stj', 'EMENTA\nII. Questão em discussão: 2.Discute-se o prazo.\n'
             'III. Razões de decidir: 3. O prazo expirou.')
    assert ('paragraph', '2.', '2.Discute-se o prazo.') in r
