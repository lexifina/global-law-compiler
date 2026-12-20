"""Exact printed token, normalized number, and non-number contexts."""
from compiler.frontends.common.cjk_numerals import read_japanese_item


def test_printed_labels():
    for t, raw, number in [
        ('２　本文', '２', '2'), ('11 本文', '11', '11'), ('三の二　本文', '三の二', '3_2'),
        ('- （３）の２　例', '（３）の２', '3_2'), ('(12)本文', '12', '12'),
        ('二十一　本文', '二十一', '21'), ('１２の3　本文', '１２の3', '12_3'),
    ]:
        assert read_japanese_item(t) == (raw, number)


def test_no_match():
    for t in ['第２項', '第１条　例', '「２　例」', '二年', '表１', '３　', '３. 月', '１２３４５６７８９０　例']:
        assert read_japanese_item(t) is None
