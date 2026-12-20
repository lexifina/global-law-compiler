"""Code shared by the XML frontends (candidates; no frontend imports them yet, consumers keep their pinned
copies until these are verified and merged).

xmlspan: byte-span scanner (a copy of clml/scan.py) plus xml_text_of, the XML 1.0 line-end view. The UK
adapter (clml.adapter.build_text) adds on top of text_of its own line-end normalisation and a whole-text NFC
over token joins (FLAG-30105); neither is part of the scanner.
byte_bounds: UTF-8 byte offsets of chosen character boundaries in a final text.
verdicts: per-tree replay and validator verdicts with expected denominators, and per-shard outcome
(attempts, emitted complete trees, held, errors and process exit kept apart).
"""
