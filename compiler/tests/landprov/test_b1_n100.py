"""Additional cases from the 100-node baseline and adjacent closing boundaries."""
import pytest
from _lp_util import build, kind, text


def spans(out, k, role=None):
    return [text(out, n) for n in kind(out, k, role)]


@pytest.mark.parametrize('formula', ['EL SENADO Y CÁMARA DE DIPUTADOS, SANCIONAN CON FUERZA DE',
                                     'EL SENADO YCÁMARA DE DIPUTADOS SANCIONAN, CON FUERZA DE'])
def test_provincial_enactment(formula):
    out = build({'encabezado.md': ('LEY 100\n' + formula + '\nLEY\n').encode(),
                 'art-001.md': 'Artículo 1. Texto.'.encode()}, 1, unit='s:ar-b')
    assert spans(out, 'heading') == ['LEY 100']
    assert spans(out, 'enacting_words') == [formula + '\nLEY']


def test_two_spanish_headings_before_article():
    heads = ['CAPÍTULO II\nDe la Administración de la Auditoría Interna',
             'SECCIÓN PRIMERA\nDe la Organización de la Auditoría Interna']
    body = 'Artículo 2- CONCEPTO Y FUNCIÓN. Texto.'
    out = build({'articulo-2.md': '\n'.join(heads + [body]).encode()}, 1, unit='l:cr')
    assert spans(out, 'heading', 'structural_heading') == heads
    assert spans(out, 'provision') == [body]


def test_reference_does_not_open_a_chapter():
    t = 'Artículo 5. Se aplican las reglas del\nCAPÍTULO II de esta ley.'
    out = build({'articulo-5.md': t.encode()}, 1, unit='l:cr')
    assert spans(out, 'provision') == [t]


def test_minister_execution_after_numbered_point():
    s = 'Ministru prezidents A.Uzvārds\nIzglītības un zinātnes ministrs B.Uzvārds'
    out = build({'pt-002.md': ('2. Svītrot 1.punktu.\n\n' + s).encode()}, 1, unit='2:lv-vestnesis-split')
    assert spans(out, 'signature') == [s]
    assert spans(out, 'provision') == ['2. Svītrot 1.punktu.']


def test_number_without_stem_at_member_end():
    files = {'pt-030.md': '30. Darbība.\n\n34'.encode(), 'pt-031.md': b'31. Teksts.', 'pt-034.md': b'34. Teksts.'}
    out = build(files, 3, unit='l:lv-local')
    assert spans(out, 'note', 'printed_counter') == ['34']
    assert kind(out, 'note', 'printed_counter')[0]['ext']['counter_of'] == 'pt:34'
    out = build({'pt-030.md': files['pt-030.md']}, 1, unit='l:lv-local')
    assert not kind(out, 'note', 'printed_counter')


def test_publication_officer_before_second_title():
    t = ('Artigo 8.º - Texto.\nPalácio do Governo, 1 de maio.\nPublicada na Secretaria.\n'
         'Nome\nDiretor Geral, Substituto\nLEI N. 1, DE 13 DE NOVEMBRO\nPartes vetadas pelo Governador\n'
         'A ASSEMBLÉIA decreta e eu promulgo a seguinte lei:\nArtigo 3.º - Texto.\n')
    out = build({'art-0008.md': t.encode()}, 1, unit='s:br-sp')
    assert spans(out, 'heading')[0].startswith('LEI N. 1')
    assert spans(out, 'signature')[0].endswith('Diretor Geral, Substituto')


def test_signature_after_tight_dash():
    t = 'Artigo 2.º- Esta lei entrará em vigor na data de sua publicação.\nPalácio dos Bandeirantes, 21 de maio de 1998.'
    out = build({'art-0002.md': t.encode()}, 1, unit='s:br-sp')
    assert spans(out, 'signature') == [t.splitlines()[1]]


def test_outlets_heading():
    t = '# 5 Outlets from culture ponds etc\nAll outlets from culture ponds must be screened.'
    out = build({'sch-006-sec-005.md': t.encode()}, 1, unit='s:au-nsw')
    assert spans(out, 'heading') == [t.splitlines()[0]]


def test_cn_point_then_notice_attaching_regulations():
    h = '国务院办公厅转发口岸领导小组\n\n《关于加强朴港工作的几项规定》的通知'
    r = '國務院口岸領導小組關於加強疏港工作的多項規定'
    t = ('十、加强领导\n要建立统一的管理机构。\n\n' + h + '\n\n一九入四年十二月十九日国办发[1984] 107号,\n\n'
         '已经国务院批准，现转发给你们，请贯彻执行。\n\n' + r + '\n随着经济体制改革。')
    out = build({'pt-010-dup-2.md': t.encode()}, 1, unit='2:cn-gongbao-split')
    assert spans(out, 'provision')[0] == t.split('\n\n')[0]
    assert spans(out, 'heading') == [h, r]
    assert spans(out, 'note', 'issue_date')[0].startswith('一九入四年')


def test_cn_multiline_title_ocr_ending():
    t = ('第四条 文字。\n海关对城乡个体工商业者进口小型\n\n生产工具的管理规定\n一大从五年三月一日海关总署发布\n'
         '- ”第一条”本规定。\n第二条　文字。\n第三奈。本規定自一九八五年三月一日起實施。')
    out = build({'art-004.md': t.encode()}, 1, unit='2:cn-gongbao-split')
    assert spans(out, 'heading')[0].endswith('管理规定')
    assert spans(out, 'provision')[-1] == '第二条　文字。'
    assert spans(out, 'note', 'uncertain_marker')[0].startswith('第三奈')


@pytest.mark.parametrize(('unit', 't'), [
    ('s:br-sp', 'Artigo 26 da Constituição do Estado, promulgo a seguinte lei:\nArtigo 1.º - Texto.\nArtigo 2.º - Texto.'),
    ('l:cr', 'CAPÍTULO II\nDe la Organización\nArtículo 1. Texto.\nArtículo 2. Texto.'),
    ('2:cn-gongbao-split', '第四条 文字。\n国务院关于某事项的通知\n一九八五年三月一日\n第一条 内容。\n第二条 内容。'),
])
def test_following_markers_begin_nodes(unit, t):
    from compiler.frontends.common.marker_screen import screen
    from compiler.frontends.common.marker_sets import markers_for
    data = t.encode()
    out = build({'art-001.md': data}, 2, unit=unit)
    pieces = [seg[1:3] for node in out['node'] for seg in node['segments']]
    assert len(screen(data, [(0, len(data))], markers_for())) >= 2  # collapsed control
    assert not screen(data, pieces, markers_for())
