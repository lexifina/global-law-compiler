"""Titled divisions followed by a numbered article, not part of its predecessor."""
import pytest
from .test_shared_boundaries import _nodes
from .test_manx import read


def headings(rows):
    return [t for n, t in rows if n['kind'] == 'heading']


@pytest.mark.parametrize('ch', ['CAPÍTULO SEGUNDO', 'CAPÍTULO PRIMERO'])
def test_chapter_in_words(ch):
    h = ch + '\n\nDE LA SECRETARÍA MUNICIPAL DE PREVENCIÓN Y TRATAMIENTO DE ADICCIONES.'
    rows, _ = _nodes('Artículo 1°.- Texto.\n\n' + h + '\n\nArtículo 2°.- Objeto.\nTexto.', 'n:py', lang='es')
    assert headings(rows) == [h]


def test_portuguese_chapter_section_and_sibling():
    ch = 'CAPÍTULO I\n\nDAS REGRAS GERAIS'
    s1 = 'Seção I\n\nDa Concessão e Usufruto das Férias'
    s2 = 'Seção II\n\nDos Prazos'
    text = ('## Art. 1º\n\nArt. 1º Este decreto dispõe.\n\n' + ch + '\n\n' + s1 +
            '\n\n## Art. 2º\n\nArt. 2º Regra.\n\n' + s2 + '\n\n## Art. 3º\n\nArt. 3º Fim.')
    rows, _ = _nodes(text, 's:br-mt', lang='pt')
    assert headings(rows) == [ch, s1, s2]


@pytest.mark.parametrize('not_header', ['Seção I\n\nDa matéria trata o artigo seguinte.',
                                         '“Texto:\n\nSeção I\n\nDa Concessão'])
def test_not_section(not_header):
    text = '## Art. 1º\n\nTexto.\n\n' + not_header + '\n\n## Art. 2º\n\nFinal.'
    rows, _ = _nodes(text, 's:br-mt', lang='pt')
    assert not headings(rows)


def test_chapter_before_numbered_article():
    ch = '### الفصل الثاني — الواجبات والمسؤوليات'
    text = '##### المادة 1\n\nنص\n\n' + ch + '\n\n##### المادة 2\n\nنص\n\n##### المادة 3\n\nنص'
    rows, _ = _nodes(text, 'n:jo', lang='ar')
    assert headings(rows) == [ch]


@pytest.mark.parametrize('ch', ['제4장 지도 · 감독 등 [제목개정 <2025.9.22.>]',
                                '제3장 기준 <개정 2011.10.20., 2015.5.1.>', '제3장 <삭제 2011.1.1.>'])
def test_annotated_chapter(ch):
    rows, _ = _nodes('## 제1조(목적)\n본문.\n' + ch + '\n\n## 제2조(기준)\n본문.',
                     's:kr-27', line_reading='ko', lang='ko')
    assert headings(rows) == [ch]


@pytest.mark.parametrize('h', ['PART 2: FEES FOR APPLICATIONS AND\nSERVICES IN CONNECTION WITH IMMIGRATION',
                                'PART 2 — FEES FOR\nSERVICES AND\nAPPLICATIONS'])
def test_wrapped_part(h):
    rows = read('Text.\n' + h + '\n4 Applications\nFees are due.')
    assert headings(rows)[1:] == [h]


def test_document_number_with_comma():
    text = ('# Order 2012\n\nStatutory Document No, 0124/12\nORDER 2012\n1 \t Title\nText.\n'
            '2 \t Commencement\nText.\n3 Application\nText.\nSCHEDULE\n[article 3(1)]\nMODIFICATIONS\nDetails.')
    rows, _ = _nodes(text, 'n:im', lang='en')
    assert [n.get('label_raw') for n, _ in rows if n['kind'] == 'provision'] == ['1', '2', '3']
    assert rows[-1][0]['kind'] == 'annex'
