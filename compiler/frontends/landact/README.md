# Family adapter: landing per act (F2B)

Builds one canonical tree per held act file in collections whose landing
format is one Markdown file per act (frontmatter or key list, then body).

Keys come from the identity core (compiler/ids) through `idkeys.py`; `GLC_LANDACT_KEYS=ref`
uses the reference keys of compiler/tests/glcv instead. The build command is in the docstring of `run.py`.

## Line readings per unit (index META.json "line_shim")
Four units' indexes were built with a per-unit line reading (s:br-pe, s:br-es, s:br-am: pt_md; s:au-saadd:
en_dash). The adapter reads those files the same way (shims.py, active only for the duration of one file's
emit, then restored) so that its provisions reconcile with the index rows. The scope records the reading per
unit (UNITS.json "line_shim"); the tree digest records it as "line_reading". Other units are unchanged.
