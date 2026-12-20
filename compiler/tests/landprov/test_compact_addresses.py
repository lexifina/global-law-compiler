"""A storage address is not evidence of the wording printed at that address."""
import pytest
from _lp_util import build, kind, text


@pytest.mark.parametrize('unit,name,line,want', [
    ('2:cn-gongbao-split', 'pt-002.md', '二、关于实施时间', '二、'),
    ('2:cn-gongbao-split', 'pt-003-dup-2.md', '十三、第四条修改如下', '十三、'),
    ('2:cn-gongbao-split', 'pt-003.md', '三年内施行。', None),
    ('2:cn-gongbao-split', 'pt-003.md', '通知：三、施行。', None),
    ('2:cn-gongbao-split', 'art-004-dup-3.md', '- ”第一条”本规定所称', '第一条'),
    ('2:cr-gaceta', 'articulo-16.md', 'Art. 16.—Texto', 'Art. 16.'),
    ('l:cr', 'articulo-24.md', 'Artículo. 22.—Texto', 'Artículo. 22.'),
    ('l:cr', 'articulo-18.md', 'Artículo18.—Texto', 'Artículo18.'),
    ('s:ar-b', 'art-001-dup3.md', 'Art. 1.- Texto', 'Art. 1.'),
    ('s:ar-b', 'art-128.md', 'ARTICULO128.- Texto', 'ARTICULO128.'),
    ('s:ar-b', 'art-128.md', 'Art. 12 de la ley.', None),
    ('l:tr', 'summary.txt', '51-Selçuklu İlçesi', '51-'),
    ('l:tr', 'summary.txt', '103-(Büyükşehir Belediyesi)', '103-'),
    ('l:tr', 'summary.txt', '14.Karatay İlçesi', '14.'),
    ('l:tr', 'summary.txt', '01-04 Şubat 2018', None),
    ('l:tr', 'summary.txt', '25.10.2021 tarih', None),
    ('2:us-cfr', 'sec-003.md', '# § 240.3a44-1 Definitions', '§ 240.3a44-1'),
    ('2:us-cfr', 'sec-004.md', '# § 240.11a1-1(T) Definitions', '§ 240.11a1-1(T)'),
    ('2:us-cfr', 'sec-005.md', '# § 240.3a4-2-240.3a4-6 [Reserved]', '§ 240.3a4-2-240.3a4-6'),
    ('2:us-cfr', 'sec-006.md', '# § 4274.312-§ 4274.319 [Reserved]', '§ 4274.312-§ 4274.319'),
    ('2:us-cfr', 'sec-007.md', '# 86.1860-17 How to apply', '86.1860-17'),
    ('2:us-cfr', 'sec-008.md', '2020.12 report', None),
    ('s:au-qld', 'sec-007a.md', '7A Application', '7A'),
    ('s:au-nsw', 'sec-001-001aa.md', '1.1AA Commencement', '1.1AA'),
    ('s:au-nsw', 'sec-006-frag-sec-012a.md', '12A Title', '12A'),
    ('s:au-nsw', 'sec-013.md', '13, 14 (Repealed)', '13, 14'),
    ('s:au-nsw', 'sec-007-017-007-019.md', '7.17-7.19 (Repealed)', '7.17-7.19'),
    ('s:au-nsw', 'sec-001-001aa.md', '1.2AA report', None),
])
def test_printed_provision(unit, name, line, want):
    tree = build({name: line.encode()}, 1, unit=unit)
    n, = kind(tree, 'provision')
    assert n.get('label_raw') == want
    if want:
        assert n['label_source'] == 'text'
        assert want in text(tree, n)
    if unit == '2:us-cfr' and want:
        heading, = kind(tree, 'heading', 'title')
        assert text(tree, heading) == line.split(want)[1].strip()


@pytest.mark.parametrize('unit,name,line,typ,want', [
    ('s:au-nsw', 'pt-003.md', 'Part 3 Application', 'heading', 'Part 3'),
    ('s:au-nsw', 'sch-002-pt-001.md', 'Part 1 Constitution', 'annex', 'Part 1'),
    ('s:au-qld', 'sch-001a.md', 'Schedule 1A Rules', 'annex', 'Schedule 1A'),
    ('s:au-qld', 'sch-001a-sec-002.md', '2 Application', 'annex', '2'),
    ('2:us-cfr', 'appendix-a.md', '# Appendix A to Part 1—Title', 'annex', 'Appendix A'),
    ('2:eu', 'art-001.md', 'Article 1\nText.\n\nCHAPTER IV\nSCOPE', 'heading', 'CHAPTER IV'),
    ('2:cn-gongbao-split', 'art-001.md', '第一条　正文。\n\n第二章　范围', 'heading', '第二章'),
    ('s:ar-b', 'art-001.md', 'ARTICULO 1.- Texto.\n\nANEXO I\n\nTexto.', 'annex', 'ANEXO I'),
])
def test_structural_token(unit, name, line, typ, want):
    tree = build({name: line.encode()}, 1, unit=unit)
    n, = kind(tree, typ)
    assert n.get('label_raw') == want
    assert n['label_source'] == 'text'
    assert want in text(tree, n)


@pytest.mark.parametrize('unit,name,line,want', [
    ('2:eu', 'art-sole.md', 'Sole article\nThe schedule is replaced.', 'Sole article'),
    ('2:eu', 'text.md', 'SOLE ARTICLE\nThis decision takes effect.', 'SOLE ARTICLE'),
    ('2:eu', 'text.md', 'Sole article in the collection.', None),
    ('2:cr-gaceta', 'disposiciones-transitorias.md', 'Transitorio. Rige hoy.', 'Transitorio.'),
    ('l:cr', 'articulo-43.md', 'SECCION III\nOBLIGACIONES\nArtículos 43.- Son obligaciones:', 'Artículos 43.'),
    ('l:cr', 'articulo-43.md', 'Artículos 44.- Nueva disposición', None),
    ('l:cr', 'articulo-43.md', 'Artículos 43 y 44 de la ley.', None),
])
def test_exceptional_article_label(unit, name, line, want):
    tree = build({name: line.encode()}, 1, unit=unit)
    n, = kind(tree, 'provision')
    assert n.get('label_raw') == want
    if want:
        assert text(tree, n).startswith(want)
        assert n['label_source'] == 'text'
    if line.startswith('SECCION'):
        h, = kind(tree, 'heading')
        assert h['label_raw'] == 'SECCION III'


def test_wrapped_section():
    line = 'Firma.\nANEXO 1\nSECCIÓN\n\n5.\n\nCOSTOS'
    tree = build({'firma.md': line.encode()}, 1, unit='2:cr-gaceta')
    h, = kind(tree, 'heading', 'section')
    assert h['label_raw'] == 'SECCIÓN\n\n5'


@pytest.mark.parametrize('label', ['CAPI?TULO VIII', 'SECCIÓN SÉTIMA'])
def test_heading_variants(label):
    tree = build({'articulo-2.md': f'{label}\nÁmbito\nArtículo 2.- Texto.'.encode()}, 1, unit='l:cr')
    h, = kind(tree, 'heading')
    assert h['label_raw'] == label


@pytest.mark.parametrize('unit,typ,line', [
    ('2:us-cfr', 'annex', 'Appendix to Part 45'),
    ('2:eu', 'heading', 'Section 31 of the Agreement'),
    ('s:au-qld', 'annex', '2015 annual report'),
])
def test_unaddressed_title(unit, typ, line):
    from compiler.frontends.landprov import addresses
    n = {'kind': typ, 'segments': [('blob', 0, len(line), None)], 'ext': {'role': 'title'}}
    addresses.structure(n, unit, {'blob': line.encode()}, lambda _: False)
    assert not n.get('label_raw')
