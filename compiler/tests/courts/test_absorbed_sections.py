"""Printed boundaries in long orders, page transitions and successive grounds."""
import pytest
from compiler.frontends.courts import adapter, ident


def rows(tmp_path, court, text):
    out = {}
    raw = text.encode()
    adapter.emit(out, court, dict(decision_id='doc', source='snapshot commit ' + 'a' * 40),
                 'doc.txt', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    return [(n['kind'], raw[a:b].decode()) for n in out['node'] for _, a, b, *_ in n['segments']]


@pytest.mark.parametrize('marker', ['Ante o exposto,', 'Diante do exposto,', 'Isso posto,', 'Pelo exposto,'])
@pytest.mark.parametrize('sep', ['\n', '<br>'])
def test_long_order(tmp_path, marker, sep):
    ruling = 'nego provimento ' + 'ao recurso ' * 20 + 'interposto.'
    text = sep.join(['VOTO', 'Motivos. ' * 50, marker + ' ' + ruling, 'Publique-se.'])
    r = rows(tmp_path, 'br-stj', text)
    # FX5: the formula ends in a comma and its sentence goes on: it opens the operative part inside the first
    # paragraph, never as a heading that cuts the sentence in two nodes (V20 PT class 1, 18 Dec)
    assert ('heading', marker) not in r
    assert ('paragraph', marker + ' ' + ruling) in r
    assert any(k == 'operative_part' and s.startswith(marker) for k, s in r)


def test_order_after_embedded_closing(tmp_path):
    t = ('VOTO\n' + 'Texto. ' * 60 + '\nAnte o exposto, decisão anterior.\nPublique-se.\n'
         'Outras razões.\nAnte o exposto, nego provimento.\n')
    r = rows(tmp_path, 'br-stj', t)
    # FX5: an earlier disposition and publication order (quoted or a precedent's) open no section: they stay
    # paragraphs of the reasons; only the decision's own ruling is headed.
    assert r.count(('heading', 'Ante o exposto,')) == 0
    assert ('paragraph', 'Ante o exposto, decisão anterior.') in r and ('paragraph', 'Publique-se.') in r
    assert ('paragraph', 'Ante o exposto, nego provimento.') in r
    assert [s for k, s in r if k == 'operative_part'] == ['Ante o exposto, nego provimento.']
    assert all('Ante o exposto' not in s for k, s in r if k == 'signature')


def test_reported_argument_not_order(tmp_path):
    r = rows(tmp_path, 'br-stj', 'VOTO\n' + 'Texto. ' * 80 + '\nAnte o exposto na inicial há dúvidas.')
    assert not any(k == 'operative_part' for k, s in r)


@pytest.mark.parametrize('heading', ['Gründe:', 'Gründe', 'Entscheidungsgründe', 'Tatbestand'])
def test_page_initial_heading(tmp_path, heading):
    t = 'Tenor\nText.\nVon Rechts wegen\n\f' + heading + '\nText.\nGründe, die fehlen.'
    r = rows(tmp_path, 'de-bgh', t)
    assert ('heading', heading) in r
    assert [s for k, s in r if k == 'operative_part'] == ['Tenor\nText.\nVon Rechts wegen']
    assert not any(s.startswith('Gründe,') for k, s in r if k == 'heading')


def test_paginated_reasons(tmp_path):
    t = 'Tenor\nText.\nVon Rechts wegen\n\f19\n\nGründe:\nText.'
    r = rows(tmp_path, 'de-bgh', t)
    assert ('furniture', '19') in r
    assert all('19' not in s for k, s in r if k == 'operative_part')


def test_appended_correction(tmp_path):
    t = ('Tenor\nText.\nGründe:\n' + 'Text. ' * 80 + '\nVorinstanzen:\nText.\n\n    BUNDESGERICHTSHOF\n'
         '         BESCHLUSS\nText.\n\nbeschlossen:\n\nGemäß § 319 Abs. 1 ZPO.\nVorinstanzen:\nText.')
    r = rows(tmp_path, 'de-bgh', t)
    assert ('heading', 'beschlossen:') in r
    assert all('BUNDESGERICHTSHOF' not in s for k, s in r if k == 'note')
    assert [s for k, s in r if k == 'operative_part'] == ['Tenor\nText.']


@pytest.mark.parametrize('cue', ['Sur le moyen tiré de', 'Sur les moyens tirés de'])
def test_internal_grounds(tmp_path, cue):
    title = cue + ' la méconnaissance ' + 'du principe ' * 11 + 'de légalité :'
    t = ('Vu la procédure suivante :\nConsidérant ce qui suit :\n1. Texte ;\n' + title +
         '\nConsidérant que le texte ;\nSur le moyen suivant :\nConsidérant que le moyen est écarté ;\n'
         'Sur le moyen, il convient de préciser ce point.\nDÉCIDE :\nArticle 1er : Rejet.')
    r = rows(tmp_path, 'fr-ce', t)
    assert ('heading', title) in r and ('heading', 'Sur le moyen suivant :') in r
    assert not any('il convient' in s for k, s in r if k == 'heading')


@pytest.mark.parametrize('sep', ['\n', '<br>'])
@pytest.mark.parametrize('publish', ['Publique-se e intime-se.', 'Publique-se. Intimem-se.', 'Publique-se.\nIntime-se.'])
def test_quoted_order_not_final_signature(tmp_path, sep, publish):
    reasons = 'O recurso interposto não comporta reexame do conjunto de provas.'
    text = sep.join(['VOTO', 'Motivos. ' * 75, publish, reasons, 'Ante o exposto, nego provimento.'])
    r = rows(tmp_path, 'br-stj', text)
    assert not any(k == 'signature' for k, _ in r)
    assert any(k == 'reasoning' and reasons in s for k, s in r)


def test_publication_with_service_instruction(tmp_path):
    notice = 'Publique-se.\nIntimem-se.'
    text = 'VOTO\n' + 'Motivos. ' * 60 + '\nAnte o exposto, nego provimento.\n' + notice
    assert ('signature', notice) in rows(tmp_path, 'br-stj', text)


def test_reasons_resume_after_quoted_disposition(tmp_path):
    t = ('VOTO\n' + 'Motivos. ' * 90 + '\nAnte o exposto, decisão recorrida.\nPublique-se.\nIntime-se.\n'
         'O recurso interposto não comporta reexame do conjunto de provas.\nOutras razões.')
    r = rows(tmp_path, 'br-stj', t)
    assert not any(k in ('signature', 'operative_part') for k, _ in r)
    assert ('paragraph', 'Ante o exposto, decisão recorrida.') in r      # FX5: quoted ruling opens no section
    assert ('heading', 'Ante o exposto,') not in r


@pytest.mark.parametrize('start', ['VOTO\n', '', 'VOTO\nAnte o exposto, '])
@pytest.mark.parametrize('publication', ['Publique-se. Intimem-se.', 'Publique-se.\nIntime-se.', 'Publique-se e intime-se.',
                                         'Publique-se.', 'Publique-se\u200e \u200ee\u200e \u200eintime-se.'])
def test_service_and_date_stay_together(tmp_path, start, publication):
    text = start + 'Rejeição. ' * 65 + 'Decisão.\n' + publication + '\n\nBrasília, 05 de maio de 2026.\n\nRelator'
    r = rows(tmp_path, 'br-stj', text)
    assert [s for k, s in r if k == 'signature'] == [text[text.index(publication):]]
    assert all(publication not in s for k, s in r if k != 'signature' and s != text)


def test_earlier_publication_not_in_date(tmp_path):
    text = ('VOTO\n' + 'Rejeição. ' * 65 + 'Decisão.\nPublique-se. Intimem-se.\n'
            'Exame.\nAnte o exposto, nego provimento.\n\nBrasília, 05 de maio de 2026.')
    r = rows(tmp_path, 'br-stj', text)
    assert [s for k, s in r if k == 'signature'] == ['Brasília, 05 de maio de 2026.']


@pytest.mark.parametrize('sep', ['\n', '\n\n'])
def test_postsign_notes(tmp_path, sep):
    title = 'Lisboa, 23 de maio de 2003.\n\nAssinado.'
    notes = ['(%d) Nota explicativa.' % x for x in range(1, 4)]
    text = ('Acordam\n' + 'Decisão. ' * 90 + '\n' + title + '\n__________________\n\n' + sep.join(notes))
    r = rows(tmp_path, 'pt-stj', text)
    assert all('Nota' not in s and title in s for k, s in r if k == 'signature')
    assert any(k == 'signature' for k, s in r)
    assert [s for k, s in r if k == 'paragraph' and 'Nota' in s] == notes


def test_signature_parenthetical_not_notes(tmp_path):
    title = 'Lisboa, 23 de maio de 2003.\n\nAssinado.\n(1) Declaração de voto.'
    text = 'Acordam\n' + 'Decisão. ' * 90 + '\n' + title
    assert ('signature', title) in rows(tmp_path, 'pt-stj', text)


@pytest.mark.parametrize('sep', ['\n', ' ', '\n\n'])
@pytest.mark.parametrize('first', ['1.-', '1.'])
def test_federal_comma_order(tmp_path, sep, first):
    cue = 'Par ces motifs,' + sep + 'le Tribunal fédéral,'
    text = 'En fait : Exposé.\n' + cue + sep + first + ' Rejet.\n2. Communication.'
    r = rows(tmp_path, 'ch-bger', text)
    assert ('heading', cue) in r
    assert any(k == 'operative_part' and s.startswith(cue) for k, s in r)


def test_federal_comma_clause(tmp_path):
    text = 'En fait : Par ces motifs, le Tribunal fédéral, déjà saisi, a statué.'
    assert not any(k == 'operative_part' for k, s in rows(tmp_path, 'ch-bger', text))


@pytest.mark.parametrize('stop', [';', '.', '!', '}', ' ;', ','])
def test_printed_judgment_stop(tmp_path, stop):
    cue = 'für Recht erkannt' + stop
    text = 'URTEIL\nDer Senat hat\n' + cue + '\n\nDie Klage wird abgewiesen.\nGründe.\nSachverhalt.'
    r = rows(tmp_path, 'de-bgh', text)
    assert any(k == 'operative_part' and s.startswith(cue) for k, s in r)
    assert ('heading', 'Gründe.') in r


def test_judgment_stop_in_clause(tmp_path):
    text = 'Tatbestand\nDas Gericht hat für Recht erkannt; über die Kosten ist zu entscheiden.'
    assert not any(k == 'operative_part' for k, s in rows(tmp_path, 'de-bgh', text))


@pytest.mark.parametrize('why', ['Considérant', 'CONSIDÉRANT', 'CONSIDERANT'])
def test_following_plea_in_line(tmp_path, why):
    cue = 'Sur le moyen tiré du défaut de motivation :'
    text = 'Considérant le grief ;\n' + cue + ' ' + why + ' que le grief est fondé ;'
    r = rows(tmp_path, 'fr-ce', text)
    assert ('heading', cue) in r
    assert any(k == 'reasoning' and s.startswith(cue) for k, s in r)
