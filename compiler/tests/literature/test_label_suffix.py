"""Labels with suffixes against a label regex that cut into the next word.

AKN (num and eId conventions), USLM (num) and reference parsers such as Linkoln
keep inserted-provision suffixes as part of the label: "Art. 33 bis", "\u00a7 42 d",
"Artikel 2ca". A lowercase tail alone does not mark a fault. Measured on the
lawlint index of 26 countries (EXP-30223): of 32,626 labels "<keyword> N <letter>"
with a space, 31,769 had the next word glued on (the letter was cut from it:
"1 s|traipsnis", "26 j|uin 1966", "Article 50 d|uodecies"), and 857 were genuine
labels followed by a heading, a stop or the end of the line.

The rule tested: a single letter after a space, with lowercase letters glued
straight after it in the following text, is a cut word, not a label. A lone
letter followed by a space, a stop or nothing, a Latin suffix word and a glued
suffix (2ca, 33aaa, 611fza, 1er) are labels.
"""
import re
import unittest

LATIN = ("bis", "ter", "quater", "quinquies", "sexies", "septies", "octies",
         "novies", "nonies", "decies", "undecies", "duodecies", "terdecies",
         "quaterdecies", "quinquiesdecies", "qua", "quinto", "sexto")
ONE_LETTER = re.compile(r"^(?P<head>.*\d)\s(?P<letter>[^\W\d_])$")


def is_cut_label(label, following):
    """Reference classifier: True when label_raw ends in a letter cut from the next word."""
    m = ONE_LETTER.match(label)
    if not m:
        return False
    return bool(following) and following[0].islower()


def repaired(label, following):
    """The label without the cut letter, and the restored following text."""
    m = ONE_LETTER.match(label)
    return m.group("head"), m.group("letter") + following


GENUINE = [  # (label_raw, following text): all from the census or B1 stores
    ("\u00a7 42 d", " Anwendungsbereich"), ("Art. 33 bis", " Le d\u00e9lai"),
    ("Artikel 2ca", ""), ("\u00a7 33aaa", " Rozsah"), ("Art. 611fza", " 1."),
    ("\u00a7 53ca", ""), ("Art. 6qua", " Begriffe"), ("Article 1er", " La pr\u00e9sente"),
    ("Article 1erbis", ""), ("Art. 46 b", " M\u00fcndungen"), ("Article 8 a", ""),
    ("Anexa 3 a", ""), ("Artikel 9 a", ". De minister"), ("\u00a7 1 e", " Zust\u00e4ndigkeit"),
    ("Art.28 c", " "), ("Article 50 duodecies", " Les"), ("Norma 43 septies", " "),
]
CUT = [  # (label_raw, following text, repaired label, restored word start)
    ("Article 50 d", "uodecies. Les", "Article 50", "duodecies"),
    ("1 s", "traipsnis. Taikymo sritis", "1", "straipsnis"),
    ("26 j", "uin 1966", "26", "juin"),
    ("\u010cl\u00e1nek 8 s", "tanov\u00ed, \u017ee", "\u010cl\u00e1nek 8", "stanov\u00ed"),
    ("\u00a7 18 l", "\u00f5ike 2", "\u00a7 18", "l\u00f5ike"),
    ("Norma 43 s", "epties", "Norma 43", "septies"),
    ("art. 395 d", "in Codul fiscal", "art. 395", "din"),
    ("Anlage 2 z", "u \u00a7 38", "Anlage 2", "zu"),
    ("Artikel 152 e", "n 153", "Artikel 152", "en"),
    ("\u00a7 7 z", "nie", "\u00a7 7", "znie"),
    ("Art. 144 q", "uinto", "Art. 144", "quinto"),
]


class TestSuffixLabels(unittest.TestCase):
    def test_genuine_labels_kept(self):
        for label, following in GENUINE:
            with self.subTest(label=label):
                self.assertFalse(is_cut_label(label, following))

    def test_cut_labels_rejected(self):
        for label, following, _, _ in CUT:
            with self.subTest(label=label):
                self.assertTrue(is_cut_label(label, following))

    def test_repair_restores_bytes(self):
        # Exact source: the repair moves the letter, it never drops a byte.
        for label, following, head, word in CUT:
            with self.subTest(label=label):
                h, rest = repaired(label, following)
                self.assertEqual(h, head)
                self.assertTrue(rest.startswith(word))
                self.assertEqual(len(label) + len(following), len(h) + 1 + len(rest))

    def test_lowercase_tail_alone_is_not_a_fault(self):
        # The EXP-30221 rule (lowercase tail = fault) would reject these.
        tails = [l for l, _ in GENUINE if re.search(r"[a-z]$", l)]
        self.assertGreaterEqual(len(tails), 12)
        self.assertTrue(all(not is_cut_label(l, f) for l, f in GENUINE))

    def test_latin_suffix_words_are_labels(self):
        for word in LATIN:
            self.assertFalse(is_cut_label("Art. 12 " + word, " Texte"))
