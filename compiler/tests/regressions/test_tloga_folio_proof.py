"""Optional verifier evidence check. Bind claims to the specific event, not just a floor."""
import json
import os
from pathlib import Path

import pytest


def test_spokane_evidence():
    root = os.getenv('TLOGA_B5230A88_RECEIPT')
    if not root:
        pytest.skip('requires extracted b5230a88 receipt and proof')
    path = Path(root)
    receipt = json.loads((path / 'glc-f-land-prov.json').read_text())
    assert receipt['commit'] == 'b5230a880547508e49bd1c8ccd52333295d0b3b3'
    proof = json.loads((path / 'proof.json').read_text())
    assert any(e[2] == 3429 and e[4] == '74 STAT. 919' for e in proof['802'])
    claim = receipt['checks']['B1.3']['evidence']
    if 'i1872 m2 @3295' in claim:
        assert any(m == 2 and key.startswith('n:fd510d958') and start == 3295
                   and lo <= start < hi and sha.startswith('b8159b6ce9')
                   for m, key, start, kind, token, sha, lo, hi in proof.get('1872', []))
