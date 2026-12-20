"""Chained-registry fixture for the store/identity binding (draft semantics of glc-core-id):
an altered prefix with an internally intact chain is refused; None or an exception from the
successor callable is a refusal, never a pass; registry_head is the last row hash, not the blob sha256."""
import hashlib
from glcv.storecheck import check_release, chain_successor, chain_head, chain_ok, make_chain

B = [{"provision_key": "p:fx-%04d" % i, "expression": "e1"} for i in range(1, 5)]
PREV = make_chain(B[:2]); NEXT = make_chain(B[:3])
FORK = make_chain([dict(B[0], expression="e9")] + B[1:3])   # altered prefix, chain re-hashed, intact
sha = lambda b: hashlib.sha256(b).hexdigest()
OBJ = {sha(x): x for x in (PREV, NEXT, FORK)}

def man(blob, **kw):
    d = {"identity": {"contract_version": "identity/1", "resolver_version": "resolver/1",
         "registry_snapshot": sha(blob), "registry_rows": blob.count(b"\n"), "hash_encoding": "glc-hash/1",
         "unicode_version": "15.0.0", "registry_head": chain_head(blob)}}
    d["identity"].update(kw); return d

CUR = man(PREV)

def test_chains_valid():
    assert chain_ok(PREV) and chain_ok(NEXT) and chain_ok(FORK)

def test_successor_semantics():
    assert chain_successor(PREV, NEXT)
    assert chain_successor(PREV, PREV)            # equal blob: zero new rows
    assert chain_successor(b"", NEXT)             # empty precedes any valid registry
    assert not chain_successor(NEXT, PREV)        # truncation
    assert not chain_successor(PREV, FORK)        # forked prefix, intact chain
    assert not chain_successor(PREV, NEXT.replace(b"e1", b"e2", 1))   # broken chain
    assert chain_successor(b"x", NEXT) is False   # malformed input: False, no raise

def test_release_with_chain_successor():
    assert check_release(man(NEXT), OBJ, CUR, successor=chain_successor) == []

def test_forked_prefix_refused():
    r = check_release(man(FORK), OBJ, CUR, successor=chain_successor)
    assert any("not a successor" in x for x in r)

def test_head_is_not_blob_sha():
    assert chain_head(NEXT) != sha(NEXT)
    r = check_release(man(NEXT, registry_head=sha(NEXT)), OBJ, CUR, successor=chain_successor)
    assert any("registry_head" in x for x in r)

def test_none_from_callable_is_refusal():
    r = check_release(man(NEXT), OBJ, CUR, successor=lambda a, b: None)
    assert any("not a successor" in x for x in r)

def test_raise_from_callable_is_refusal():
    def boom(a, b): raise ValueError("mismatch")
    r = check_release(man(NEXT), OBJ, CUR, successor=boom)
    assert any("not a successor" in x for x in r)
