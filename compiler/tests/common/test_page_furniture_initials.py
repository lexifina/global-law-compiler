"""common/page_furniture.py, page-foot initials (U4, AST wave 2, 18 Dec 2026).

Each page of a scanned Benin decree is initialled by hand at its foot; OCR reads the paraphe as one or two
short "words".  Positive excerpt: decrets/2018/2018-332 of benin-law as re-OCR'd from the SGG scan
(ast-wave2/u4/bj-v4/texts/decrets/2018/2018-332-.../texte-integral.md, sha256 5bf79c919f5bf0f0...), lines 40-62.
Negatives: a sentence that runs over the page break, function words, roman numbers, a line inside a paragraph.
"""
from compiler.frontends.common import page_furniture as PF

BJ = ("Ibrahim GBAGUIDI.\n"
      "L'intéressé est remis à la disposition du Ministère de la Justice et de la Législation.\n"
      "If\n"
      "\n"
      "Article 2\n"
      "Le présent décret, qui prend effet pour compter de la date de sa signature, abroge\n"
      "II sera publié au Journal officiel.\n"
      "AMPLIATIONS : PR 6 AN 4 CS 2 CC 2 HAAC 2 HCJ 2 MJL 2 MEF 2 AUTRES MINISTERES 20 SGG 4 INTERESSE 1\n"
      "JORB 1\n"
      "Af\n")


def _found(text):
    d = text.encode()
    return [(d[s:e].decode(), r) for s, e, r in PF.spans(d)]


def test_bj_page_foot_initials():
    assert _found(BJ) == [("If", "initials"), ("Af", "initials")]


def test_byte_accounting():
    d = BJ.encode()
    sp = PF.spans(d)
    rest = b"".join(d[a:b] for a, b in zip([0] + [e for _, e, _ in sp], [s for s, _, _ in sp] + [len(d)]))
    assert rest.decode() == BJ.replace("\nIf\n", "\n\n").replace("\nAf\n", "\n\n")   # every other byte, in order
    assert all(d[s:e].strip() == d[s:e] and b"\n" not in d[s:e] for s, e, _ in sp)    # whole lines, no blanks


def test_sentence_over_the_page_break_is_text():
    t = "Le Ministre est chargé.\nLes\n\nmesures prises restent en vigueur.\n"
    assert _found(t) == []                       # function word, and the next page continues in lower case
    t2 = "Le Ministre est chargé.\nOff\n\nmesures prises restent en vigueur.\n"
    assert _found(t2) == []                      # next page starts in lower case: the short line is text


def test_function_words_and_roman_numbers_are_text():
    for w in ("Le", "de", "Et", "IV.", "II", "ou", "etc"):
        assert _found(f"Article 3 est abrogé.\n{w}\n\nArticle 4\n") == [], w


def test_inside_a_paragraph_is_text():
    assert _found("Article 1er.\nAf\nsuite du texte.\n") == []      # no page end after it
    assert _found("Il est nommé\nAf\n\nArticle 2\n") == []          # the line before it is not complete
