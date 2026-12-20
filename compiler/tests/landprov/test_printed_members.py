"""Recover a printed address independently of the member's storage path."""
import pytest
from _lp_util import build, kind, text


@pytest.mark.parametrize('unit,name,opening,expected', [
    ('l:cr', 'articulo-24.md', 'Artículo 16 (Sic).—Texto.', 'Artículo 16'),
    ('l:cr', 'articulo-2.md', '2- Se acuerda.', '2-'),
    ('l:cr', 'articulo-2-transitorio.md', 'II. Sobre el pago.', 'II.'),
    ('l:lv-local', 'pt-017.md', '17. pabalsts tiek izmaksāts.', '17.'),
    ('l:tr', 'summary.txt', '9- KARAR NO: 123=', '9-'),
    ('l:tr', 'summary.txt', 'a) Karar.', 'a)'),
    ('l:tr', 'summary.txt', '5216 sayılı Kanun.', None),
    ('l:tr', 'summary.txt', '2021 yılında karar.', None),
    ('s:au-nsw', 'sec-002-note-sec-003.md', '3\nSchedule 3 sets out provisions.', '3'),
    ('s:au-nsw', 'pt-006.md', 'Part 6 Legal costs\nNote-\nThe provisions apply.', 'Part 6'),
    ('s:au-qld', 'sec-182.md', '182 [Repealed]', '182'),
    ('s:au-qld', 'sec-182.md', '2020 amendments.', None),
])
def test_address(unit, name, opening, expected):
    tree = build({name: opening.encode()}, 1, unit=unit)
    n, = kind(tree, 'provision')
    assert n.get('label_raw') == expected
    if expected:
        assert n.get('label_source') == 'text'
        assert text(tree, n).startswith(expected)


def test_dated_supplementary_excerpt_without_prefix():
    s = ('---\ntitle: 条例\n---\n条例\n第1条 文。\n第2条 文。\n附則(昭和44年6月27日規則第40号)\n'
         '1 施行。\n2 文。\n(昭和45年7月6日規則第37号)抄\n(割合)\n第22条 第1条の規定による。\n附則\n施行。')
    tree = build({'law.md': s.encode()}, 0, 'law.md', unit='l:jp-example')
    assert any(p.get('label_raw') == '第22条' for p in kind(tree, 'provision'))
    assert not any('抄' in text(tree, p) for p in kind(tree, 'provision'))


def test_gaceta_with_separate_publication_ticket():
    closing = 'San José, 08 de octubre del 2008.—Proceso Legal.—Dirección.\n\n1 vez.—O. C. Nº 200.—(12345).'
    tree = build({'articulo-15.md': ('Artículo 15.—Rige hoy.\n\n' + closing).encode()}, 1, unit='2:cr-gaceta')
    assert [text(tree, p) for p in kind(tree, 'provision')] == ['Artículo 15.—Rige hoy.']
    assert [text(tree, p) for p in kind(tree, 'signature')] == [closing]
