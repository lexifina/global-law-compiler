"""FLAG-20181: a standalone language plate page is furniture (language kept), not a paragraph;
text after the plate on the same page keeps the page readable."""
from compiler.frontends.un_pdf.adapter import textless, plates, RUNNING

PREFIX = "    Volume 2421, I-43718\n\n\n[ "


def page(name):
    return (PREFIX + name + " ]\n\n\n\n\n              463\n").encode()


def test_plate_page_textless():
    for name in ("ENGLISH TEXT – TEXTE ANGLAIS", "FRENCH TEXT – TEXTE FRANÇAIS",
                 "SPANISH TEXT – TEXTE ESPAGNOL", "RUSSIAN TEXT — TEXTE RUSSE"):
        assert textless(page(name)), name


def test_plate_with_article_is_text():
    assert not textless(page("ENGLISH TEXT – TEXTE ANGLAIS") + b"Article 1\nThe rule applies on entry into force.\n")
    assert not textless(page("ENGLISH TEXT – TEXTE ANGLAIS") + b"The Parties have agreed as follows to this text.\n")


def test_plate_language_kept():
    assert plates(page("FRENCH TEXT – TEXTE FRANÇAIS")) == [["FRENCH", "FRANÇAIS"]]


def test_prose_bracket_not_plate():
    assert not RUNNING.match("[ the text of the agreement shall be English ]")
    assert not RUNNING.match("[TRANSLATION – TRADUCTION]")
    assert plates(b"see the English text - texte anglais\n") == []
