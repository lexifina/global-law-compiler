"""Distinct source hashes need distinct derivation edges even after normalization."""
import unicodedata

import pytest


@pytest.mark.parametrize("jur,word", [("CH", "über"), ("BE", "décret")])
@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.xfail(reason="FLAG-10225", raises=AssertionError, strict=False)
def test_normalized_derivations(jur, word, reverse):
    pytest.importorskip("compiler.frontends.multilang")
    from compiler.frontends.multilang import adapter, idkeys

    out = {}
    forms = ["NFC", "NFD"]
    for i, form in enumerate(reversed(forms) if reverse else forms):
        raw = unicodedata.normalize(form, f"# Art. 1\n\n{word}\n").encode()
        act = str(100 + i)
        filename = "art-1.md" if jur == "CH" else "texte.md"
        adapter.emit(out, jur, f"{act}/{filename}", raw, idkeys, "r", act)
    if not (len(out["source"]) == len(out["tree"]) == 2):
        pytest.fail('fixture control failed')
    if not (len({r["text"] for r in out["rendition"]}) == 1):
        pytest.fail('fixture control failed')
    expected = {(r["source_sha256"], r["acquisition_id"]) for r in out["acquisition"]}
    assert expected <= {(r["source_sha256"], r["acquisition"]) for r in out["text"]}
