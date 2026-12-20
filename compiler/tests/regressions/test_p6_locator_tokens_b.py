"""FLAG-20177: a citation must not invent a different provision by clipping a token."""
from importlib.util import find_spec
from unittest import SkipTest

if find_spec('compiler.frontends.p6courts') is None:
    raise SkipTest('requires compiler.frontends.p6courts checkout')

from compiler.frontends.p6courts import cites


def _covers(court, source, locator):
    spans = cites.find(court, source)
    assert any(a == 0 and b >= len(locator) and kind == "legislation"
               and not source[b:b+1].isalnum() for a, b, _, kind, _ in spans), spans


def test_french_list_before_alinea():
    _covers("fr-cass", "articles 485 et 486 alinéa 2", "articles 485 et 486")


def test_french_list_before_short_alinea():
    _covers("fr-cass", "articles 51, 53 et 76 al. 4", "articles 51, 53 et 76")


def test_polish_mixed_article_suffix():
    _covers("pl-nsa", "art. 15zzs4 ust. 2", "art. 15zzs4")


def test_polish_sentence_word():
    _covers("pl-nsa", "art. 193 zd. drugie", "art. 193 zd. drugie")


def test_german_long_law_name():
    text = "§ 2 Betäubungsmittelgesetz"
    _covers("de-bverwg", text, text)


def test_german_layout_spaces():
    _covers("de-bverwg", "§ 60     Abs. 1 AufenthG", "§ 60     Abs. 1")


def test_french_ordinal_control():
    _covers("fr-cass", "article 1er du code civil", "article 1er")
