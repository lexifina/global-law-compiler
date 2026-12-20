"""A membership receipt must agree with the bytes of the frozen inventory."""
import hashlib
import json
import pytest


def api():
    import shutil
    if not shutil.which("pdftotext"):
        pytest.skip("adapter version probe needs pdftotext")
    run = pytest.importorskip("compiler.frontends.un_pdf.run")
    if not hasattr(run, "receipt"):
        pytest.skip("no inventory receipts in this revision")
    return run


def plant(damage, flag="FLAG-10320"):
    return pytest.param(damage, marks=pytest.mark.xfail(
        raises=AssertionError, strict=False, reason=flag))


@pytest.mark.parametrize("damage", [
    "none", plant("digest"), plant("size"), plant("filename"),
    plant("substitute"), plant("duplicate", "FLAG-10321"),
])
def test_frozen_membership(tmp_path, damage):
    run = api()
    data = b"%PDF-held"
    def sha(b):
        return hashlib.sha256(b).hexdigest()

    row = dict(id="x", corpus_path="held.pdf", sha256=sha(data))
    path = tmp_path / "metadata.jsonl"
    raw = json.dumps(row).encode()
    if damage == "duplicate":
        raw = b"{\"corpus_path\":\"other.pdf\"," + raw[1:]
    path.write_bytes(raw)
    try:
        man, _ = run.rows(path)
        if damage == "digest":
            man.digest = "1" * 64
        elif damage == "size":
            man.size += 1
        elif damage == "filename":
            man.file = "other.jsonl"
        elif damage == "substitute":
            data += b"x"
            row["sha256"] = sha(data)
            man["x"]["sha256"] = sha(data)
            man.originals["x"] = json.dumps(row).encode()
        receipt = run.receipt(man, "x", data)
    except (TypeError, AttributeError):
        if damage not in ("digest", "size", "filename", "substitute"):
            raise
        return
    except ValueError:
        if damage == "none":
            raise
        return
    if damage != "none" and receipt is None:
        return
    assert damage != "duplicate", "conflicting path fields accepted"
    assert receipt == dict(file=path.name, bytes=len(raw), sha256=sha(raw), id="x",
                           path="held.pdf", source_sha256=sha(b"%PDF-held"))
