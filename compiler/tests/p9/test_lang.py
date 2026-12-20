"""P9 language labels: tag validation and normalisation-invariant detection (FLAG-40127/40128)."""
import unicodedata as ud

import pytest

from compiler.frontends.multilang import lang

GOOD = ("fr", "de-Latn", "nl-BE", "it-Latn-CH", "rm", "und", "ar-001", "fr-Latn", "rm-Latn")
CONTROLS = ("\n", "\r", "\t", "\x00", "\u200b", "\u00a0", " ", "\u2028")


@pytest.mark.parametrize("t", GOOD)
def test_good_tags(t):
    assert lang.valid_tag(t)


@pytest.mark.parametrize("t", GOOD)
@pytest.mark.parametrize("c", CONTROLS)
def test_tags_with_controls_rejected(t, c):
    assert not lang.valid_tag(t + c)
    assert not lang.valid_tag(c + t)


@pytest.mark.parametrize("t", ("", None, "FR", "fr_BE", "fr-latn", "french", "fr-", "x"))
def test_bad_tags(t):
    assert not lang.valid_tag(t)


def test_every_emitted_tag_is_valid():
    assert all(lang.valid_tag(v) for v in lang.TAGS.values())


SAMPLES = ("Il a été abrogé.", "È abrogata.", "für die Bürger", "être ou ne pas être",
           "Les Belges sont égaux devant la loi.", "Alle Belgier sind vor dem Gesetz gleich.",
           "Ogni persona ha diritto al rispetto della sua dignità.")
LANGS = ["de", "fr", "it", "nl"]


@pytest.mark.parametrize("s", SAMPLES)
@pytest.mark.parametrize("form", ("NFD", "NFKC", "NFKD"))
def test_detection_normalisation_invariant(s, form):
    t = ud.normalize(form, s)
    assert lang.detect(s, LANGS) == lang.detect(t, LANGS)
    assert lang.scores(s, LANGS) == lang.scores(t, LANGS)
    assert lang.effective(s, "nl", LANGS) == lang.effective(t, "nl", LANGS)


def test_detector_view_does_not_change_text():
    s = ud.normalize("NFD", "Égalité")
    before = s
    lang.detect(s, LANGS)
    assert s == before and len(lang.detector_view(s)) <= len(s)


def test_inherit_unless_confident_override():
    assert lang.effective("Art. 1", "fr", LANGS) == "fr"
    assert lang.effective("De wet wordt door de Koning uitgevoerd en is van toepassing.", "fr", LANGS) == "nl"
