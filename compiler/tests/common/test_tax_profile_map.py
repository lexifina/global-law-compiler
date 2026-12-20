import hashlib

from compiler.frontends.common.tax_profile_map import EMPTY_SHA256, load, match, match_any


def _tsv(tmp_path, rows):
    p = tmp_path / "tax_sha.tsv"
    p.write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")
    return str(p)


def test_empty_hash_never_loaded(tmp_path):
    good = hashlib.sha256(b"Art. 1").hexdigest()
    t = load(_tsv(tmp_path, [[EMPTY_SHA256, "DE", "de/git_germany_sgb7.json", "de/x.md"],
                             [good, "EE", "ee/a.json", "ee/a.md"], ["short"]]))
    assert EMPTY_SHA256 not in t and t == {good: "ee/a.json"}


def test_empty_bytes_never_match(tmp_path):
    t = {EMPTY_SHA256: "de/git_germany_sgb7.json"}   # even a map built without the guard
    assert match(b"", t) is None and match(None, t) is None
    assert match_any({"a.html": b"", "b.html": b""}, t) is None


def test_real_bytes_match(tmp_path):
    t = load(_tsv(tmp_path, [[hashlib.sha256(b"x").hexdigest(), "BR", "br/l.json", "br/l.md"]]))
    assert match(b"x", t) == "br/l.json"
    assert match_any({"z": b"x", "a": b""}, t) == "br/l.json"


def test_missing_file(tmp_path):
    assert load(str(tmp_path / "none.tsv")) == {}
