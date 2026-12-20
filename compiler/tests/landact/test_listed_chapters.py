"""Displayed chapter lists, without a standalone Contents line, above a repeated body."""
import pytest
from .test_ordinals import read


NL = '''Intitulé

Besluit vast te stellen:

HOOFDSTUK 1: BEGRIPPEN

Artikel 1. Begrippen

Artikel 2. Kader

HOOFDSTUK 2: TOEGANG

Artikel 3. Melding

Artikel 4. Slot

HOOFDSTUK 1: BEGRIPPEN

## Section 1

Artikel 1. Begrippen

In dit besluit wordt verstaan onder:

a. aanvraag: verzoek om hulp.

## Section 2

Artikel 2. Kader

De regels gelden hier.

HOOFDSTUK 2: TOEGANG

## Section 3

Artikel 3. Melding

De bewoner meldt dit.

## Section 4

Artikel 4. Slot

Dit besluit treedt morgen in werking.'''

PT = '''Regulamento de Serviço

Para facilidade de consulta, o regulamento foi dividido em II capítulos e I anexo:

Capítulo I - Disposições gerais

Artigo 1.º - Lei habilitante

Artigo 2.º - Objeto

Capítulo II - Disposições finais

Artigo 3.º - Entrada em vigor

Artigo 4.º - Revogação

Anexo I - Requisitos

CAPÍTULO I

DISPOSIÇÕES GERAIS

Artigo 1.º

Lei habilitante

O presente regulamento tem por normas habilitantes o decreto municipal.

Artigo 2.º

Objeto

O regulamento estabelece o regime do serviço.

CAPÍTULO II

DISPOSIÇÕES FINAIS

Artigo 3.º

Entrada em vigor

O regulamento entra em vigor no dia seguinte.

Artigo 4.º

Revogação

Fica revogado o regulamento anterior.

ANEXO I

Requisitos

Tabela do serviço.'''


def notes(rows):
    return [s for k, _, s in rows if k == 'note' and not s.startswith('---')]


@pytest.mark.parametrize('country,body,first,last', [
    ('nl', NL, 'HOOFDSTUK 1:', 'Artikel 4. Slot'),
    ('pt', PT, 'Capítulo I -', 'Anexo I - Requisitos')])
def test_list_is_not_operative(country, body, first, last):
    rows = read('l:' + country + '-test', body)
    assert notes(rows) == [body[body.index(first):body.index(last)+len(last)]]
    assert len([s for k, _, s in rows if k == 'provision']) == 4
    assert len([s for k, _, s in rows if k == 'heading' and s.startswith(('HOOFDSTUK ', 'CAPÍTULO '))]) == 2
    assert not any('HOOFDSTUK' in s for k, _, s in rows if k == 'provision')


@pytest.mark.parametrize('old,new', [('## Section 3', '## Section 5'),
                                       ('Artikel 2. Kader', 'Artikel 2. Kader\n\nDit geldt.'),
                                       ('Artikel 4. Slot', 'Artikel 1. Slot'),
                                       ('Artikel 3. Melding', '“Artikel 3. Melding'),
                                       ('HOOFDSTUK 1:', 'Hoofdstuk 2 betreft:')])
def test_unproven_section_index(old, new):
    assert not notes(read('l:nl-test', NL.replace(old, new, 1)))


@pytest.mark.parametrize('old,new', [('Artigo 2.º - Objeto', 'Artigo 2.º - Custos'),
                                       ('ANEXO I', 'ANEXO II'), ('Artigo 3.º -', 'Artigo 4.º -'),
                                       ('Para facilidade de consulta', 'Na redação anterior'),
                                       ('Anexo I -', 'Além disso,\n\nAnexo I -')])
def test_unproven_article_index(old, new):
    assert not notes(read('l:pt-test', PT.replace(old, new)))


@pytest.mark.parametrize('caption,marker', [('HOOFDSTUK 2. WIJZE VAN MELDEN.', '3'),
                                            ('HOOFDSTUK 2. Toegang.', '3'),
                                            ('HOOFDSTUK 2 TOEGANG.', '3:'),
                                            ('HOOFDSTUK 2: TOEGANG', '3')])
def test_marked_section_does_not_annex_a_punctuated_chapter(caption, marker):
    body = NL[NL.rindex('HOOFDSTUK 1:'):].replace('HOOFDSTUK 2: TOEGANG', caption).replace('Section 3', 'Section '+marker)
    rows = read('l:nl-test', body)
    assert any(k == 'heading' and caption in s for k, _, s in rows)
    assert not any(k == 'provision' and caption in s for k, _, s in rows)


@pytest.mark.parametrize('caption', ['Hoofdstuk 2 is van toepassing.', 'HOOFDSTUK 2 Deze regels gelden.',
                                      'Hoofdstuk 2: overleg;', 'HOOFDSTUK 2: TOEGANG. Dit geldt.'])
def test_prose_kept(caption):
    body = NL[NL.rindex('HOOFDSTUK 1:'):].replace('HOOFDSTUK 2: TOEGANG', caption)
    assert any(k == 'provision' and caption in s for k, _, s in read('l:nl-test', body))


def test_shifted_body_article_vetoes_list():
    assert not notes(read('l:nl-test', NL.replace('Artikel 3. Melding\n\nDe', 'Artikel 5. Melding\n\nDe')))


def test_extra_body_display_vetoes_list():
    assert not notes(read('l:pt-test', PT.replace('ANEXO I', 'Artigo 5.º\nQuebra\n\nANEXO I')))


def test_compound_article_context():
    from compiler.frontends.landact.adapter import layout
    body = NL.replace('Artikel 3.', 'Artikel 2.1.').replace('Section 3', 'Section 2.1')
    body = body.replace('## Section 2.1', 'Paragraaf 2.1 Verzoek\n\n## Section 2.1')
    _, _, _, ch, _ = layout(body, 'nl')
    assert [c['context'][0] for c in ch if c['path'][0].startswith('art:')] == ['chap:1']*2 + ['chap:2']*2


def test_quoted_caption_does_not_open_chapter():
    from compiler.frontends.landact.adapter import layout
    body = NL.replace('De regels gelden hier.', '“De regels gelden hier.')
    ch = layout(body, 'nl')[3]
    assert 'chap:2' not in ch[-2]['context']


def test_unresolved_later_heading_breaks_context():
    from compiler.frontends.landact.adapter import layout
    body = NL.replace('HOOFDSTUK 2: TOEGANG\n\n##', 'HOOFDSTUK 2. TAAK\n\nAfdeling 1 Regels\n\n##')
    ch = layout(body, 'nl')[3]
    assert 'chap:1' not in ch[-2]['context']
