"""Copy designations only from the opening of the classified display."""
import pytest

from .test_adapter import YAML, all_pass, bundle, rec
from .test_common_tails import BODY, FORMS


def labels(text, kind, shim=None):
    b, _ = bundle([(rec('a', line_shim=shim, unit='l:kr-example' if shim == 'ko' else '2:test'), text.encode())])
    all_pass(b)
    out = []
    for n in b.rows('node'):
        if n['kind'] == kind:
            assert n['ord_source'] == 'file_order'
            lab = n.get('label_raw')
            assert n['label_source'] == ('text' if lab else 'counted')
            out.append(lab)
    return out


def test_chapter_owns_its_heading_but_not_an_article_caption():
    assert labels(YAML.decode(), 'division')[:2] == ['Hoofdstuk 1', 'Hoofdstuk 2']
    assert 'Hoofdstuk 2' in labels(YAML.decode(), 'heading')


@pytest.mark.parametrize('suffix', ['6.1', '12a', '23:'])
def test_decimal_suffixed_and_punctuated_labels(suffix):
    text = ('# Regeling\n\nHoofdstuk I is van toepassing.\n\nHoofdstuk II Inleidende bepalingen\n\n'
            f'## Section {suffix}\n\nArtikel 1\n\nTekst.\n\n## Section 24\n\nArtikel 2\n\nSlot.\n')
    assert f'Section {suffix}' in labels(text, 'division')
    assert 'Hoofdstuk I' not in labels(text, 'heading')


@pytest.mark.parametrize('mark,title', [('CAPÍTULO II', 'ADMINISTRAÇÃO'), ('Rozdział IV.', 'Przepisy'),
                                       ('BAB II', 'PENETAPAN')])
def test_heading_punctuation(mark, title):
    text = f'# Title\n\n## Art. 1\nThis applies.\n\n{mark}\n{title}\n\n## Art. 2\nText.'
    assert mark in labels(text, 'heading')


def test_full_width_chapter():
    text = ('# 条例\n\n条例第３号\n目次\n第１章　総則（第１条―第２条）\n第２章　期間（第３条）\n附則\n第１章　総則\n'
            '第１条　期間を定める。\n第２条　本条を適用する。')
    assert '第１章' in labels(text, 'heading')


def test_explanatory_articles_remain_notes():
    text = ('# Order\n\n## Pasal 1\nText.\n\nPENJELASAN\n\n## Pasal 80\nCukup Jelas.\n\n45\n\n'
            '## Pasal 81\nCukup Jelas.')
    assert labels(text, 'note')[-2:] == ['Pasal 80', 'Pasal 81']
    assert labels(text, 'provision') == ['Pasal 1']


def test_no_borrowing_ordinance_number():
    text = '# Journal\n\n## § 5.\nStart.\n\n## § 6.\nPostanowienie.\n' + ''.join(
        '\n' + ' ' * 40 + f'Załącznik{num}\n' + ' ' * 40 + 'do uchwały Nr 99\nTabela\n'
        for num in (' Nr 2', ' nr 3'))
    assert labels(text, 'annex') == ['Załącznik Nr 2', 'Załącznik nr 3']


def test_roman_annexes():
    text = '# Regulation\n\n## Pasal 1\nText.\n\n## Pasal 2\nKepala.\n\n' + '\n\n'.join(
        'LAMPIRAN ' + a + ' : PERATURAN BUPATI\nNOMOR : 1 TAHUN 2000\nTabel.' for a in ('I', 'II'))
    assert labels(text, 'annex') == ['LAMPIRAN I', 'LAMPIRAN II']


def test_numbered_forms():
    assert labels('# 주문\n\n' + BODY + '\n\n' + '\n'.join(FORMS) + '\n', 'annex', 'ko') == [
        '[별지 제1호서식]', '[별지 제2호서식]']


def test_other_instrument_number_is_not_the_annex_label():
    text = ('# Journal\n\n## § 5.\nStart.\n\n## § 6.\nPostanowienie.\n\n'
            '                    Przewodnicząca Rady\n                    A. B.\n\n'
            '                    Załącznik do uchwały nr XXVII/138/2026\n\nPlan pracy komisji.\n')
    assert labels(text, 'annex') == [None]


@pytest.mark.parametrize('kind,source,want', [
    ('division', 'ARTICLE XIII', 'ARTICLE XIII'), ('division', 'Section 6.1: Purpose', 'Section 6.1:'),
    ('division', '제2장 인권보장', '제2장'), ('division', '第４章出先機関', '第４章'),
    ('division', 'Bagian Keempat', 'Bagian Keempat'), ('division', 'Paragraf 3', 'Paragraf 3'),
    ('division', 'Secção II', 'Secção II'), ('division', 'Sección 1.ª', 'Sección 1.ª'),
    ('division', '4. Protokoły kontroli', '4.'), ('division', 'CAPITULO SEGUNDO. Objeto', 'CAPITULO SEGUNDO.'),
    ('division', 'Part 1—Preliminary', 'Part 1'), ('division', 'ALTINCI BÖLÜM', 'ALTINCI BÖLÜM'),
    ('note', '§ 1.', '§ 1.'), ('note', 'Artikel 6:12a', 'Artikel 6:12a'),
    ('annex', '별표 1', '별표 1'), ('annex', 'SCHEDULE A to By-law No. 1', 'SCHEDULE A'),
    ('annex', 'ANEXO ÚNICO', 'ANEXO ÚNICO'), ('annex', 'APPENDIX “A”', 'APPENDIX “A”'),
    ('annex', 'SECOND SCHEDULE', 'SECOND SCHEDULE'), ('annex', 'Schedule 1—Amendments', 'Schedule 1'),
    ('annex', 'Załącznik nr 130 do uchwały nr 2', 'Załącznik nr 130'),
    ('annex', 'LAMPIRAN I : TABEL', 'LAMPIRAN I'),
    ('annex', 'Załącznik do uchwały nr 123', ''), ('annex', 'ANEXO', ''), ('annex', '부 칙 [2020. 2. 20.]', ''),
    ('annex', 'SCHEDULE OF FEES', ''), ('annex', 'ANNEX TO DECISION 3', ''),
    ('annex', 'Załącznik Nr XIII/12/2021', ''), ('annex', 'APPENDIX “A', ''),
    ('division', 'Chapter IIX', ''), ('division', 'Section 1 of the Act', ''),
    ('division', 'Chapter 1, paragraph 3', ''), ('division', 'Section 13(1) applies', ''),
    ('division', 'Hoofdstuk I is van toepassing.', ''), ('division', 'Chapter 1.2a(1)', ''),
    ('division', 'Chapter VICTOR', ''), ('division', '§ 3.', ''), ('note', '§ 5. of the Act', ''),
])
def test_already_classified_openings(kind, source, want):
    from compiler.frontends.landact import printed
    assert printed.designation(kind, source, '') == want


def test_no_double_inheritance_or_role_changes():
    from compiler.frontends.landact import printed
    data = b'## Chapter I\nSection 1\nPart 2'

    def node(k, parent=None, start=0, role=None):
        n = dict(kind=k, label_source='counted', parent_key=parent, node_key=len(nodes),
                 segments=[['h', start, len(data), None]], ext={'role': role})
        nodes.append(n)
        return n['node_key']

    nodes = []
    outer = node('division')
    d = node('division', outer)
    node('heading', d)
    node('heading', d, 13, 'caption')
    node('heading', d, 23, 'title')
    node('note', d, 13, 'contents')
    for k in ['provision', 'unparsed', 'enacting_words', 'preamble', 'furniture']:
        node(k, d)
    printed.apply(data, nodes, 'en')
    assert [(n['node_key'], n['label_raw']) for n in nodes if 'label_raw' in n] == [
        (1, 'Chapter I'), (2, 'Chapter I')]


@pytest.mark.parametrize('label,caption', [
    ('TITULO II.', 'De la Operación'), ('CAPÍTULO II.', 'DE LAS NORMAS'),
    ('CAPITULO CUARTO.', 'De los procedimientos'), ('Hoofdstuk II', 'De zorg voor kinderen'),
    ('CAPITULO QUINTO.', 'DEL CONTROL'), ('CAPÍTULO SEXTO.', 'DEL PROCEDIMIENTO'),
    ('CAPÍTULO PRIMERO.', 'Del Procedimiento'),
    ('Chapitre 1', 'Du Permis de construire'),
])
def test_designated_heading_with_article(label, caption):
    from compiler.frontends.landact import printed
    assert printed.designation('division', f'{label} {caption}', '') == label


@pytest.mark.parametrize('reference', [
    'CAPITULO QUINTO. del control', 'CAPÍTULO SEXTO. Del artículo anterior',
    'TITULO II de la Ley General', 'CAPÍTULO II. de este documento',
    'Hoofdstuk II de regeling', 'Chapitre 1 du code', 'Chapitre 1 Du code de procédure',
])
def test_reference_after_label(reference):
    from compiler.frontends.landact import printed
    assert not printed.designation('division', reference, '')
