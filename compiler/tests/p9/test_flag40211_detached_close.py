"""FLAG-40211: a closing quotation mark printed alone on its own line keeps the quoted
article inside the quotation; the act's own next article stays the host."""
from compiler.frontends.multilang import labels

FINAL = {"fr": "Le présent arrêté entre en vigueur demain.",
         "nl": "Dit besluit treedt morgen in werking.",
         "de": "Dieser Erlass tritt morgen in Kraft."}
AMEND = {"fr": "Dans l'article 19 du même arrêté, supprimer le mot X.",
         "nl": "In artikel 19 van hetzelfde besluit wordt X geschrapt."}


def seg(text, lang):
    return [(r["key"], r["scope"], r["suffix"]) for r in labels.segment(text, lang)]


def test_detached_closer_final_and_amend():
    for table in (FINAL, AMEND):
        for lang, sentence in table.items():
            for end in (" »\nArt. 2. Y.", "\n»\nArt. 2. Y.", "\n».\nArt. 2. Y."):
                text = f"Art. 1. X : « Art. 12.\nArt. 2. {sentence}{end}"
                assert seg(text, lang) == [("1", [], 0), ("2", ["art:1", "quote:_1"], 0),
                                           ("2", [], 0)], (lang, end)


def test_no_closer_keeps_host():
    for lang, sentence in FINAL.items():
        assert seg(f"Art. 1. X : « Art. 12.\nArt. 2. {sentence}", lang) == [("1", [], 0), ("2", [], 0)]


def test_closer_after_unrelated_line_not_taken():
    # the closer is two lines after the act's next article: not a detached closer
    text = "Art. 1. X : « Art. 12.\nArt. 2. Le présent arrêté entre en vigueur demain.\nTexte.\n»\nArt. 3. Y."
    keys = [k for k, _, _ in seg(text, "fr")]
    assert keys[:2] == ["1", "2"]
