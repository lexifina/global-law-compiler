"""Held BE a66cdd69 twins: test real bytes through the public emitter."""
import hashlib
import os
from pathlib import Path

import pytest


def edge(flag, digest, path, at, marker):
    return pytest.param(digest, path, at, marker, id=f"{flag}-{at}")


@pytest.mark.parametrize("digest,path,at,marker", [
    edge(10326, "a510b7daff1ca229ea13b85203b537e77edb56ceb97a391f1993f7a0c5a449a7",
         "interieur/2002/2002000466", 3397, "Annexe MINISTERIUM"),
    edge(10315, "a510b7daff1ca229ea13b85203b537e77edb56ceb97a391f1993f7a0c5a449a7",
         "interieur/2002/2002000466", 3296, "Donné à Bruxelles"),
    edge(10316, "fece6ce5789cd1c03ecf0bba8724e5027135382ca8ff62efaaa95af2a2c1e249",
         "autorite-flamande/2009/2009202233", 1028, "### Enig."),
    edge(10316, "2e0841d244c0b7d5ea8a9f94c092977c1529f3eaa2fb97fe4d1a07c83affb7f9",
         "autorite-flamande/2014/2014201886", 1511, "### Enig."),
    edge(10317, "4cbea674b9d0edff234332a9717bb6545e71301581a5268af821e3df8af89e45",
         "chancellerie-premier-ministre/2023/2023045155", 46335, "4 SEPTEMBRE 2023"),
])
def test_twin_boundary(digest, path, at, marker):
    sample = os.getenv("P9_BE_A66")
    if not sample:
        pytest.skip("set P9_BE_A66 to be/trees or be/rerun/trees")
    root = Path(sample).absolute() / "blobs"
    for folder in [*reversed(root.parents), root]:
        if folder.name == ".." or folder.is_symlink() or (folder / "SEALED.md").exists():
            pytest.skip("requires direct unsealed trees")
    blob = root / digest
    if blob.is_symlink():
        pytest.fail("indirect blob")
    raw = blob.read_bytes()
    adapter = pytest.importorskip("compiler.frontends.multilang.adapter")
    keys = pytest.importorskip("glcv.keys")
    text = adapter.as_text(raw)
    if hashlib.sha256(raw).hexdigest() != digest or not text.startswith(marker.encode(), at):
        pytest.fail("wrong source or layer")
    out = {}
    act = "arrete/" + path
    adapter.emit(out, "BE", act + "/text.md", raw, keys, "test", act)
    spans = [(a, b) for n in out["node"] if n["kind"] == "provision"
             for _, a, b, *_ in n["segments"]]
    if marker.startswith("Annexe"):
        owners = {n["kind"] for n in out["node"] for _, a, b, *_ in n["segments"] if a <= at < b}
        assert "annex" in owners and "signature" not in owners, owners
    elif marker.startswith("###"):
        body = text.index(b"De ", at)
        assert any(at <= a <= body < b for a, b in spans), spans
    else:
        assert spans and not any(a < at < b for a, b in spans), spans
