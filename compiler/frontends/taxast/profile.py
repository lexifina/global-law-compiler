"""The taxast/1 profile of the core schema: the fixed parts of the mapping both ways."""

BASE_KEYS = ["id", "kind", "parent", "num", "title", "text", "text_sha1", "span",
             "repealed", "in_force_from", "amended_by", "refs"]
TOP_ORDER = ["format", "cc", "act", "title", "lang", "source", "versions", "nodes", "stats"]

# taxast/1 kind -> core kind (schema/core/02_node.txt, 31 kinds). kind_native keeps the upstream word.
KIND_IN = {
    "part": "division", "chapter": "division", "section": "provision",
    "subsection": "paragraph", "item": "point", "sentence": "subparagraph",
    "schedule": "annex", "table": "table", "formula": "formula", "note": "note",
}
# core kind -> taxast/1 kind, for trees we build; a division uses its kind_native when that is a taxast kind.
KIND_OUT = {
    "division": "chapter", "provision": "section", "paragraph": "subsection",
    "subparagraph": "sentence", "point": "item", "indent": "item", "annex": "schedule",
    "table": "table", "formula": "formula", "note": "note", "recital": "note",
    "preamble": "note", "enacting_words": "note", "signature": "note", "editorial": "note",
    "furniture": "note", "quote": "note", "carried": "note", "figure": "note",
    "unparsed": "note", "row": "note", "cell": "note",
}
TAX_KINDS = set(KIND_IN)

ROOT_KIND_NATIVE = "taxast:act"
HEADING_KIND_NATIVE = "taxast:title"
HANDOFF_LIVE = "/data/lint/work/tax_handoff"
LISTING_FIELDS = ["act_address", "lang", "date", "tree_key", "origin", "store_place"]


def tax_kind_out(kind, kind_native):
    if kind_native in TAX_KINDS:
        return kind_native
    return KIND_OUT[kind]
