"""BE: the act's own closing article (entry into force, execution) after an unclosed
quotation is not part of the quoted text."""
from compiler.frontends.multilang import labels

DOC = """Article 1er. L'article 3 du même arrêté est remplacé par ce qui suit : «

Art. 3. Les montants sont fixés comme suit.

Art. 4. Le présent arrêté entre en vigueur le 1er janvier 2021.

Art. 2. Le présent arrêté entre en vigueur le 1er janvier 2022.

Art. 3. Le ministre qui a le Travail dans ses attributions est chargé de l'exécution du présent arrêté.
"""

QUOTED = """Article 1er. L'article 3 du même arrêté est remplacé par ce qui suit : «

Art. 2. Le présent arrêté entre en vigueur le jour de sa publication. »

Art. 2. Notre Ministre des Finances est chargé de l'exécution du présent arrêté.
"""

PLURAL = """Article 1er. L'article 5 du même arrêté est remplacé par ce qui suit : «

Art. 5. Le délai est de trente jours.

Art. 2. Nos Ministres et Nos Secrétaires d'Etat sont chargés de l'exécution du présent arrêté.
"""


def rows(t):
    return [(r["key"], "/".join(r["scope"])) for r in labels.segment(t)]


def test_final_articles_leave_the_quotation():
    r = rows(DOC)
    assert r[1] == ("3", "art:1/quote:_1")
    assert r[2] == ("4", "art:1/quote:_1")   # not the next article number: stays quoted
    assert r[3] == ("2", "")
    assert r[4] == ("3", "")


def test_quoted_closing_article_after_open_mark_stays_quoted():
    r = rows(QUOTED)
    assert r[1] == ("2", "art:1/quote:_1")   # previous line ends with the opening mark
    assert r[2] == ("2", "")


def test_plural_ministers():
    r = rows(PLURAL)
    assert r[1] == ("5", "art:1/quote:_1")
    assert r[2] == ("2", "")
