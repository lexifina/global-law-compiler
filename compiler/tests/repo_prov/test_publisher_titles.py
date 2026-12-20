"""Repeated titles and provision captions in section and register exports."""
import pytest

from compiler.frontends.repo_prov import folder, ids


def emit(tmp_path, text, unit, name):
    path = 'anexa/2023/test'
    d = tmp_path / path
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_bytes(text.encode())
    rec = dict(unit=unit, act='test', path=path, root=str(tmp_path), title='Test', work='w:' + unit + '/test',
               expression='current', holding=unit, retrieved_from='file:test', licence='test',
               official_url=None, commit='0' * 40, print_derived=None)
    out = {}
    folder.emit_act(out, rec, ids, 'test', {})
    return [n for n in out['node'] if n['kind'] not in ('instrument', 'division')]


def spans(nodes, text):
    return [(n['kind'], text.encode()[a:b].decode().strip()) for n in nodes for _, a, b, _ in n['segments']]


def test_two_carried_titles(tmp_path):
    part, div = '## Part 2—Tests', '## Division 1—Establishment'
    sec = '# 6 Establishment\n\n(1) A body is established.'
    t = f'{part}\n\n{div}\n\n{sec}'
    rows = spans(emit(tmp_path, t, 'n:au', 's-006.md'), t)
    assert rows == [('heading', part), ('heading', div), ('provision', sec)]


@pytest.mark.parametrize('inline', [True, False])
def test_part_title_and_section_caption(tmp_path, inline):
    title = '## PART 3 FUNDING' if inline else '## PART 3\n\nFUNDING'
    sec = ('Share capital of body\n\n' if inline else '') + '10. (1) The Minister may issue shares.'
    t = f'{title}\n\n{sec}'
    rows = spans(emit(tmp_path, t, 'n:ie', 'section-10.md'), t)
    assert rows == [('heading', title), ('provision', sec)]


REGISTER = ['Part 1—Preliminary', 'Division 1—Application', 'Division 1A—Extent',
            'Division 1AB—Further rules', 'Subdivision 2—Definitions']


def test_register_rows(tmp_path):
    t = '\n'.join(REGISTER)
    nodes = emit(tmp_path, t, 's:au-sa', 'headings.md')
    assert spans(nodes, t) == [('heading', row) for row in REGISTER]
    assert [n['label_raw'] for n in nodes] == [row.split('—')[0] for row in REGISTER]


@pytest.mark.parametrize('unit,name,extra', [('n:au', 'headings.md', ''), ('s:au-sa', 'text.md', ''),
                                             ('s:au-sa', 'headings.md', '\nThe section applies.')])
def test_no_register(tmp_path, unit, name, extra):
    nodes = emit(tmp_path, '\n'.join(REGISTER) + extra, unit, name)
    assert not all(n['kind'] == 'heading' for n in nodes)


@pytest.mark.parametrize('tail,annexes', [('II.', 2), ('III.', 1), ('II. Uredbe', 1)])
def test_numbered_appendices(tmp_path, tail, annexes):
    t = 'PRILOG I.\nPOPIS\nA\nPRILOG ' + tail + '\nPOPIS\nB'
    nodes = emit(tmp_path, t, 'n:hr', 'prilog.md')
    assert len([n for n in nodes if n['kind'] == 'annex']) == annexes
    if annexes == 2:
        assert spans(nodes, t)[3:] == [('annex', 'PRILOG II.\nPOPIS\nB'), ('heading', 'PRILOG II.'),
                                       ('note', 'POPIS\nB')]


@pytest.mark.parametrize('label', ['SECTION 2.', 'SEC. 2.'])
def test_duplicate_section_designation(tmp_path, label):
    header = '# Section 2'
    body = label + ' This Act shall take effect upon its approval.'
    text = header + '\n' + body
    nodes = emit(tmp_path, text, 'n:ph', 'sec-002.md')
    assert spans(nodes, text) == [('furniture', header), ('provision', body)]
    assert nodes[1]['ext']['path'] == ['sec:2']
    assert nodes[1]['label_raw'] == label


@pytest.mark.parametrize('label', ['SECTION 3.', 'SEC. 2-A.', 'Section 2 of the Act', '2.'])
def test_not_duplicate_section(tmp_path, label):
    text = '# Section 2\n' + label + ' This Act shall take effect upon its approval.'
    nodes = emit(tmp_path, text, 'n:ph', 'sec-002.md')
    assert not any(n['kind'] == 'furniture' for n in nodes)


def test_appropriations_stay_in_section_one(tmp_path):
    """A project number following an amount is not the sibling section."""
    first = ('# Section 1\n\nSECTION 1. The following sums are appropriated:\n'
             '1. Works\nP 89,000,000\n2. Abra River Control Project\nP 100,000\n')
    second = '# Section 2\n\nSEC. 2. This Act shall take effect immediately.'
    d = tmp_path / 'anexa/2023/test'
    d.mkdir(parents=True)
    (d / 'sec-002.md').write_bytes(second.encode())
    nodes = emit(tmp_path, first, 'n:ph', 'sec-001.md')
    sections = [n for n in nodes if n['kind'] == 'provision']
    assert [(n['ext']['source_path'].split('/')[-1], n['ext']['path']) for n in sections] == [
        ('sec-001.md', ['sec:1']), ('sec-002.md', ['sec:2'])]
    assert spans(sections[:1], first) == [('provision', first.split('\n\n')[1].strip())]


@pytest.mark.parametrize('prefix,body,classes', [
    ('Capítulo II.\nIntegración de la Junta Administradora.', 'Artículo 5- Integración.', ['heading', 'provision']),
    ('CAPÍTULO III\nAnualidades durante la prestación del\nservicio en el poder judicial.',
     'Artículo 5°. Objeto.', ['heading', 'provision']),
    ('CAPÍTULO III\nDel perfil del puesto de Auditor o Auditora\no Subauditora Interno (a)',
     'Artículo 5º—Ética profesional.', ['heading', 'provision']),
    ('Del contenido de los envíos', 'Artículo 5: Derecho de admisión.', ['provision', 'heading']),
    ('CAPÍTULO II\nDe las funciones del personal\npara el puesto de Auditor\no Subauditor Interno',
     'Artículo 5º—Funciones del personal.', ['heading', 'provision']),
    ('CAPÍTULO III\nDel contrato.', 'Artículo 5.—Para ser sujeto del contrato.', ['heading', 'provision']),
    ('SECCIÓN PRIMERA\nDe los vehículos para uso administrativo general\n'
     '(Así reformada la sección anterior mediante acuerdo de la Junta.)',
     'Artículo 5º—Estos vehículos serán asignados.', ['heading', 'note', 'provision']),
])
def test_article_member_prefix(tmp_path, prefix, body, classes):
    text = prefix.replace('\n', '\r\n') + '\r\n\r\n' + body
    nodes = emit(tmp_path, text, 'n:cr', 'articulo-5.md')
    text = text.replace("\r\n", "\n")  # segments address normalized text
    assert [n['kind'] for n in nodes] == classes
    p, = [n for n in nodes if n['kind'] == 'provision']
    assert p['ext']['path'] == ['art:5'] and p['label_source'] == 'text'
    assert body.startswith(p['label_raw']) and '5' in p['label_raw']
    if classes[0] == 'heading':
        assert nodes[0]['label_raw'] == prefix.splitlines()[0]
        assert spans([p], text) == [('provision', body)]
    else:
        assert nodes[-1]['ext']['role'] == 'provision_heading'
        assert spans([nodes[-1]], text) == [('heading', prefix)]


def test_article_member_enactment(tmp_path):
    front = 'LA JUNTA DIRECTIVA\nConsiderando:\nQue procede modificar el reglamento.'
    body = 'Artículo 1º—Se modifica el reglamento.'
    text = front + '\nACUERDA:\n' + body
    nodes = emit(tmp_path, text, 'n:cr', 'articulo-1.md')
    assert spans(nodes, text) == [('preamble', front), ('enacting_words', 'ACUERDA:'), ('provision', body)]
    assert nodes[-1]['label_raw'] == 'Artículo 1º'


@pytest.mark.parametrize('body', ['Artículo 8.—Otro texto.', 'Artículo 5 de la ley anterior.',
                                  'Artículo 5 bis.—Otros.', '“Artículo 5.—Otros.”',
                                  'Artículo 5.—Otro.\nArtículo 6.—Texto.', 'Artículo 5-7.—Otro.'])
def test_article_member_requires_unique_declaration(tmp_path, body):
    nodes = emit(tmp_path, 'Texto de referencia\n' + body, 'n:cr', 'articulo-5.md')
    assert not any(n['ext'].get('role') == 'provision_heading' for n in nodes)


@pytest.mark.parametrize('front,cls', [
    ('REGLAMENTO PARA EL FUNCIONAMIENTO DE LA\nCOMISIÓN DE CONTROL INTERNO.', 'heading'),
    ('LA JUNTA DIRECTIVA\nConsiderando:\nI.—Que procede la reforma.\nII.—Que fue aprobada.', 'preamble'),
    ('Considerando:\nPrimero.—Que el Reglamento fue aprobado.\nSegundo.—Que debe modificarse.', 'preamble'),
])
def test_opening_in_article_one(tmp_path, front, cls):
    body = 'Artículo 1°—Objeto y competencias.'
    text = front + '\n' + body
    nodes = emit(tmp_path, text, 'n:cr', 'articulo-1.md')
    assert spans(nodes, text) == [(cls, front), ('provision', body)]
    assert nodes[-1]['label_raw'] == 'Artículo 1°'
    assert nodes[-1]['ext']['path'] == ['art:1']


@pytest.mark.parametrize('front', [
    'Texto anterior.\nObservaciones sobre la reforma.',
    'Considerando:\nI.—Que procede insertar la siguiente disposición:',
    '"REGLAMENTO PARA LA ASIGNACIÓN\nDE RECURSOS',
    'CAPÍTULO II.\nDel contrato\nse modifica como sigue:',
])
def test_no_front_on_uncertain_prefix(tmp_path, front):
    nodes = emit(tmp_path, front + '\nArtículo 1°—Objeto y competencias.', 'n:cr', 'articulo-1.md')
    assert not any(n.get('label_raw') == 'Artículo 1°' for n in nodes)


def test_publisher_prefix_separate_from_title(tmp_path):
    intro = 'La Corte Plena, en sesión ordinaria, aprobó el siguiente reglamento:'
    title = 'REGLAMENTO PARA EL PAGO DE SUBSIDIOS\nPOR ENFERMEDAD Y MATERNIDAD\nDEL PODER JUDICIAL'
    body = 'Artículo 1º—Objetivo.'
    text = '\n'.join([intro, title, body])
    nodes = emit(tmp_path, text, 'n:cr', 'articulo-1.md')
    assert spans(nodes, text) == [('preamble', intro), ('heading', title), ('provision', body)]
    assert nodes[-1]['label_raw'] == 'Artículo 1º'


@pytest.mark.parametrize('title,body', [
    ('De las unidades con competencia para iniciar\nlos procedimientos de contratación',
     'Artículo 5º-Inicio del procedimiento.'),
    ('Del otorgamiento del beneficio\nsalarial por capacitación', 'Artículo 5º—Objeto.'),
    ('DE LAS ATRIBUCIONES\nY RESPONSABILIDADES', 'Artículo 5: Del proceso abreviado.'),
    ('Del suministro de bienes,\nservicios y obras', 'Artículo 5.—Objeto.'),
    ('De los envíos de comercio electrónicos\nno retirados/ distribuibles', 'Artículo 5.—Definición.'),
])
def test_division_wrapped_caption(tmp_path, title, body):
    prefix = 'CAPÍTULO II\n' + title
    text = prefix + '\n' + body
    nodes = emit(tmp_path, text, 'n:cr', 'articulo-5.md')
    assert spans(nodes, text) == [('heading', prefix), ('provision', body)]
    assert nodes[0]['label_raw'] == 'CAPÍTULO II'
    assert nodes[1]['label_raw'] and body.startswith(nodes[1]['label_raw'])


@pytest.mark.parametrize('title,extra', [
    ('CAPÍTULO IX. DISPOSICIONES FINALES', '(Así adicionado el capítulo anterior mediante circular.)'),
    ('CAPÍTULO VII: ARCHIVO DE OFERENTES', ''),
    ('CAPÍTULO VIII -', 'Del procedimiento'),
    ('CAPÍTULO II', '(Corrida la numeración del capítulo.)\nDisposiciones finales'),
    ('CAPÍTULO III', 'Del trámite de denuncias\n(Corrida la numeración del capítulo.)'),
])
def test_corroborated_division_with_adjacent_note(tmp_path, title, extra):
    body = 'Artículo 5.- Inicio del procedimiento.'
    text = '\n'.join(filter(None, [title, extra, body]))
    nodes = emit(tmp_path, text, 'n:cr', 'articulo-5.md')
    assert nodes[0]['label_raw'] == title.partition(':')[0].partition('.')[0].removesuffix(' -')
    expected = [('heading', title)]
    for line in extra.splitlines():
        if line.startswith('('):
            expected.append(('note', line))
        elif expected[-1][0] == 'heading':
            expected[-1] = ('heading', title + '\n' + line)
        else:
            expected.append(('heading', line))
    assert spans(nodes, text) == expected + [('provision', body)]


@pytest.mark.parametrize('title,body', [
    ('CAPÍTULO II. La Junta acuerda:', 'Artículo 5º-Inicio.'),
    ('CAPÍTULO II\nDel servicio\nse modifica lo siguiente:', 'Artículo 5º-Inicio.'),
    ('CAPÍTULO II\nDel servicio\nLa Junta dispone el pago.', 'Artículo 5.—Inicio.'),
    ('CAPÍTULO II\nDel servicio\n(Una cita.)', 'Artículo 5º-Inicio.'),
    ('CAPÍTULO II\nDel servicio', 'Artículo 5º-7º.—Texto.'),
    ('CAPÍTULO II\nDel servicio', 'Artículo 5º-A.—Otro.'),
    ('CAPÍTULO II\nDel servicio', 'Artículo 5º-Bis.—Otro.'),
    ('CAPÍTULO II\nDel servicio', 'Artículo 5: De la ley anterior.'),
    ('CAPÍTULO II\nDel servicio', 'Artículo 5: Del reglamento actual.'),
])
def test_no_inferred_division_from_recital_or_suffix(tmp_path, title, body):
    nodes = emit(tmp_path, title + '\n' + body, 'n:cr', 'articulo-5.md')
    assert not any(n.get('label_raw') and n['label_raw'].startswith('Artículo') for n in nodes)


AG_END = ('Aarau, 15. Mai 2025\nRegierungsrat Aargau\nLandammann\nA\nStaatsschreiberin\nB')
LU_END = '# § 16 Inkrafttreten und Befristung\n1 Die Verordnung tritt am 1. April 2024 in Kraft.'
SG_TITLE = 'Übergangsbestimmung des II. Nachtrags vom 7. Dezember 2010'
SG_RULE = ('IV.\nDieser Nachtrag wird wie folgt angewendet:\n'
           '1. Die Regierung legt den Vollzugsbeginn fest.\n2. Die übrigen Bestimmungen gelten ab 2011.')


@pytest.mark.parametrize('unit,name,head,entry', [
    ('s:ch-ag', 'schluss.md', AG_END, 'Anhang I : Beiträge Anhang II : Spesen'),
    ('s:ch-ag', 'schluss.md', AG_END, 'Anhang 01: Beiträge (Stand 2025)'),
    ('s:ch-lu', 'art-016.md', LU_END, 'Anhang 1: Antrag (§ 3 Verordnung)'),
    ('s:ch-sg', 'schluss.md', SG_TITLE + '\n' + SG_RULE, 'Anhang 1: Befugnisse der Gemeinden'),
])
def test_terminal_attachment_register(tmp_path, unit, name, head, entry):
    text = f'{head}\nAnhänge\n{entry}'
    nodes = emit(tmp_path, text, unit, name)
    if unit == 's:ch-sg':
        lead = [('heading', SG_TITLE), ('provision', SG_RULE)]
        assert nodes[1]['label_raw'] == 'IV.'
    elif unit == 's:ch-lu':
        lead = [('provision', '# § 16'), ('provision', head.splitlines()[1]),
                ('heading', 'Inkrafttreten und Befristung')]
        assert nodes[0]['ext']['path'] == ['art:16']
    else:
        lead = [('signature', head)]
    assert spans(nodes, text) == lead + [('heading', 'Anhänge'), ('note', entry)]
    assert nodes[-1]['ext']['role'] == 'arrangement'


@pytest.mark.parametrize('unit,name,head,entry', [
    ('n:ch', 'schluss.md', AG_END, 'Anhang I : Beiträge'),
    ('s:ch-ag', 'schluss.md', AG_END, 'Anhang I : Beiträge\n1. Es gilt Folgendes.'),
    ('s:ch-ag', 'schluss.md', AG_END, 'Anhang 2: Inhalt'),
    ('s:ch-ag', 'schluss.md', AG_END, 'Anhang 1: Die Behörde erlässt Vorschriften.'),
    ('s:ch-ag', 'schluss.md', AG_END, 'Anhang I : Beiträge Anhang III : Spesen'),
    ('s:ch-lu', 'art-016.md', LU_END + '\n«Neuer Text:', 'Anhang 1: Antrag»'),
    ('s:ch-lu', 'art-016.md', '# § 16 Anwendung\n1 Formular:', 'Anhang 1: Antrag'),
    ('s:ch-sg', 'schluss.md', SG_TITLE + '\nIV.\nText', 'Anhang 1: Antrag'),
])
def test_not_a_terminal_register(tmp_path, unit, name, head, entry):
    nodes = emit(tmp_path, f'{head}\nAnhänge\n{entry}', unit, name)
    assert not any(n.get('ext', {}).get('role') == 'arrangement' for n in nodes)


@pytest.mark.parametrize('unit,file,label,title,body', [
    ('l:ee-local', 'para-011.md', '§ 11.', 'Määruse jõustumine', 'Määrus jõustub 1. mail.'),
    ('l:ee-local', 'para-001.md', '§ 1.', 'Üldsätted', '(1) Eeskiri sätestab nõuded.'),
    ('s:de-nw', 'par-001.md', '§ 1', 'Allgemeine Anforderungen', '(1) Es gilt Absatz 2.'),
    ('s:ch-ag', 'art-001.md', '§ 1', 'Vergütung für Verpflegung', '1 Die Vergütung wird festgelegt.'),
    ('s:ch-zg', 'art-001.md', '§ 1', 'Geltungsbereich', '1 Dieses Gesetz ist anwendbar.'),
    ('s:ch-bs', 'art-001.md', '§ 1', 'Gebühren', '1 Es gelten die folgenden Tarife.'),
])
def test_section_label_title(tmp_path, unit, file, label, title, body):
    text = f'# {label} {title}\n\n{body}'
    rows = emit(tmp_path, text, unit, file)
    assert spans(rows, text) == [('provision', '# ' + label), ('provision', body), ('heading', title)]
    own = sorted((a, b) for row in rows for _, a, b, _ in row['segments'])
    assert b''.join(text.encode()[a:b] for a, b in own) == text.encode()
    assert rows[0]['label_raw'] == label and rows[1]['parent_key'] == rows[0]['node_key']


@pytest.mark.parametrize('unit,text', [
    ('l:ee-local', '# § 11. Üldsätted'),
    ('l:ee-local', '# § 11. Määrus jõustub homme.\nMuu tekst.'),
    ('l:ee-local', '# § 11. (1) Üldsätted\n(2) Muu tekst.'),
    ('l:ee-local', '# § 11. Üldsätted\n# § 12. Jõustumine'),
    ('n:bg', '# § 11. Üldsätted\nMuu tekst.'),
])
def test_not_a_section_label_title(tmp_path, unit, text):
    assert not [n for n in emit(tmp_path, text, unit, 'para-011.md') if n['kind'] == 'heading']


@pytest.mark.parametrize('preface,label', [('', 'ANNEXE'), ('ANNEXES\n\n', 'ANNEXE I'),
                                           ('', 'ANNEXE III'), ('', 'ANNEXE 1')])
def test_export_attachment(tmp_path, preface, label):
    ref = '# Article LEGIARTI000012345678'
    body = label + '\n\nRÉPARTITION DU QUOTA\n\nZone de pêche\n\nQuantité (t)\n\nA\n\n20'
    t = ref + '\n\n' + preface + body
    nodes = emit(tmp_path, t, 'n:fr', 'LEGIARTI000012345678.md')
    stack = [('heading', 'ANNEXES')] if preface else []
    assert spans(nodes, t) == [('note', ref)] + stack + [('annex', body)]
    assert nodes[0]['ext']['role'] == 'publisher_line'
    assert nodes[-1]['ext']['path'] == ['legiarti:12345678']
    assert nodes[-1]['label_raw'] == label
    assert nodes[-1]['label_source'] == 'text'


@pytest.mark.parametrize('unit,name,text', [
    ('n:be', 'LEGIARTI000012345678.md', 'ANNEXE'),
    ('n:fr', 'LEGIARTI000012345679.md', 'ANNEXE'),
    ('n:fr', 'LEGIARTI000012345678.md', '« ANNEXE I'),
    ('n:fr', 'LEGIARTI000012345678.md', 'Est ainsi rédigé :\nANNEXE I'),
    ('n:fr', 'LEGIARTI000012345678.md', 'ANNEXE I\nTexte.\nANNEXE II'),
    ('n:fr', 'LEGIARTI000012345678.md', 'ANNEXE I\nArticle 2'),
    ('n:fr', 'LEGIARTI000012345678.md', 'ANNEXE I de la directive'),
])
def test_no_export_attachment(tmp_path, unit, name, text):
    t = '# Article LEGIARTI000012345678\n\n' + text + '\n\nContenu.'
    nodes = emit(tmp_path, t, unit, name)
    assert spans(nodes, t) == [('provision', t)]


@pytest.mark.parametrize('division,title', [
    ('Capítulo Sétimo', 'Del procedimiento'),
    ('CAPITULO SÉTIMO', 'Del cobro de dietas'),
    ('CAPÍTULO DECIMOTERCERO', 'Adquisiciones internacionales'),
    ('SECCIÓN D', 'Del titular de la Auditoría Interna\ny del personal a su cargo'),
    ('SECCIÓN E', 'Ámbito de acción'),
    ('Sección Duodécima', 'De las unidades de asesoría legal'),
    ('CAPÍTULO VIII', 'Adquisiciones electrónicas en distintas etapas\n'
                      'de los procedimientos de contratación\nadministrativa'),
    ('Capítulo III', 'De las facilitadoras y los facilitadores\njudiciales'),
    ('CAPITULO IV', 'De las transferencias a despachos\nautomatizados.'),
    ('Capítulo II', 'Designación de los integrantes cuya elección corresponde a la Corte\nPlena.'),
    ('CAPÍTULO IV', 'Del Procedimiento de Recepción de Inconformidades,\n'
                    'Quejas, Denuncias, Reclamos, Consultas,\nSugerencias y Recomendaciones'),
    ('CAPÍTULO II', 'Obligaciones y responsabilidades de las personas encargadas de la administración '
                    'de los ingresos de la Sección Especializada de Asistencia Social.'),
])
def test_catalogue_alternative_ordinals_and_wraps(tmp_path, division, title):
    prefix = division + '\n' + title
    body = 'Artículo 5.—Ámbito de aplicación.'
    text = prefix + '\n' + body
    nodes = emit(tmp_path, text, 'n:cr', 'articulo-5.md')
    assert spans(nodes, text) == [('heading', prefix), ('provision', body)]
    assert nodes[0]['label_raw'] == division
    assert nodes[1]['label_raw'] == 'Artículo 5.'


@pytest.mark.parametrize('prefix', [
    'SECCIÓN B de la ley anterior.\nDel procedimiento',
    'CAPÍTULO SÉTIMO\nLa Junta dispone lo siguiente:',
    'CAPÍTULO DECIMOTERCERO\nDe las facultades de la Corte\nResuelve.',
    'Capítulo Sétimo\nSobre la administración de los ingresos\nse prohíbe.',
    'SECCIÓN D\nAdministración\n(Se reforma.)',
    'SECCIÓN F\nDe los recursos del departamento\nregirá.',
    'CAPÍTULO SÉTIMO\nDe los servicios,\nLa decisión es firme.',
    '“CAPÍTULO SÉTIMO\nDel procedimiento',
])
def test_unconfirmed_catalogue_title(tmp_path, prefix):
    nodes = emit(tmp_path, prefix + '\nArtículo 5.—Objeto.', 'n:cr', 'articulo-5.md')
    assert not any(n.get('label_raw') == 'Artículo 5.' for n in nodes)
