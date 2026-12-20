"""V4 paragraph controls (glc-verify4 10:32:57Z, glc-tlacc 10:35Z, FLAG-20253/20254): citation-internal
labels, layout-only blocks, Dutch section headings and parties; with contrasts that must still cut."""
import pytest
from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


def tree(court, text, tmp_path):
    out = {}
    raw = text.encode()
    row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    adapter.emit(out, court, row, court + '/doc.txt', raw, Minter(str(tmp_path / 'r')), 'test')
    return [(n['kind'], raw[n['segments'][0][1]:n['segments'][0][2]].decode(), n) for n in out['node']]


def paras(court, text, tmp_path):
    return [x.strip() for k, x, _ in tree(court, text, tmp_path) if k == 'paragraph']


LONGPAD = 'Die Beschwerdeführerin rügt eine Verletzung des rechtlichen Gehörs. ' * 70   # > LONG chars


@pytest.mark.parametrize('sep', [' ', '\n', '\n\n'])
def test_ch_reporter_series_not_cut(sep, tmp_path):
    text = ('Urteil\n\n1. Text.\n\n1.4. ' + LONGPAD + 'Vgl. BGE 136 II 489 E. 3.3 S. 495; 132 II 342 E.' + sep
            + '2.1 S. 346; ' + LONGPAD + '\n\n4. End.')
    p = paras('ch-bger', text, tmp_path)
    assert not any(s.startswith('2.1 S.') for s in p), [s[:30] for s in p]
    assert '4. End.' in p


def test_ch_page_ref_not_a_label_one_line(tmp_path):
    text = 'Urteil 1.4. ' + LONGPAD + '(BGE 136 II 489 E. 3.3 S. 495; 132 II 342 E. 2.1 S. 346; ' + LONGPAD + ')'
    p = paras('ch-bger', text, tmp_path)
    assert not any(s.startswith('2.1 S.') for s in p)


def test_ch_contrast_true_break_after_citation_still_cuts(tmp_path):
    text = ('Urteil 1.4. ' + LONGPAD + '(BGE 136 II 489 E. 3.3 S. 495). 2.2 Die Beschwerde ist abzuweisen. '
            + LONGPAD)
    p = paras('ch-bger', text, tmp_path)
    assert any(s.startswith('2.2 Die Beschwerde') for s in p), [s[:30] for s in p]


@pytest.mark.parametrize('court', ['ch-bger', 'de-bgh', 'br-stj'])
def test_contrast_numbered_line_still_cuts(court, tmp_path):
    p = paras(court, 'JUDGMENT\n\n1. Text.\n2.1 Absatz.\n\n4. End.', tmp_path)
    assert '2.1 Absatz.' in p


@pytest.mark.parametrize('token', ['-3-', '- 3 -', '– 12 –'])
def test_de_page_mark_is_furniture(token, tmp_path):
    nodes = tree('de-bgh', 'JUDGMENT\n\n1. Text.\n\n                 ' + token + '\n\n2. Text.\n\n4. End.', tmp_path)
    p = [x.strip() for k, x, _ in nodes if k == 'paragraph']
    assert '2. Text.' in p and token not in p
    furn = [(x, n) for k, x, n in nodes if k == 'furniture']
    assert [x for x, _ in furn] == [token]
    assert 'provision_candidate' not in furn[0][1].get('ext', {}) and 'label_raw' not in furn[0][1]


def test_contrast_number_text_is_paragraph(tmp_path):
    p = paras('de-bgh', 'JUDGMENT\n\n1. Text.\n\n3 Die Revision hat Erfolg.\n\n4. End.', tmp_path)
    assert '3 Die Revision hat Erfolg.' in p


def test_br_tag_alone_not_paragraph(tmp_path):
    text = ('DECISÃO<br>Relatório.<br>É o relatório.<br>Decido.<br>Texto do voto.<br>Ante o exposto, não conheço '
            'do recurso.<br>Publique-se.<br>Intimem-se.')
    nodes = tree('br-stj', text, tmp_path)
    p = [x for k, x, _ in nodes if k in ('paragraph', 'heading')]
    assert not any(x.strip().lower().startswith('<br') or x.strip().lower().endswith('<br>') for x in p), p
    assert not any(not x.replace('<br>', '').strip() for x in p)


def test_br_tag_block(tmp_path):
    p = paras('br-stj', 'JUDGMENT\n\n1. Text.\n\n<br>\n\n2. Text.\n\n4. End.', tmp_path)
    assert '2. Text.' in p and '<br>' not in p


NL = ('Samenvatting van de zaak.\n\n201701877/1/A1.\n\nDatum uitspraak: 25 april 2018\n\nAFDELING\n\n'
      'BESTUURSRECHTSPRAAK\n\nUitspraak in het geding tussen:\n\n[appellant], wonend te Oosterhout,\n\nen\n\n'
      'het college,\n\nverweerder.\n\n{p}\n\nBij besluit van 19 november 2014 heeft het college een vergunning '
      'verleend.\n\n{o}\n\n1. Het beroep is ongegrond.\n\n2. Zie artikel 8:69 van de Awb.\n\n{b}\n\n'
      'De Afdeling bestuursrechtspraak verklaart het beroep ongegrond.\n\nAldus vastgesteld door mr. X.\n\n'
      'w.g. X\xa0\xa0\xa0 w.g. Y\n\n148.')


@pytest.mark.parametrize('court,p,o,b', [
    ('nl-rvs', 'Procesverloop', 'Overwegingen', 'Beslissing'),
    ('nl-rvs', '1.\xa0\xa0\xa0Procesverloop', '2.\xa0\xa0\xa0Overwegingen', '3.\xa0\xa0\xa0Beslissing'),
    ('nl-crvb', 'PROCESVERLOOP', 'OVERWEGINGEN', 'BESLISSING'),
    ('nl-crvb', 'I. PROCESVERLOOP', 'II. MOTIVERING', 'III. BESLISSING')])
def test_nl_sections(court, p, o, b, tmp_path):
    nodes = tree(court, NL.format(p=p, o=o, b=b), tmp_path)
    kinds = [k for k, _, _ in nodes]
    heads = [x.strip() for k, x, _ in nodes if k == 'heading']
    assert heads[:3] == [p, o, b], heads
    pars = [x.strip() for k, x, n in nodes if k == 'paragraph' and 'provision_candidate' in n.get('ext', {})]
    for h in (p, o, b, 'AFDELING', 'Datum uitspraak: 25 april 2018', '[appellant], wonend te Oosterhout,'):
        assert h not in pars
    for k in ('header', 'facts', 'reasoning', 'operative_part', 'signature'):
        assert k in kinds, kinds
    hdr = [x for k, x, _ in nodes if k == 'header'][0]
    assert 'Uitspraak in het geding tussen:' in hdr and 'AFDELING' in hdr
    assert '1. Het beroep is ongegrond.' in pars


def test_nl_parties_in_header(tmp_path):
    text = ('Samenvatting.\n\n13/4097 ZW\n\nDatum uitspraak: 2 juni 2015\n\nCentrale Raad van Beroep\n\n'
            'Partijen:\n\n[Appellant] te [woonplaats] (appellant)\n\nhet Uwv\n\nPROCESVERLOOP\n\n'
            'Namens appellant is hoger beroep ingesteld.\n\nOVERWEGINGEN\n\n1.1.\nTekst.\n\nBESLISSING\n\n'
            'De Centrale Raad van Beroep bevestigt de aangevallen uitspraak.\n\n'
            'Deze uitspraak is gedaan door I.M.J. Hilhorst-Hagen.\n\n(getekend) I.M.J. Hilhorst-Hagen')
    nodes = tree('nl-crvb', text, tmp_path)
    hdr = [x for k, x, _ in nodes if k == 'header'][0]
    assert 'Partijen:' in hdr and '[Appellant] te [woonplaats]' in hdr
    reas = [x for k, x, _ in nodes if k == 'reasoning'][0]
    assert 'Partijen:' not in reas


def test_nl_contrast_inline_word_is_not_heading(tmp_path):
    text = ('Samenvatting.\n\nPROCESVERLOOP\n\nTekst.\n\nOVERWEGINGEN\n\n1. De overwegingen van de rechtbank '
            'en de beslissing daarover zijn juist.\n\nBESLISSING\n\nDe Raad bevestigt.')
    nodes = tree('nl-crvb', text, tmp_path)
    assert [x.strip() for k, x, _ in nodes if k == 'heading'] == ['PROCESVERLOOP', 'OVERWEGINGEN', 'BESLISSING']
