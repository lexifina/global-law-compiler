"""Closed lists and field rules of the core schema (AST design tab, tables 1-31).

Taken from schema/core/*.txt and the AST design.
"""
CONTAINER = {"instrument", "division", "annex", "preamble", "quote", "carried",
             "decision", "header", "facts", "reasoning", "operative_part", "opinion"}
CONTAINER_WORDS = {"provision", "paragraph", "subparagraph", "point", "indent", "recital", "cell"}
LEAF = {"heading", "enacting_words", "signature", "note", "editorial", "furniture", "party"}
TABLE_LIKE = {"table", "row"}
OPAQUE = {"formula", "figure", "unparsed"}
KINDS = CONTAINER | CONTAINER_WORDS | LEAF | TABLE_LIKE | OPAQUE
assert len(KINDS) == 31
ROOT_KINDS = {"instrument", "decision"}
DECISION_KINDS = {"decision", "header", "party", "facts", "reasoning", "operative_part", "opinion"}

ENUMS = {
    "node.ord_source": {"contents_list", "label_ordering", "file_order"},
    "node.label_source": {"text", "file_name", "publisher_markup", "counted"},
    "node.basis": {"publisher_markup", "file_layout", "rule", "reader_confirmed", "reader_made"},
    "node.state_printed": {"text", "repealed_marker", "reserved", "omitted_by_publisher",
                           "not_yet_in_force_marker", "spent"},
    "node.quality": {"ok", "print_derived", "ocr_suspect", "parse_partial", "span_only",
                     "unread", "incomplete_source", "table_flattened"},
    "segment.role": {None, "lead_in", "between", "closing"},
    "source.replacement_kind": {None, "anonymisation", "correction", "format"},
    "text.method": {"as_received", "text_layer", "page_reading", "markup_stripped"},
    "text.offset_unit": {"utf8-bytes"},
    "tree.origin": {"built", "imported"},
    "acquisition.robots_state": {"allowed", "bulk_release", "not_recorded"},
    "acquisition.authority": {"official", "official_copy", "third_party"},
    "decision.decision_type": {"judgment", "order", "advisory_opinion",
                               "advocate_general_opinion", "other"},
    "decision.held_form": {"full_text", "summary", "metadata_only"},
    "party.role": {None, "applicant", "respondent", "appellant", "claimant", "defendant",
                   "state", "intervener", "other"},
    "opinion.opinion_type": {"majority", "plurality", "concurrence", "dissent", "partial_dissent",
                             "per_curiam", "lead", "individual", "unspecified"},
    "reference.role": {"citation", "legal_basis", "definition_by_reference"},
    "reference.temporal_mode": {"ambulatory", "static", "unstated"},
    "reference.resolution": {"resolved", "self", "withdrawn", "not_found", "not_held",
                             "resolved_to_gap", "ambiguous", "out_of_scope"},
    "reference.successor_kind": {"moved_to", "replaced_by", "repealed_without_successor"},
    "reference.basis": {"rule", "publisher_markup", "reader_confirmed"},
    "notread.reason": {"no_text_layer", "ocr_low_confidence", "layout_unrecognised",
                       "language_unsupported", "table_or_image", "too_large", "content_not_held"},
}
# Resolutions that count as "resolved or explained" (check 5). not_found is a possible
# fault and must carry an explanation; ambiguous must carry candidates or a note.
EXPLAINED = {"resolved", "self", "withdrawn", "not_held", "resolved_to_gap", "out_of_scope"}

REQUIRED = {
    "source": ["source_sha256", "bytes"],
    "text": ["text_sha256", "acquisition", "source_sha256", "extractor", "offset_unit", "method"],
    "acquisition": ["acquisition_id", "source_sha256", "media_type", "holding", "path",
                    "robots_state", "licence", "authority"],
    "tree": ["tree_id", "rendition", "build_spec", "root_key", "origin", "first_run"],
    "node": ["tree_id", "node_key", "content_key", "subtree_key", "ord", "ord_source", "kind",
             "segments", "basis", "state_printed", "quality"],
    "decision": ["decision_id", "court_id", "decision_type", "held_form", "tree_id"],
    "party": ["node", "name_span"],
    "opinion": ["node", "opinion_type"],
    "reference": ["from_key", "span", "role", "temporal_mode", "resolution"],
    "notread": ["document", "reason"],
    "stated_count": ["tree_id", "kind", "count", "basis"],
}
# Fields with a closed list, checked when present (table.field -> ENUMS key)
ENUM_FIELDS = {(k.split(".")[0], k.split(".")[1]): k for k in ENUMS if not k.startswith("segment.")}
UNKNOWN_LICENCE = {"", "unknown", "not_recorded", None}
# Table 31: holdings whose records state the retrieval as a calendar day only. A row of these holdings
# may give retrieved_on (YYYY-MM-DD) with retrieved_precision "day" in place of retrieved_at. Closed list:
# in every other holding a row with no commit and no release needs a retrieval time (UTC).
DAY_PRECISION_HOLDINGS = frozenset({"/data/lint/intl/corpora/un-treaties"})
