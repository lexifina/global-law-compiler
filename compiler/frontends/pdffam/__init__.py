"""Family adapter for held collections whose text comes from PDFs or scans (board item glc-f-pdf).

extract.py  PDF bytes -> text (text layer per page, NFC, LF) + page_map + textless pages + recipe
adapter.py  text -> AST rows (source, acquisition, text, rendition, tree, node, notread, ...)
inventory.py  per-unit list of held PDFs (reads only named corpus folders; sealed folders skipped)
run.py      shards of up to 2,000 files -> bundles + stats.jsonl
"""
ADAPTER_VERSION = "0.1.17"
