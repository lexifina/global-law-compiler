"""BE: a quotation that literal pairs close later in the same zone is kept, both for a
second opener at line end (FLAG-40180) and for a quoted closing article (FLAG-40181);
without a closer the recovery still applies."""
from compiler.frontends.multilang import labels


def rows(t):
    return [(r["key"], r["scope"]) for r in labels.segment(t)]


NEST = "Art. 1. X : « Les mots «\n\nX » :\n\nArt. 2. Y. »\n\nArt. 2. Z.\n"
NEST_INLINE = "Art. 1. X : « Les mots « X » :\n\nArt. 2. Y. »\n\nArt. 2. Z.\n"
FINAL = ("Art. 1. X : « Y.\n\nArt. 2. Le présent arrêté entre en vigueur demain. »\n\n"
         "Art. 2. Y.\n")
FINAL_OPEN = ("Art. 1. X : « Y.\n\nArt. 2. Le présent arrêté entre en vigueur demain.\n\n"
              "Art. 2. Y.\n")
WANT = [("1", []), ("2", ["art:1", "quote:_1"]), ("2", [])]


def test_second_opener_at_line_end():
    assert rows(NEST) == WANT


def test_second_opener_inline():
    assert rows(NEST_INLINE) == WANT


def test_quoted_closing_article():
    assert rows(FINAL) == WANT


def test_closing_article_without_closer():
    assert rows(FINAL_OPEN) == [("1", []), ("2", []), ("2", [])]
