import re

from compiler.frontends.common import latin_ordinals as L

# the tables kept on the branches (see the module docstring), copied as they are
COPIES = {
    "gazette": "bis ter quater quinquies sexies",
    "pdffam": "bis ter quater quáter quinquies sexies",
    "landprov-es": "bis ter quater quáter",
    "un_pdf": "bis ter quater quinquies sexies septies octies nonies decies",
    "multilang": "bis ter quater quinquies sexies septies octies novies nonies decies undecies "
                 "duodecies terdecies quaterdecies quindecies sexdecies septdecies octodecies "
                 "novodecies vicies semel",
    "scripts": "bis ter quater quinquies sexies septies octies novies nonies decies undecies "
               "duodecies terdecies quaterdecies quinquiesdecies",
    "p6courts": "bis ter quater quinquies sexies septies octies nonies decies",
}


def test_every_copy_word_is_read():
    for name, words in COPIES.items():
        for w in words.split():
            assert L.canonical(w), (name, w)
            assert L.SUFFIX_RE.fullmatch(w), (name, w)


def test_values():
    assert [L.value(w) for w in "semel bis ter quater quinquies sexies septies octies".split()] == list(range(1, 9))
    assert L.value("nonies") == L.value("novies") == 9
    assert L.value("quindecies") == L.value("quinquiesdecies") == 15
    assert L.value("vicies") == 20
    assert L.value("Quáter") == 4 and L.canonical("QUÁTER") == "quater"


def test_longest_first_and_whole_word():
    assert L.SUFFIX_RE.match("terdecies").group(0) == "terdecies"
    assert L.SUFFIX_RE.match("quaterdecies").group(0) == "quaterdecies"
    for w in ("terme", "bisher", "Bisection", "terza", "decimal"):
        assert L.SUFFIX_RE.match(w) is None, w
    assert L.SUFFIX_RE.match("bis.").group(0) == "bis"
    assert L.SUFFIX_RE.match("ter)").group(0) == "ter"


def test_after_a_number():
    pat = re.compile(r"\d+" + L.suffix_pattern() + "?")
    assert pat.fullmatch("183quater") and pat.fullmatch("5 bis") and pat.fullmatch("10ter")
    assert pat.match("5 bisher").group(0) == "5"


def test_split_number():
    assert L.split_number("183quater") == ("183", "quater")
    assert L.split_number("5 bis") == ("5", "bis")
    assert L.split_number("12") == ("12", None)
    assert L.split_number("19 nonies") == ("19", "novies")
    assert L.split_number("5 Scope") is None


def test_thai_and_arabic():
    assert L.canonical("ทวิ") == "bis" and L.value("ทศ") == 10
    for a in L.AR_BIS:
        assert L.canonical(a) == "bis"
    assert len(set(L.AR_BIS)) == 5


# FLAG-40172 (glc-tlg 51fc6c5): Thai, Arabic and decomposed-acute words, attached or spaced.
def test_split_number_accepts_every_canonical_word_with_marks():
    import unicodedata
    from compiler.frontends.common import latin_ordinals as lex
    for digit, words in [("๓", lex.TH), ("٣", lex.AR_BIS), ("3", ("quáter", "qua\u0301ter", "terdecies"))]:
        for word in words:
            for gap in ("", " "):
                exp = lex.canonical(word)
                assert exp is not None
                assert lex.split_number(digit + gap + word) == (digit, exp), (digit, gap, word)
                assert lex.split_number(digit + gap + word + "x") is None
    assert lex.split_number("12") == ("12", None)
    assert lex.split_number("5 bisx") is None
