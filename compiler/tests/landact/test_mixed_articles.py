"""Recover article series where only some displays were marked or recognised."""
from compiler.tests.landact.test_sparse import parse, paths


def arts(*nums):
    return [f'art:{i}' for i in nums]


def test_premier():
    nodes = parse(['Article premier : Il est institué un fonds.' + ' Texte.'*30,
                   'Article 2 : La politique.' + ' Règle.'*30, 'Article 3 : Le conseil.' + ' Conseil.'*35])
    assert paths(nodes) == arts(1, 2, 3)
    assert any(n.get('label_raw') == 'Article premier' for n in nodes)


def test_md_alternation():
    nodes = parse(['## Art. 1°', 'Uma.', '## Art. 2°', 'Duas.', '## Art. 3º', 'Três.', '## Art. 4°', 'Quatro.',
                   '## Art. 5º', 'Cinco.', '## Art. 6º', 'Seis.'])
    assert paths(nodes) == arts(*range(1, 7))


def test_inline_between_marked_articles():
    nodes = parse(['## Art. 1º', ') Uno.', '## Art. 2º', ') Dos y autorización .Art. 3º)', 'Será obligatorio.',
                   '## Art. 4º', ') Cuatro.', '## Art. 5º', ') Cinco.'])
    assert paths(nodes) == arts(*range(1, 6))
    assert any(n.get('label_raw') == 'Art. 3º' for n in nodes)


def test_hyphenated():
    nodes = parse(['Art. 1. - O pessoal.', 'Art. 2. - Constitui renda.', 'Art. 3 - Os práticos.' + ' Lei.'*50,
                   'Art. 4 - Os conselhos.', 'Art. 5 - A presente lei entrará em vigor.'])
    assert paths(nodes) == arts(*range(1, 6))


def test_french_headings_and_gaps():
    nodes = parse(['Titre I : Des dispositions générales', 'Chapitre 1 : Des définitions', '# Article 1',
                   'Le conseil.', '# Article 2', 'Le président.', 'TITRE II : DES RÈGLES', 'Chapitre 1 Du permis',
                   'Article 11', 'Le maire.', 'Article 12', 'Le permis.', 'Chapitre 2 : Du personnel',
                   'Article 24', 'La taxe.'])
    assert paths(nodes) == arts(1, 2, 11, 12, 24)
    assert sum(n['kind'] == 'division' for n in nodes) == 5


def test_instrument_with_attached_regulation():
    nodes = parse(['## Điều 1. Ban hành kèm theo Quyết định này.', '## Điều 2. Hiệu lực thi hành',
                   'Nội dung./.', 'QUY ĐỊNH', 'Về giá', '(Ban hành kèm theo Quyết định số 1)',
                   'Chương I', 'QUY ĐỊNH CHUNG', '## Điều 1. Phạm vi', 'A', '## Điều 2. Đối tượng', 'B',
                   '## Điều 3. Quy định', 'C'])
    assert paths(nodes) == arts(1, 2) + ['ann:1/art:1', 'ann:1/art:2', 'ann:1/art:3']
    assert sum(n['kind'] == 'annex' for n in nodes) == 1
    assert sum(n['kind'] == 'division' for n in nodes) == 1


def test_echo_and_citations_are_not_articles():
    nodes = parse(['## Art. 1°', 'Art. 1º Os artigos', 'Art. 2º da Lei', 'Art. 2 - os direitos',
                   '“Art. 3 - Os direitos.”', '## Art. 2°', 'A lei.', '## Art. 3°', 'Termina.'])
    assert paths(nodes) == arts(1, 2, 3)


def test_ko_two_date_styles():
    nodes = parse(['## 제1조', '내용', '## 부칙', '본문', '부칙〈2021. 3. 5. 규칙 제123호〉',
                   '## 제1조', '제1조(시행일) 내용'], 'ko')
    assert paths(nodes) == ['art:1', 'sch:2/art:1']
