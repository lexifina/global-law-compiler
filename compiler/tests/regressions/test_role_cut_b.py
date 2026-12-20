"""An intact one-byte code point need not be an intact role label."""
from fixtures.synth import build
from glcv import checks, court


def test_role_boundaries():
    b = build()
    ix = checks.Index(b)
    assert court.k03_parties(ix)["ok"]
    party = b.rows("party")[0]
    key, a, z = party["role_raw"]
    data = ix.text_bytes(key)
    cuts = []
    for edge in range(a + 1, z):
        if data[edge - 1:edge + 1].isalpha():
            party["role_raw"] = [key, a, edge]
            if court.k03_parties(checks.Index(b))["ok"]:
                cuts.append(edge - a)
    assert cuts == []
