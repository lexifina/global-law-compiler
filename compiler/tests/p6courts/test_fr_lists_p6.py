"""French printed lists: "ou", a comma before et/ou, ordinal qualifiers between members, glued suffixed
numbers, capital suffixes next to ET/OU, "P.2 du présent règlement" (FLAG-40215/40217/40219/40221/40226/40228)."""
import pytest

from compiler.frontends.p6courts import cites


def _spans(text):
    return [text[a:b] for a, b, _, kind, _ in cites.find("fr-cass", text) if kind == "legislation"]


WHOLE = [
    "ARTICLES 1134, ET 1156", "ARTICLES 6, 7, ET 8", "ARTICLES 179 OU 180", "articles 30 ou 30-1",
    "ARTICLES 35 OU 35-A", "articles 393 à\n397, ou 400", "articles L. 2213-1, L.\n2213-2, et L. 2512-14",
    "articles 44, 47 ou 48", "articles 12, 13, et 39", "articles 5 ou 6",
    "articles 11, 3e alinéa, et 12bis", "articles 11, 2e phrase, ou 12bis", "articles 11, 1er tiret, et 12bis",
    "articles 105,105bis,109, et 127", "articles 105,105ter,109, et 127", "articles 105,105quater,109, et 127",
    "ARTICLES 150 QUATER ET 150 QUINQUIES", "ARTICLES 1844 BIS ET 1845 BIS", "ARTICLES 115 BIS ET 208-3",
    "ARTICLES 119BIS ET 109.1-2", "ARTICLES 204 BIS ET 119 BIS", "ARTICLES 15TER OU 16",
    "article 1649 septies F", "articles 1er et 2", "articles 2, 3, 4", "article 266 sexies I-6",
]


@pytest.mark.parametrize("token", WHOLE)
def test_whole_list(token):
    assert _spans("«" + token + "»") == [token]


@pytest.mark.parametrize("token", ["article 5, 4e alinéa", "article 5, 1er alinéa", "article 4, 2ième alinéa",
                                   "article 7, 3e tiret", "article 17, 2e phrase"])
def test_trailing_ordinal_keeps_parent(token):
    assert _spans(token) == [token.split(",")[0]]


@pytest.mark.parametrize("text,want", [
    ("articles 2, 3 ou 25 %", "articles 2, 3"), ("articles 2, 3 ou 3 ans", "articles 2, 3"),
    ("articles 2, 3, ou 18 euros", "articles 2, 3"), ("articles 4, 5,25 %", "articles 4, 5"),
    ("articles 4, 5,2024 euros", "articles 4, 5"), ("articles 4, 5, 3e alinéa, ou 3 ans", "articles 4, 5"),
    ("articles 2 et 3 000 euros", "articles 2"), ("articles 2 ou 3 fois", "articles 2"),
    ("articles 485, 2e alinéa, du code pénal", "articles 485"), ("article 5,2e alinéa", "article 5"),
])
def test_quantities_and_qualifiers_stay_outside(text, want):
    assert _spans(text)[0] == want


def test_regulation_p_address():
    assert _spans("article P.2 du\nprésent règlement")[0].startswith("article P.2")
    assert _spans("article P.2 du présent règlement")[0].startswith("article P.2")


@pytest.mark.parametrize("text", ["article p.2 du présent règlement", "article P.2 du livre"])
def test_page_is_not_an_article(text):
    assert _spans(text) == []


@pytest.mark.parametrize("n", ["1er", "1ER", "1 er", "1 ER", "1\u00a0er", "1 erbis", "1 erter", "1\nerbis", "1\ner"])
def test_split_ordinal_extent(n):
    address = "article " + n
    assert [(a, b) for a, b, _, k, _ in cites.find("fr-cass", address + ",") if k == "legislation"] == [(0, len(address))]


@pytest.mark.parametrize("prose", ["reste applicable", "est modifié", "erroné", "entre en vigueur"])
def test_split_ordinal_prose(prose):
    assert [(a, b) for a, b, _, k, _ in cites.find("fr-cass", "article 1 " + prose) if k == "legislation"] == [(0, 9)]


@pytest.mark.parametrize("n", ["1er", "1ER", "1 er", "1 ER", "1\u00a0er"])
@pytest.mark.parametrize("gap", [" ", "\n"])
def test_own_order_numbering_inline(n, gap):
    text = ("DECIDE :" + gap + "ARTICLE " + n + " : - Renvoi à l\u2019article 3 du code civil."
            + gap + "ARTICLE 2 : - Notification.")
    assert {a for a, _, _, k, _ in cites.find("fr-cass", text) if k == "legislation"} == {text.index("article 3")}


def test_quoted_code_keeps_its_articles():
    text = "Le code dispose : «\nARTICLE 1 er : - Objet.\nARTICLE 2 : - Champ. »"
    assert {a for a, _, _, k, _ in cites.find("fr-cass", text) if k == "legislation"} == {
        text.index("ARTICLE 1"), text.index("ARTICLE 2")}


# Real fr-cass list forms measured over the b1.9 s00 sources (18 changed spans, all read by hand).
@pytest.mark.parametrize("text, want", [
    ("ARTICLES 413 BIS ET 431 DU CODE DES DOUANES,", "ARTICLES 413 BIS ET 431 DU CODE DES DOUANES"),
    ("articles L. 1132-1, et L. 1134-1 du code du travail,", "articles L. 1132-1, et L. 1134-1 du code du travail"),
    ("articles L 622-24, et R 622-22 du code du commerce.", "articles L 622-24, et R 622-22 du code du commerce"),
    ("aux articles R.631-3 ou R.631-4, ni", "articles R.631-3 ou R.631-4"),
    ("l'article 1843-4-I ou 1843-4-II du code civil ;", "article 1843-4-I ou 1843-4-II du code civil"),
    # a Latin suffix followed by an unjoined number keeps the suffix (no digit-group reading after a word)
    ("des articles 369, 414, 426, 432 bis 435, 436 et 437 du code", "articles 369, 414, 426, 432 bis"),
])
def test_measured_lists(text, want):
    got = [text[a:b] for a, b, _, k, _ in cites.find("fr-cass", text) if k == "legislation"]
    assert got[:1] == [want]
