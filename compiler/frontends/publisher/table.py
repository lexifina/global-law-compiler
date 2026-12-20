"""Kinds and content models of the AST design (31 node kinds), copied verbatim from glc-p1-uk e5f24c8
compiler/frontends/clml/table.py so the publisher family checks the same model. Per-format element tables
are in profiles.py."""
KINDS = ("instrument", "division", "provision", "paragraph", "subparagraph", "point", "indent", "heading",
         "preamble", "recital", "enacting_words", "signature", "annex", "table", "row", "cell", "formula", "figure",
         "note", "quote", "editorial", "furniture", "carried", "unparsed",
         "decision", "header", "party", "facts", "reasoning", "operative_part", "opinion")
assert len(KINDS) == 31

MODEL = {}
for k in ("instrument", "division", "annex", "preamble", "quote", "carried", "decision", "header", "facts",
          "reasoning", "operative_part", "opinion"):
    MODEL[k] = "container"
for k in ("provision", "paragraph", "subparagraph", "point", "indent", "recital", "cell"):
    MODEL[k] = "words"
for k in ("heading", "enacting_words", "signature", "note", "editorial", "furniture", "party"):
    MODEL[k] = "leaf"
for k in ("table", "row"):
    MODEL[k] = "table"
for k in ("formula", "figure", "unparsed"):
    MODEL[k] = "opaque"
assert set(MODEL) == set(KINDS)
