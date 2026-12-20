# Family adapter: landing per act (F2B)

Builds one canonical tree per held act file in collections whose landing
format is one Markdown file per act (frontmatter or key list, then body).

Status: WIP. Interfaces coded against the frozen M1 signatures; keys come
from compiler/tests/glcv (as in the UK pilot) until compiler/ids merges.
Swap point: landact/keys_bridge.py.

Pins (dependency commits at start): see status file and PINS below.

## Line readings per unit (index META.json "line_shim")
Four units' indexes were built with a per-unit line reading (s:br-pe, s:br-es, s:br-am: pt_md; s:au-saadd:
en_dash). The adapter reads those files the same way (shims.py, active only for the duration of one file's
emit, then restored) so that its provisions reconcile with the index rows. The scope records the reading per
unit (UNITS.json "line_shim"); the tree digest records it as "line_reading". Other units are unchanged.
