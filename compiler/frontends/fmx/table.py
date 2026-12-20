"""Lookup table: Formex 4 element name -> what the adapter does with it.
Actions: ("node", kind) makes a node; "transparent" makes none and passes its children to the parent;
"inline" makes none (its bytes and words belong to the nearest node); "label" makes none (the designation of
the enclosing node). An element not listed becomes an `unparsed` node with a reason (an unmapped feature).
Context rules (a TITLE inside a table, a TI inside an article title, ...) are in adapter.kind_of."""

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

# roots of a file: a consolidated act, an act, a separate annex, a general document
ROOTS = {"CONS.ACT", "ACT", "ANNEX", "GENERAL", "PUBLICATION", "DOC"}

NODE = {
    "CONS.ANNEX": "annex", "ANNEX": "annex",
    "DIVISION": "division", "SUBDIV": "division", "GR.SEQ": "division",
    "ARTICLE": "provision", "PARAG": "paragraph", "ALINEA": "subparagraph",
    "ITEM": "point", "DLIST.ITEM": "point",
    "TITLE": "heading", "STI.ART": "heading", "TI.BLK": "heading",
    "PREAMBLE": "preamble",
    "PREAMBLE.INIT": "enacting_words", "PREAMBLE.FINAL": "enacting_words", "GR.CONSID.INIT": "enacting_words",
    "PREAMBLE.GEN": "enacting_words", "FULL.POWER": "enacting_words",
    "CONSID": "recital", "VISA": "recital",
    "SIGNATURE": "signature",
    "QUOT.S": "quote",
    "FORMULA": "formula", "FORMULA.S": "formula",
    "INCL.ELEMENT": "figure",
    "NOTE": "note", "LOC.NOTES": "note",
    "ANNOTATION": "editorial", "GR.ANNOTATION": "editorial",
    "TBL": "table", "ROW": "row", "CELL": "cell",
    # publisher furniture: bibliographic data, the modifying-acts list, production data, printed contents
    "INFO.CONSLEG": "furniture", "INFO.PROD": "furniture", "BIB.INSTANCE": "furniture", "FAM.COMP": "furniture",
    "TOC": "furniture", "BIB.DOC": "furniture", "PUBLICATION.REF": "furniture", "PDF": "furniture",
    "PAPER": "furniture", "FMX": "furniture", "OJ": "furniture", "BIB.INSTANCE.CONS": "furniture",
}

# words added by the publisher, not enacted
EDITORIAL = {"ANNOTATION", "GR.ANNOTATION"}

TRANSPARENT = {"CONS.DOC", "ENACTING.TERMS", "GR.VISA", "GR.CONSID", "CONTENTS", "LIST", "DLIST", "CORPUS", "BLK",
               "GR.TBL", "GR.NOTES", "NP", "FINAL", "TI.ART.WRAP"}

INLINE = {"P", "TXT", "HT", "FT", "IE", "QUOT.START", "QUOT.END", "DATE", "ADDR", "ADDR.S", "ANONYMOUS", "LV",
          "TERM", "DEFINITION", "REF.DOC.OJ", "REF.DOC", "LINK", "TXT.ROW", "TXT.COL", "NO.DOC.C", "CAPTION",
          "IMG.CNT", "TI", "STI", "SIGNATORY", "PL.DATE", "PLENIPOTENTIARY", "FULL.POWER.INIT", "FULL.POWER.FINAL",
          "REF.NOTE", "NOTE.REF", "ITEM.CONT", "ITEM.REF", "NO.ITEM", "TOC.BLK", "TOC.HD", "TOC.HD.CONT",
          "TOC.HD.REF", "TOC.ITEM", "PAGE.FIRST", "PAGE.LAST", "PAGE.SEQ", "PAGE.TOTAL", "COLL", "NO.OJ", "YEAR",
          "DATE.PUB", "LG.OJ", "LG.DOC", "NO.CELEX", "NO.CURRENT", "NO.DOC", "COM", "EEA", "MOD.ACT", "GR.MOD.ACT",
          "CORRIG", "GR.CORRIG", "TOME.SE", "CHAP.SE", "SPEC.ED", "LG.PUB", "VOLUME.REF", "NO.SEQ", "BIB.DATA",
          "DOCUMENT.REF", "DOCUMENT.REF.CONS", "INCLUSIONS", "PAGE.CONTENTS", "PAGE.SUMMARY", "AGE.OJ", "BIB.OJ",
          "BIB.VOLUME", "DOI.OJ", "DURAB", "FIN.ID", "FMT.VALUE", "ITEM.PUB", "ITEM.VOLUME", "LEGAL.VALUE",
          "NO.CAT", "NO.ELI", "NO.ISSN", "NO.ISSN.ELECTRONIC", "NO.ISSN.PRINT", "PRINTER", "PROD.ID", "REF.PHYS",
          "SECTION", "SUBSECTION", "VOLUME", "VOLUME.ID", "VOLUME.PAPER", "DOC.MAIN.PUB", "DOC.SUB.PUB",
          # inside formulas (opaque nodes; listed so a stray one inside text stays words)
          "EXPR", "DEGREE", "ROOT", "IND", "EXPONENT", "OP.CMP", "OP.MATH", "FRACTION", "DIVIDEND", "DIVISOR",
          "INTEGRAL", "SUM", "OVER", "UNDER", "OVERLINE", "SUP", "SUB", "PRODUCT"}

# designations: of an article (TI.ART), a paragraph (NO.PARAG), a point (NO.P), a group (NO.GR.SEQ),
# a defined-term entry (PREFIX)
LABEL = {"TI.ART", "NO.PARAG", "NO.P", "NO.GR.SEQ", "PREFIX"}

# block elements: a line break goes before them in the text
BLOCK = {"P", "TXT", "NP", "TI", "STI", "TITLE", "ROW", "CELL", "ITEM", "LIST", "ALINEA", "PARAG", "ARTICLE",
         "NOTE", "GR.SEQ", "DIVISION", "CONSID", "VISA", "TI.ART", "STI.ART", "NO.PARAG", "SIGNATORY", "PL.DATE"}

assert not (set(NODE) & TRANSPARENT) and not (set(NODE) & INLINE) and not (TRANSPARENT & INLINE)
