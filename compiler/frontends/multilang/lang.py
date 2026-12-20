"""Language labels for provision text: BCP 47 tags and a function-word detector.

A label records its basis (Rule 4): publisher_path (the publisher put the text under a
language path or language-specific edition), collection (the collection states one language),
detector (function words), und (not enough evidence). Detection never proves authenticity:
expression.authentic is set from publisher evidence only, else "unknown".
"""
from __future__ import annotations

import re
import unicodedata

TAGS = {"fr": "fr-Latn", "nl": "nl-Latn", "de": "de-Latn", "it": "it-Latn", "rm": "rm-Latn",
        "en": "en-Latn", "und": "und"}
BASES = ("publisher_path", "collection", "detector", "und")
_BCP47 = re.compile(r"\A(und|[a-z]{2,3})(-[A-Z][a-z]{3})?(-([A-Z]{2}|[0-9]{3}))?\Z")

# Function words only (articles, prepositions, conjunctions, pronouns, auxiliaries); no
# legal vocabulary, so the detector does not learn the domain of one collection.
WORDS = {
    "fr": "de le la les des du un une et est sont dans par pour sur au aux qui que ne pas ou ces "
          "cette son sa ses leur leurs il elle ils avec lui été être sera peut doit lorsque l d qu n s "
          "abrogé abrogée abrogés".split(),
    "nl": "de het een en van in is zijn op te voor met door die dat niet of aan bij als worden "
          "wordt deze dit ook naar om tot hun zij hij uit werd kan moet wanneer "
          "opgeheven".split(),
    "de": "der die das den dem des ein eine einer und ist sind im in von zu mit auf für nicht "
          "oder durch werden wird sich nach bei aus dieser diese kann muss wenn sie er darf "
          "kein keine aufgehoben".split(),
    "it": "il lo la gli le di del della dei delle un una e è sono nel nella per con da che non "
          "o al alla dal dalla questo questa può deve quando essere viene dell nell all dall "
          "sull degli negli ai abrogato abrogata".split(),
    "rm": "il la ils las da dal dals e è en per cun che betg u ina in sco tras ha han vegn "
          "vegnan quai quella pon sto cura esser ed dad sin ses lur dals vegnir "
          "abolì abolida".split(),
    "en": "the of and to in is are by for on with that this be shall or not as an any which "
          "from may must when".split(),
}
_SETS = {k: set(v) for k, v in WORDS.items()}
_TOK = re.compile(r"[^\W\d_]+", re.UNICODE)
MIN_HITS = 2.5      # weighted hits below this: und
MIN_MARGIN = 1.5    # best score must exceed the runner-up by this factor


def valid_tag(t) -> bool:
    """Whole-string match only: a trailing newline, other control or format characters,
    or surrounding spaces make the tag invalid (it is never stripped before keying)."""
    if not isinstance(t, str) or not t:
        return False
    if any(unicodedata.category(c)[0] in "CZ" for c in t):
        return False
    return _BCP47.fullmatch(t) is not None


def detector_view(text: str) -> str:
    """NFC, lower-case copy used for scoring only; the stored text and its offsets are
    never changed."""
    return unicodedata.normalize("NFC", text or "").lower()


def tag(lang: str) -> str:
    return TAGS[lang]


# Letters that occur in one language's orthography only (within the candidates).
MARKS = {"de": "äöüß", "fr": "çêûœ", "nl": "ĳ", "it": "", "rm": "", "en": ""}


def scores(text: str, langs=None) -> dict:
    """Weighted function-word hits: a word shared by n candidate languages counts 1/n.
    Orthographic marks add 0.5 per occurrence, capped at 3."""
    cand = list(langs or _SETS)
    view = detector_view(text)
    toks = _TOK.findall(view)
    out = {k: 0.0 for k in cand}
    for t in toks:
        hit = [k for k in cand if t in _SETS[k]]
        for k in hit:
            out[k] += 1.0 / len(hit)
    for k in cand:
        m = sum(view.count(c) for c in MARKS.get(k, ""))
        out[k] += min(3.0, 0.5 * m)
    return {k: round(v, 3) for k, v in out.items()}


def detect(text: str, langs=None) -> tuple[str, float]:
    """(lang, confidence) or ("und", 0.0); langs restricts the candidates."""
    sc = scores(text, langs)
    if not sc:
        return "und", 0.0
    ranked = sorted(sc.items(), key=lambda kv: -kv[1])
    best, b = ranked[0]
    second = ranked[1][1] if len(ranked) > 1 else 0
    if b < MIN_HITS or b < MIN_MARGIN * second:
        return "und", 0.0
    return best, round(b / (b + second), 3)


def label(text: str, langs, publisher: str | None = None, collection: str | None = None) -> dict:
    """One language label with its basis. Publisher evidence outranks the detector; the
    detector result is kept beside it (agree flag) so a mismatch can be reviewed."""
    det, conf = detect(text, langs)
    for basis, lg in (("publisher_path", publisher), ("collection", collection)):
        if lg:
            return dict(lang=lg, tag=tag(lg), basis=basis, detector=det, agree=det in (lg, "und"))
    if det == "und":
        return dict(lang="und", tag="und", basis="und", detector=det, agree=True)
    return dict(lang=det, tag=tag(det), basis="detector", detector=det, confidence=conf, agree=True)


def effective(text: str, expression_lang: str, langs) -> str:
    """Node language under Rule 4: inherit the expression's language unless the node's own
    text is confidently another language (then it is an override, node.lang)."""
    d, conf = detect(text, langs)
    if d != "und" and d != expression_lang and conf >= OVERRIDE_CONF:
        return d
    return expression_lang


OVERRIDE_CONF = 0.8


def lean(text: str, langs=None) -> str:
    """Weak language call used only to tell an article from its translation printed next to
    it under the same number: the best score must be at least 1 and strictly above the
    runner-up; otherwise "und". Never used as a node language."""
    sc = scores(text, langs)
    if not sc:
        return "und"
    ranked = sorted(sc.items(), key=lambda kv: -kv[1])
    if ranked[0][1] < 1 or (len(ranked) > 1 and ranked[0][1] <= ranked[1][1]):
        return "und"
    return ranked[0][0]
