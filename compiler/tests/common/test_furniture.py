import pytest

from compiler.frontends.common.furniture import (PAGE_NO, place_date_line, rule_line, running_furniture,
                                                 sign_line, signature_start, trailing_for)
from compiler.frontends.common.span_close import close_span

PLACE_DATE = [
    ("it", "Napoli, 15 giugno 2007"),
    ("it", "Dato a Roma, addì 3 marzo 2010"),
    ("pl", "Warszawa, dnia 5 maja 2010 r."),
    ("hu", "Budapest, 2007. június 1."),
    ("pt", "Brasília, 5 de maio de 2010; 189º da Independência e 122º da República."),
    ("es", "Dado en Madrid, a 3 de mayo de 2010."),
    ("de", "Berlin, den 3. Mai 2010"),
    ("fr", "Fait à Paris, le 1er mai 2010."),
    ("en", "Done at Brussels, 3 May 2010"),
    ("fr", "Donné à Bruxelles, le 31 août 1972."),
    ("nl", "Gegeven te Brussel, 3 mei 2010."),
    (None, "Warszawa, 05.05.2010 r."),
]
NOT_PLACE_DATE = [
    "Il presente decreto entra in vigore il 15 giugno 2007.",
    "Art. 5, 15 giugno 2007",
    "Ustawa wchodzi w życie z dniem 1 stycznia 2011 r.",
    "Diese Verordnung tritt am 3. Mai 2010 in Kraft.",
    "12",
]


@pytest.mark.parametrize("lang,t", PLACE_DATE)
def test_place_date(lang, t):
    assert place_date_line(t, [lang] if lang else None)
    assert place_date_line(t)


@pytest.mark.parametrize("t", NOT_PLACE_DATE)
def test_not_place_date(t):
    assert not place_date_line(t)


def test_page_no_and_rule_and_sign():
    for t in ("12", "- 12 -", "Page 3 of 9", "str. 4", "Seite 2"):
        assert PAGE_NO.match(t)
    assert not PAGE_NO.match("12. Short title")
    assert rule_line("---") and rule_line(" *** ") and not rule_line("-- a")
    assert sign_line("Issued in Renton, Washington, on May 3, 2010.") and not sign_line("Issued shares")


def test_running_furniture():
    lines, pages = [], []
    bodies = ("Alpha applies.", "Beta applies.", "Gamma applies.", "Delta applies.")
    for p in range(4):
        for t in ("OFFICIAL JOURNAL No %d" % (p + 1), "Art. %d" % (p + 1), bodies[p], str(p + 1)):
            lines.append(t)
            pages.append(p)
    out = running_furniture(lines, pages)
    heads = {i for i, t in enumerate(lines) if t.startswith("OFFICIAL")}
    nums = {i for i, t in enumerate(lines) if t.isdigit()}
    assert out == heads | nums
    assert running_furniture(lines[:8], pages[:8]) == nums & set(range(8))   # head on 2 pages only


def test_signature_start_rule():
    lines = ["Art. 9", "Text.", "---", "The President", "J. Smith"]
    assert signature_start(lines, 0, len(lines)) == 2
    lines2 = ["Art. 9", "Text.", "---", "Art. 10", "More."]
    assert signature_start(lines2, 0, 2) is None
    assert signature_start(lines2, 0, len(lines2)) is None


@pytest.mark.parametrize("lines,want", [
    (["Art. 12", "Il presente decreto entra in vigore il giorno successivo.", "Napoli, 15 giugno 2007",
      "BASSOLINO"], 2),
    (["Art. 3", "Ustawa wchodzi w życie po upływie 14 dni od dnia ogłoszenia.", "Warszawa, dnia 5 maja 2010 r.",
      "Prezes Rady Ministrów: D. Tusk"], 2),
    (["§ 4", "This rule is effective June 1, 2010.", "Issued in Renton, Washington, on May 3, 2010.",
      "Ali Bahrami,", "Manager, Transport Airplane Directorate."], 2),
    (["Art. 1", "Text that mentions Roma, 3 marzo 2010 inside a long sentence of the article body itself."], None),
])
def test_signature_start_place_date(lines, want):
    assert signature_start(lines, 0, len(lines)) == want


def test_label_line_never_returned():
    assert signature_start(["Napoli, 15 giugno 2007", "X"], 0, 2) is None


def test_trailing_for_with_span_close():
    data = "Article 3\nText.\nFait à Paris, le 1er mai 2010.\nLe Président".encode("utf-8")
    cut, why = close_span(data, 0, len(data), trailing=trailing_for("fr"))
    assert why == "trailing" and data[:cut].decode() == "Article 3\nText.\n"
    with pytest.raises(KeyError):
        trailing_for("xx")


def test_be_closing_with_span_close():
    """BE (Moniteur belge): the enacting close "Promulguons la présente loi ..." then "Donné à Bruxelles, le ..."
    ended inside the last article in p9-lang's B1 sample (FLAG-10267, BE 2014029384 Art.67 @52393)."""
    t = "Art. 67\nLa présente loi entre en vigueur le jour de sa publication.\nPromulguons la présente loi, ordonnons qu'elle soit revêtue du sceau de l'Etat.\nDonné à Bruxelles, le 3 mai 2014.\nPHILIPPE"
    data = t.encode("utf-8")
    cut, why = close_span(data, 0, len(data), trailing=trailing_for("fr"))
    assert why == "trailing" and data[:cut].decode().endswith("publication.\n")
    nl = "Art. 67\nDeze wet treedt in werking.\nKondigen deze wet af, bevelen dat zij met 's Lands zegel zal worden bekleed.\nGegeven te Brussel, 3 mei 2014."
    data = nl.encode("utf-8")
    cut, why = close_span(data, 0, len(data), trailing=trailing_for("nl"))
    assert why == "trailing" and data[:cut].decode() == "Art. 67\nDeze wet treedt in werking.\n"


@pytest.mark.parametrize("t", [
    "بيروت في: 28 اذار 2000",
    "بيروت في 3 آب 1996",
    "صدر في دمشق في 12 تشرين الأول 2004",
    "القاهرة في 5 يناير 2010",
    "بيروت في 1/2/2001",
])
def test_ar_place_date(t):
    assert place_date_line(t)
    assert place_date_line(t, ["ar"]) or "/" in t


@pytest.mark.parametrize("t", [
    "المادة 3 - يعمل بهذا القانون فور نشره في الجريدة الرسمية",
    "في 28 اذار 2000 صدر القانون رقم 12 المتعلق بتنظيم المهن الحرة وتعديلاته اللاحقة",
])
def test_ar_not_place_date(t):
    assert not place_date_line(t, ["ar"])


def test_ar_signature_start():
    lines = ["المادة 5 - يعمل بهذا القانون فور نشره.", "---", "بيروت في: 28 اذار 2000", "الامضاء: اميل لحود"]
    assert signature_start(lines, 0, len(lines)) == 1


# Cyrillic closings: evidence from the held russia-law (кодексы/*/подписание.md, 50 of 50 files) and
# ukraine-law (kodeksy/kryminalnyi-kodeks/prykintsevi-ta-perekhidni-polozhennia.md:52) corpora
@pytest.mark.parametrize("t,lang", [
    ("Москва, Кремль", "ru"),
    ("13 июня 1996 года", "ru"),
    ("30 декабря 2001 года № 195-ФЗ", "ru"),
    ("м. Київ 5 квітня 2001 року № 2341-III", "uk"),
    ("м. Київ, 13 квітня 2012 року", "uk"),
    ("5 квітня 2001 року", "uk"),
])
def test_cyrillic_place_date(t, lang):
    assert place_date_line(t, [lang])
    assert place_date_line(t)


@pytest.mark.parametrize("t", [
    "г. Астана - 746 824 тыс. тенге.",
    "г. Минск",
    "Настоящий Федеральный закон вступает в силу 1 января 2020 года.",
    "Цей Кодекс набирає чинності з 1 вересня 2001 року.",
    "Статья 5. 1 января 2020 года",
])
def test_cyrillic_not_place_date(t):
    assert not place_date_line(t)


# Arabic closings observed in repo-act fdb1c89 s00 (n:lb), 16 Dec.
def test_ar_place_comma_and_sana():
    from compiler.frontends.common.furniture import place_date_line
    assert place_date_line("بيروت, في 18 نيسان 1996", ["ar"])
    assert place_date_line("بيروت في 8 ايار سنة 1954", ["ar"])
    assert place_date_line("بيروت في 8 ايار 1954", ["ar"])


def test_ar_bare_numeric_date_only_for_ar():
    from compiler.frontends.common.furniture import place_date_line
    assert place_date_line("في 28/2/1956", ["ar"])
    assert not place_date_line("في 28/2/1956", ["fr"])
    assert not place_date_line("المادة 3 في 28/2/1956 تطبق", ["ar"])


def test_signer_marks():
    from compiler.frontends.common.furniture import signer_marks
    assert "صدر عن" in signer_marks("ar") and signer_marks("fr") == ()

