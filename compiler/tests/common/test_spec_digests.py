import hashlib
import importlib
import os
import random

import pytest
from compiler.frontends.common import spec_digests as S


def _tree(tmp_path, files):
    root = tmp_path / "repo"
    core = root / "schema" / "core"
    core.mkdir(parents=True)
    for name, body in files.items():
        (core / name).write_bytes(body)
    return str(root)


def _ref_files(paths):  # the rule as written in seven families
    h = hashlib.sha256()
    for p in paths:
        with open(p, "rb") as fh:
            h.update(os.path.basename(p).encode() + b"\0" + fh.read() + b"\0")
    return h.hexdigest()


def test_sha_matches_ids_canon():
    canon = importlib.import_module("compiler.ids.canon")
    for b in (b"", b"abc", "č§".encode()):
        assert S.sha256_hex(b) == canon.sha256_hex(b) == hashlib.sha256(b).hexdigest()


def test_files_digest_order_and_names(tmp_path):
    a, b = tmp_path / "a.txt", tmp_path / "b.txt"
    a.write_bytes(b"x"); b.write_bytes(b"y")
    assert S.files_digest([str(a), str(b)]) == _ref_files([str(a), str(b)])
    assert S.files_digest([str(a), str(b)]) != S.files_digest([str(b), str(a)])


def test_schema_absent(tmp_path):
    assert S.schema_digest(str(tmp_path / "none")) == hashlib.sha256(b"schema:absent").hexdigest()


def test_schema_present(tmp_path):
    root = _tree(tmp_path, {"t2.sql": b"two", "t1.sql": b"one"})
    core = os.path.join(root, "schema", "core")
    want = _ref_files(sorted(os.path.join(core, f) for f in os.listdir(core)))
    assert S.schema_digest(root) == want


def test_rules_variants(tmp_path):
    f = tmp_path / "split.py"; f.write_bytes(b"rule")
    sha = lambda b: hashlib.sha256(b).hexdigest()
    assert S.rules_digest("pub-1") == sha(b"pub-1")
    assert S.rules_digest("pl-1", rules_text="g") == sha(b"pl-1\0g")
    assert S.rules_digest("", rules_files=[str(f)]) == _ref_files([str(f)])
    assert S.rules_digest("gz-1", rules_files=[str(f)]) == sha(b"gz-1\0" + _ref_files([str(f)]).encode())


def test_labels_exactly_one(tmp_path):
    with pytest.raises(ValueError):
        S.build_spec_digests(str(tmp_path), "impl")


@pytest.mark.parametrize("mod,call", [
    ("compiler.frontends.pl_prov.idkeys", lambda m, r: (
        m.build_spec_digests("impl", "pl-1", "g", "L"),
        S.build_spec_digests(r, "impl", parser="pl-1", rules_text="g", label_spec="L"))),
    ("compiler.frontends.publisher.idkeys", lambda m, r: (
        m.build_spec_digests("impl", "pub-1", "L"),
        S.build_spec_digests(r, "impl", parser="pub-1", label_spec="L"))),
    ("compiler.frontends.multilang.idkeys", lambda m, r: (
        m.build_spec_digests("impl"),
        S.build_spec_digests(r, "impl",
                             rules_files=[os.path.join(m._HERE, f) for f in m.RULES],
                             label_files=[os.path.join(m._HERE, f) for f in m.LABELS]))),
])
def test_equal_to_family_copy(mod, call):
    """Same inputs, the family's own function against the shared one, at this commit."""
    try:
        m = importlib.import_module(mod)
    except Exception as e:  # family module needs its pinned ids copy
        pytest.skip("cannot import %s: %s" % (mod, e))
    theirs, ours = call(m, m._ROOT)
    assert theirs == ours


def test_list_hash_matches_b1_copy():
    xs = ["b/2.txt", "a/1.txt", "č/3"]
    ref = hashlib.sha256("".join(p + "\n" for p in xs).encode()).hexdigest()
    assert S.list_hash(xs) == ref
    try:
        m = importlib.import_module("compiler.frontends.ee_git.b1")
    except Exception as e:
        pytest.skip(str(e))
    assert m.list_hash(xs) == S.list_hash(xs)


def test_draw_rule():
    pop = ["%05d" % i for i in range(5000)]
    got = S.draw(pop, "glc-p2-ee/B1/1", 2000)
    assert got == sorted(random.Random("glc-p2-ee/B1/1").sample(pop, 2000))
    assert S.draw(pop[:10], 7, 2000) == pop[:10]
