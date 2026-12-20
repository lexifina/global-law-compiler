"""Standalone secondary structures in split publisher members."""
from _lp_util import build, kind, text


def parts(unit, name, lines, k):
    out = build({name: '\n'.join(lines).encode()}, 1, unit=unit)
    return [text(out, n) for n in kind(out, k)]


def test_gaceta_restart_effective_date():
    second = 'Artículo 2º—Vigencia. Rige a partir de su publicación.'
    assert second in parts('2:cr-gaceta', 'articulo-45.md', ['Artículo 45.—Objeto.', second], 'paragraph')


def test_gaceta_publication():
    title = 'RESOLUCION Nº 146-2005'
    lines = ['Artículo 1º—Publíquese la Resolución siguiente:', title, 'CONSIDERANDO:', 'Que procede.',
             'POR TANTO:', 'RESUELVE:', '1. Aprobar.', '2. Publicar.']
    assert parts('2:cr-gaceta', 'articulo-1.md', lines, 'provision') == lines[:1]
    assert title in parts('2:cr-gaceta', 'articulo-1.md', lines, 'heading')


def test_brazil_wrapped_reprint():
    art = ['Artigo\n1.º - Objeto.', 'Artigo\n2.º - Vigência.']
    lines = ['LEI', 'N. 447, DE 1.º DE OUTUBRO DE 1974', 'O GOVERNADOR DO ESTADO', 'Faço saber:',
             *art, 'Palácio dos Bandeirantes, 1.º', 'de outubro de 1974.', 'LEI', 'Retificação']
    assert not any('Artigo' in s for s in parts('s:br-sp', '000-titulo.md', lines, 'enacting_words'))
    assert parts('s:br-sp', '000-titulo.md', lines, 'signature')[0].startswith('Palácio')


def test_riga_issue_date_separate_from_title():
    date = 'Rīgā 1997.gada 6.maijā (prot. nr.24 4.§)'
    assert date in parts('2:lv-vestnesis-split', 'text.md', ['Ministru kabineta rīkojums Nr. 5', date,
                         'Par līgumu', 'Saskaņā ar likumu izdarīt grozījumus.', 'Ministru prezidents A.B'], 'note')


def test_ar_opening():
    lines = ['EL SENADO Y CÁMARA DE DIPUTADOS', 'LEY', 'TITULO I', 'OBJETO', 'CAPITULO I', 'ALCANCE']
    assert parts('s:ar-b', 'encabezado.md', lines, 'heading')[-2:] == ['TITULO I\nOBJETO', 'CAPITULO I\nALCANCE']


def test_ar_attached_decree():
    lines = ['ARTICULO 11.- Comuníquese.', 'DECRETO 3719/91', 'Por ello,', 'EL GOBERNADOR', 'DECRETA:']
    assert parts('s:ar-b', 'art-011.md', lines, 'provision') == lines[:1]


def test_eu_recital_with_final_lf():
    law = '# Article 9\nThe rules shall enter into force today.'
    recital = '# Article 9\n(3) of that Regulation No 123/98;\nWhereas the conditions are met,\n'
    adoption = 'HAS ADOPTED THIS DECISION:'
    out = build({'art-009-2.md': law.encode(), 'art-009.md': (recital + adoption + '\n').encode()}, 2, unit='2:eu')
    assert [text(out, p) for p in kind(out, 'provision')] == [law]
    assert [text(out, p) for p in kind(out, 'enacting_words')] == [adoption]


def test_us_schedule_parts():
    titles = ['Part I—Information', 'Part II—Details', 'Part III—Reports', 'Part IV—Signatures']
    lines = ['# § 240.13e-102 Schedule', *(h + '\nItem 1. Supply details.' for h in titles)]
    assert parts('2:us-cfr', 'sec-0013e-0102.md', lines, 'heading')[-4:] == titles


def test_embedded_headings():
    lines = ['TABLA DE CONTENIDO', 'CAPÍTULO 1', 'Presentación', '—o0o—',
             'CAPÍTULO 1', 'Objeto', 'Texto.', 'CAPÍTULO 2', 'Vigencia', 'Rige hoy.']
    assert parts('2:cr-gaceta', 'texto.md', lines, 'heading')[-2:] == [
        'CAPÍTULO 1\nObjeto', 'CAPÍTULO 2\nVigencia']
    sec = ['Firma.', 'ANEXO 1', 'SECCIÓN 1. COSTOS.', 'Preguntas.', 'SECCIÓN 2. RESULTADO.', 'Texto.']
    assert parts('2:cr-gaceta', 'firma.md', sec, 'heading')[-2:] == sec[2::2]


def test_lv_attached_text():
    lines = ['3. Noteikumi stājas spēkā.', 'Ministru prezidents A.B', 'APSTIPRINĀTS',
             'ar Ministru kabineta lēmumu', '1.pants', 'A.', '2.pants', 'B.']
    assert parts('2:lv-vestnesis-split', 'pt-003.md', lines, 'note')[-2:] == ['1.pants\nA.', '2.pants\nB.']


def test_ar_embedded_typography():
    lines = ['ARTICULO 8.- Objeto.', 'Capítulo III', 'ALCANCE', 'ARTIULO 9.- Ámbito.']
    assert parts('s:ar-b', 'art-008-dup3.md', lines, 'heading') == ['Capítulo III\nALCANCE']


def test_eu_stacked():
    lines = ['# Article 19', 'The director shall appoint an officer.', 'Chapter 2', 'Financial actors',
             'Section 1', 'Principle of segregation of duties']
    assert parts('2:eu', 'art-019.md', lines, 'heading') == ['Chapter 2\nFinancial actors',
                                                            'Section 1\nPrinciple of segregation of duties']
