"""Split labels and runs of divisions are independent of physical file boundaries."""
import pytest
from _lp_util import build, kind, text
from compiler.frontends.landprov import adapter


CN = '2:cn-gongbao-split'


@pytest.mark.parametrize('member,raw', [
    ('art-005.md', '第五条　进口旅客行李物品和个人邮递物品征收进口税办法，另行制定。\n\n第二章稅率的運用\n'),
    ('art-026-dup-3.md', '第二十六条　BPS输入接口与TIS输出接口设计可在Web浏览器中实现，必须充分考虑与外部交换数据时的安全性。\n\n第五章数据网络、计算机及局域网络系统\n'),
])
def test_compact_chapter(member, raw):
    out = build({member: raw.encode()}, 1, unit=CN)
    h, = kind(out, 'heading')
    assert text(out, h) == raw.splitlines()[-1]
    assert h['label_source'] == 'text'


def test_date_with_signatories_is_not_a_second_title():
    # Only office names, without any of the signers' names.
    lines = ['十一、为协调', '', '哈萨克斯坦共和国总统', '', '中华人民共和国主席', '',
             '吉尔吉斯共和国总统', '', '俄罗斯联邦总统', '', '二○○一年六月十五日于上海']
    assert adapter._cn_following(lines, 0, len(lines)) is None
    assert adapter._execution(lines, 0, len(lines), CN) == (2, [])


def test_report_and_addressee():
    raw = ('\n国务院关于中国（海南）自由贸易\n\n试验区暂时调整适用有关法律\n\n规定情况的中期报告'
           '全国人民代表大会常务委员会：\n\n支持海南全岛建设自由贸易试验区，支持海南逐步探索、')
    out = build({'preamble.md': raw.encode()}, 0, unit=CN)
    h, = kind(out, 'heading')
    assert text(out, h) == raw[1:raw.index('全国人民')]
    assert text(out, kind(out, 'note')[0]).startswith('全国人民')


def test_enacting_title_continues_before_first_chapter():
    raw = ('ACUERDAN,\n\nPromulgar el siguiente:\n\nREGLAMENTO PARA LAS CONTRATACIONES DE CONSULTORES\n\n'
           'CON CARGO AL FONDO DE FISCALIZACIÓN DEL CONTRATO\n\nDE GESTIÓN INTERESADA DEL AEROPUERTO\n\n'
           'INTERNACIONAL JUAN SANTAMARÍA\n\nCAPÍTULO I\n\nDel Fondo de Fiscalización\n')
    out = build({'preambulo.md': raw.encode()}, 0, unit='2:cr-gaceta')
    headings = [text(out, h) for h in kind(out, 'heading')]
    assert raw.split(':\n\n')[1].split('\n\nCAPÍTULO')[0] in headings
    assert raw[raw.index('CAPÍTULO'):].strip() in headings


def test_alphabetic_section_after_title():
    raw = ('The Staff Committee shall participate in the management and supervision of social welfare bodies '
           'set up by the Agency in the interests of its staff. It may, with the consent of the Agency, set up '
           'such welfare services.\nTITLE V\nDISCIPLINARY PROCEDURE\nSection A\nGeneral provisions\n')
    out = build({'art-138.md': raw.encode()}, 1, unit='2:eu')
    assert [h['label_raw'] for h in kind(out, 'heading')] == ['TITLE V', 'Section A']


def test_intro_prose_and_stacked_titles():
    raw = ('INTRODUCTION\nOn 19 June 2024 the Committee of the Regions adopted the following Rules of Procedure '
           'on the basis of Article 306, second paragraph, of the Treaty on the Functioning of the European Union.\n'
           'TITLE I\nMEMBERS AND CONSTITUENT BODIES OF THE COMMITTEE\nCHAPTER 1\nCONSTITUENT BODIES\n'
           'Rule 1 - Constituent bodies of the Committee\nRule 2 - Gender equality\n')
    out = build({'text.md': raw.encode()}, 1, single='text.md', unit='2:eu')
    assert [text(out, h).splitlines()[0] for h in kind(out, 'heading')] == ['INTRODUCTION', 'TITLE I', 'CHAPTER 1']
    assert text(out, kind(out, 'note')[0]).startswith('On 19')


def test_dashed_section_under_chapter():
    raw = ('CAPITULO III\nDEL FUNCIONAMIENTO DE LA AUDITORÍA INTERNA\n- SECCIÓN PRIMERA -\n'
           'COMPETENCIAS, DEBERES Y POTESTADES\nArtículo 41. Competencias de la auditoría interna.\n')
    out = build({'articulo-41.md': raw.encode()}, 1, unit='l:cr')
    assert [h.get('label_raw') for h in kind(out, 'heading')] == ['CAPITULO III', 'SECCIÓN PRIMERA']


def test_chapter_before_considerations():
    raw = ('MUNICIPALIDAD DE SAN RAFAEL DE HEREDIA\nREGLAMENTO PARA LA ADMINISTRACIÓN Y CONTROL DE\n'
           'ACTIVOS FIJOS Y MANUAL DE PROCEDIMIENTOS PARA LA\nACTUALIZACIÓN Y FISCALIZACIÓN DE LOS ACTIVOS FIJOS\n'
           'CAPÍTULO I\nConsiderandos\n')
    assert 'CAPÍTULO I' in intro(raw)


def intro(raw, after_contents=False):
    from compiler.frontends.landprov.ident import keys
    a = raw.encode()
    tid = build({'articulo-1.md': a}, 1, unit='l:cr')['node'][0]['tree_id']
    t = adapter.Tree(keys, tid)
    lines = raw.splitlines()
    off = [0]
    for line in lines:
        off.append(off[-1] + len(line.encode()) + 1)
    if after_contents:
        adapter._blocks_node(t, 'preamble', None, adapter.sha(a), a, lines, off, 0, len(lines), {'role': 'after_contents'})
    else:
        adapter._municipal_intro(t, None, adapter.sha(a), a, lines, off, len(lines), {})
    return [a[s:e].decode() for x in t.nodes if x['kind'] == 'heading' for _, s, e, _ in x['segments']]


def test_prose_and_division_after_contents():
    raw = ('REGLAMENTO DE RENOVACIÓN URBANA\nEl presente reglamento regula todo lo concerniente a los '
           'Procesos de Renovación Urbana que se vaya a implementar en el cantón de ALAJUELITA, asumiendo '
           'las disposiciones que en su Capítulo 6 establece la Ley N° 4240 de Planificación Urbana.\nEste '
           'reglamento se implementa por medio de un conjunto de reglamentos que forman parte del Plan '
           'Regulador de Alajuelita y por las disposiciones de carácter ambiental que la SETENA ha dictado '
           'con la viabilidad ambiental otorgada a este plan.\nCapítulo 1 - DISPOSICIONES GENERALES\n')
    assert intro(raw, True) == ['REGLAMENTO DE RENOVACIÓN URBANA', 'Capítulo 1 - DISPOSICIONES GENERALES']


def test_unique_reform():
    raw = ('Por tanto;\nMociono para que:\nÚnico.- Se reformen los artículos 14, 137 y 138 del Reglamento '
           'del Concejo Municipal de Moravia, publicado en el Alcance N° 121 a La Gaceta N° 101 del 31 de '
           'mayo de 2019, para que, en adelante, se lean de la siguiente manera:\n"Artículo 14.-Los '
           'Regidores suplentes podrán formar parte de las comisiones permanentes y especiales del Concejo '
           'Municipal, con derecho a voz y voto.\n[...]\nArtículo 137.-A las sesiones de Comisiones podrá '
           'asistir con derecho a voz cualquier Regidor propietario o suplente, Síndico propietario o '
           'suplente, el Alcalde o Vicealcaldes si le estuvieren sustituyendo, los asesores y cualquier '
           'persona que haya sido expresamente convocada a audiencia o invitada por la Comisión. Sin '
           'embargo, únicamente tendrán derecho a voto miembros integrantes nombrados en la Comisión '
           'respectiva o sus suplentes en sustitución del titular.\nArtículo 138.-Cada Comisión Permanente '
           'nombrará de su seno en la primera sesión a uno de sus integrantes como su Presidente para '
           'efectos de dirigir el debate, firmar las actas y convocar a sesiones extraordinarias de la '
           'Comisión respectiva."\nRige a partir de su publicación.\n')
    out = build({'articulo-1.md': raw.encode()}, 1, unit='l:cr')
    p, = kind(out, 'provision')
    assert p.get('label_raw', '').startswith('Único')
    quotes = kind(out, 'paragraph', 'replacement_text')
    assert [x['label_raw'] for x in quotes] == ['Artículo 14', 'Artículo 137', 'Artículo 138']
    assert 'Rige a partir' not in text(out, quotes[-1])


def test_chapter_between_replacements():
    raw = ('ARTICULO 1.- Modifícanse los artículos 1, 2, 3, 7, 8, 14, 17, 18, 19, 20, 21, 22, 25, 26 y 27 '
           'de la Ley 11.465, de Creación de la Universidad Provincial del Sud-Oeste, los cuales quedarán '
           'redactados de la siguiente forma:\n“Artículo 8: Los docentes de todas las categorías que prevea '
           'el Estatuto Académico, deberán ser profesionales universitarios con título '
           'habilitante.”\n“Artículo 14: Los Docentes, juntamente con los alumnos integrarán los grupos de '
           'trabajo que tendrán a su cargo la explotación de la Unidades Productivas de la Universidad. Los '
           'primeros percibirán honorarios por su labor profesional, mientras que los segundos trabajarán en'
           ' compensación por los conocimientos adquiridos y su manutención.”\nCAPITULO IV\nDE LOS '
           'ALUMNOS\n“Artículo 17: La participación estudiantil deberá ajustarse a las prescripciones de las'
           ' normas vigentes en la materia.”\n')
    out = build({'art-001.md': raw.encode()}, 1, unit='s:ar-b')
    h, = kind(out, 'heading', 'replacement_heading')
    assert text(out, h) == 'CAPITULO IV\nDE LOS ALUMNOS'
    assert len(kind(out, 'provision')) == 1


def test_compact_sections_under_section():
    raw = ("# Sec. 453.501. PHYSICAL THERAPY LICENSURE COMPACT.\nThe Physical Therapy Licensure Compact is "
           "enacted and entered into with all other jurisdictions that legally join in the compact, which "
           "reads as follows:\nSECTION 1. PURPOSE\nThe purpose of this Compact is to facilitate interstate "
           "practice of physical therapy with the goal of improving public access to physical therapy "
           "services. The practice of physical therapy occurs in the state where the patient/client is "
           "located at the time of the patient/client encounter. The Compact preserves the regulatory "
           "authority of states to protect public health and safety through the current system of state "
           "licensure.\nThis Compact is designed to achieve the following objectives:\n1. Increase public "
           "access to physical therapy services by providing for the mutual recognition of other member "
           "state licenses;\n2. Enhance the states' ability to protect the public's health and safety;\n3. "
           "Encourage the cooperation of member states in regulating multi-state physical therapy "
           "practice;\n4. Support spouses of relocating military members;\n5. Enhance the exchange of "
           "licensure, investigative, and disciplinary information between member states; and\n6. Allow a "
           "remote state to hold a provider of services with a compact privilege in that state accountable "
           "to that state's practice standards.\nSECTION 2. DEFINITIONS\n")
    out = build({'sec-0453-501.md': raw.encode()}, 1, unit='s:us-tx')
    assert [x['label_raw'] for x in kind(out, 'paragraph', 'compact_section')] == ['SECTION 1', 'SECTION 2']
    assert len(kind(out, 'provision')) == 1
