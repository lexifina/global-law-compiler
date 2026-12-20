"""FX14 (18 Dec 2026), courts NL: captions inside the facts and reasons are headings (ACC5, V38 #5 #24); a sentence
cut at a blank line after a word that never ends a Dutch sentence is one paragraph (nl-still-open-after-fx5-round);
a number alone, its caption and the first sub-number are one heading; an oral decision's record closes with
"Waarvan proces-verbaal." and its signing lines are the signature."""
import pytest

from compiler.frontends.courts import adapter, ident


def rows(tmp_path, court, text, header='Titel\n\n'):
    out = {}
    info = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    raw = (header + text).encode()
    adapter.emit(out, court, info, 'doc.txt', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    return [(n['kind'], n.get('label_raw'), raw[a:b].decode())
            for n in out['node'] for _, a, b, *_ in n['segments']]


BODY = ('Procesverloop\n\nHet college heeft een verweerschrift ingediend.\n\nOverwegingen\n\n'
        '4.1. De Raad stelt vast dat de feiten vaststaan.\n\n{x}\n\n4.2. Anders dan de rechtbank oordeelt de Raad.\n\n'
        'Beslissing\n\nDe Raad bevestigt de aangevallen uitspraak.\n\n'
        'Deze uitspraak is gedaan door A, in tegenwoordigheid van B als griffier.')


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
@pytest.mark.parametrize('caption', ['Beoordeling onderzoeksrapport', 'Maatregel (aangevallen uitspraak 2)',
                                     'Proceskosten', '09/6383 WAO', '- Belangenafweging',
                                     'Artikel 32, eerste lid, onder f, van de Wpg'])
def test_nl_caption_is_heading(tmp_path, court, caption):
    r = rows(tmp_path, court, BODY.format(x=caption))
    assert ('heading', None, caption) in r
    assert ('paragraph', '4.2.', '4.2. Anders dan de rechtbank oordeelt de Raad.') in r


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
@pytest.mark.parametrize('line', ['Utrecht, 27 september 2006', 'Bijlage II', 'het verzoek',
                                  'Namens appellant, geboren op [in] 1997, vertegenwoordigd door zijn ouders'])
def test_nl_line_that_is_no_caption(tmp_path, court, line):
    r = rows(tmp_path, court, BODY.format(x=line).replace('\n\n4.2. Anders', '\n\nAnders'))
    assert not any(k == 'heading' and s == line for k, _, s in r)


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
@pytest.mark.parametrize('left, right', [
    ('op grond van de', 'Algemene Ouderdomswet (AOW). Zij wonen in Spanje.'),
    ('in opdracht van de', 'BWB werkzaamheden uitgevoerd.'),
    ('ten bedrage van', 'ƒ 285.738,00 betaald.'),
    ('een loon van', 'f. 7.000,00 per maand ontvangen.'),
    ('vertegenwoordigen door', "’s-Gravenhage gevestigde advocaat."),
    ('de rapportage van H.P. Braam', 'd.d. 4 juli 2000 gelezen.'),
    ('tijdvak van', '104 weken eindigt.'),
    ('dat de wijziging geen terugwerkende kracht heeft', '(zie 4.3.3), met als gevolg dat het dagloon daalt.'),
    ('de arbeidsovereenkomst tussen werkgever C', 'en gedaagde is beëindigd.'),
    ('het griffierecht van in totaal', '€ 1.840,- vergoedt.'),
    ('noch haar gemachtigde', '- met bericht - zijn verschenen.'),
    ('dat de bouwwerken binnen het bestemmingsvlak mogen worden gebruikt voor wonen en', '(…)'),
    ('in de uitspraak van 21 december 2011 in de gevoegde zaken', 'C-411/10 en C-493/10 is dat beslist.'),
    ('bij de aangevallen uitspraak heeft de rechtbank', 'Midden-Nederland het beroep ongegrond verklaard.'),
    ('aanspraak op bijstand op grond van de Participatiewet', '(PW).'),
])
def test_nl_sentence_runs_on_over_blank_line(tmp_path, court, left, right):
    first = '4.1. Appellant heeft gesteld dat ' + left
    r = rows(tmp_path, court, BODY.format(x='De Raad volgt dit.').replace(
        '4.1. De Raad stelt vast dat de feiten vaststaan.', first + '\n\n' + right))
    assert ('paragraph', '4.1.', first + '\n\n' + right) in r


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
@pytest.mark.parametrize('left, right', [
    ('1° de bouw van een woning; of', '2° de antenne wordt verplaatst.'),
    ('de volgende verplichtingen:', 'a. het verstrekken van inlichtingen;'),
    ('de daar omschreven gebreken te herstellen, en', '- de Afdeling de uitkomst mede te delen.'),
    ('Uit artikel 7e van die verordening volgt dat', '(a) de lengte van een woonschip ten hoogste 20 m is;'),
])
def test_nl_list_item_stays_apart(tmp_path, court, left, right):
    first = '4.1. Het artikel luidt: ' + left
    r = rows(tmp_path, court, BODY.format(x='De Raad volgt dit.').replace(
        '4.1. De Raad stelt vast dat de feiten vaststaan.', first + '\n\n' + right))
    assert not any(s == first + '\n\n' + right for _, _, s in r)


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
@pytest.mark.parametrize('caption, heading', [
    ('5.2. Het hoger beroep tegen de aangevallen uitspraak', True), ('III. De procedure bij de rechtbank', True),
    ('2. De beoordeling.', True), ('4. Waterwet', True),
    ('4.7. Het betoog slaagt.', False), ('3. Het Uwv heeft een verweerschrift ingediend', False),
    ('4. De Raad komt tot de volgende beoordeling', False),
])
def test_nl_numbered_caption(tmp_path, court, caption, heading):
    r = rows(tmp_path, court, BODY.format(x=caption))
    assert (('heading', None, caption) in r) is heading


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
def test_nl_caption_after_numbered_caption(tmp_path, court):
    r = rows(tmp_path, court, BODY.format(x='5. Bijgebouwen bij woningen\n\nHet standpunt van appellanten').replace(
        '4.2. Anders', '5.1. Anders'))
    assert ('heading', None, '5. Bijgebouwen bij woningen') in r
    assert ('heading', None, 'Het standpunt van appellanten') in r


def test_nl_provisional_reasons_word(tmp_path):
    text = ('Overwegingen\n\n1. De Afdeling overweegt.\n\nBeslissing\n\nDe voorzieningenrechter:\n\n'
            'bepaalt bij wijze van voorlopige voorziening dat het college geen nieuw besluit hoeft te nemen.\n\n'
            'Gronden\n\n-   De Afdeling zal in de bodemprocedure de gronden bespreken.\n\n'
            'Aldus vastgesteld door A.')
    r = rows(tmp_path, 'nl-rvs', text)
    assert ('heading', None, 'Gronden') in r


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
def test_nl_numbered_caption_one_heading(tmp_path, court):
    r = rows(tmp_path, court, BODY.format(x='De Raad volgt dit.').replace(
        '4.1. De Raad stelt vast dat de feiten vaststaan.',
        '4.1.\n\nWet- en regelgeving zoals deze gold vóór 1 juli 2015\n\n4.1.1. Walvis beoogde vereenvoudiging.'))
    assert ('heading', None, '4.1.\n\nWet- en regelgeving zoals deze gold vóór 1 juli 2015') in r
    assert not any(s == '4.1.' for _, _, s in r)


def test_nl_oral_record_signature(tmp_path):
    text = ('Proces-verbaal van de mondelinge uitspraak\n\nBESLISSING\n\nDe Centrale Raad van Beroep bevestigt de '
            'aangevallen uitspraak.\n\nDeze beslissing is uitgesproken in het openbaar.\n\n'
            'Zij is gebaseerd op de volgende overwegingen.\n\n'
            + 'Appellant heeft zich gemeld om bijstand aan te vragen. ' * 30 + '\n\n'
            'Het hoger beroep slaagt niet.\n\nWaarvan proces-verbaal.\n\nDe griffier\t\tDe voorzitter\n\n'
            '(getekend) A\t\t(getekend) B')
    r = rows(tmp_path, 'nl-crvb', text)
    sig = [s for k, _, s in r if k == 'signature']
    assert sig and sig[0].startswith('Waarvan proces-verbaal.') and '(getekend) A' in sig[0]
    assert not any(k == 'paragraph' and s.startswith('De griffier') for k, _, s in r)
