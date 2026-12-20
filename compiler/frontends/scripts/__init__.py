"""Scripts family (glc-f-scripts): designation grammars for collections in non-Latin scripts.
Reusable numeral conversion (numerals), word tables (tables) and per-script grammars (labels).
A grammar reads the printed designation exactly or returns None (unknown); it never guesses."""
from . import numerals, tables, labels  # noqa: F401
