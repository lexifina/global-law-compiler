"""Shared manifest fixture for the store (step 1), against the draft interface: a missing or
mismatched snapshot, a non-successor and a revoked roll-back are refused; the clean successor passes."""
import hashlib, json
from glcv.storecheck import check_release, check_rollback

def snap(rows):
    b = "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows).encode()
    return hashlib.sha256(b).hexdigest(), b

R1 = [{"provision_key": "p:fx-0001", "expression": "e1"}, {"provision_key": "p:fx-0002", "expression": "e1"}]
R2 = R1 + [{"provision_key": "p:fx-0003", "expression": "e1"}]
(H1, B1), (H2, B2) = snap(R1), snap(R2)
OBJ = {H1: B1, H2: B2}

def man(h, rows, **kw):
    d = {"identity": {"contract_version": "c1", "resolver_version": "r1", "registry_snapshot": h,
                      "registry_rows": rows, "hash_encoding": "sha256-hex"}}
    d["identity"].update(kw)
    return d

CUR = man(H1, 2)

def test_clean_successor_accepted():
    assert check_release(man(H2, 3), OBJ, CUR) == []
    assert check_release(CUR, OBJ, None) == []

def test_missing_field():
    m = man(H2, 3); del m["identity"]["hash_encoding"]
    assert check_release(m, OBJ, CUR)

def test_missing_snapshot():
    assert "registry snapshot object missing" in check_release(man("0" * 64, 3), OBJ, CUR)

def test_mismatched_snapshot():
    assert "registry snapshot does not match its hash" in check_release(man(H2, 3), {H1: B1, H2: B1}, CUR)

def test_row_count_mismatch():
    assert check_release(man(H2, 4), OBJ, CUR)

def test_non_successor():
    h3, b3 = snap([R1[1], R1[0]] + R2[2:])          # reordered
    h4, b4 = snap(R1[:1])                           # truncated
    h5, b5 = snap([dict(R1[0], expression="e2")] + R2[1:])   # rewritten row
    for h, b, n in ((h3, b3, 3), (h4, b4, 1), (h5, b5, 3)):
        assert "registry snapshot is not a successor of the current release" in check_release(
            man(h, n), dict(OBJ, **{h: b}), CUR)

def test_revoked_rollback_denied():
    rel = {"a": {"sealed_at": "2026-12-15T10:00Z", "keys": ["p:fx-0001", "p:fx-0009"]},
           "b": {"sealed_at": "2026-12-15T12:00Z", "keys": ["p:fx-0001"]}}
    assert check_rollback("b", rel, []) == []
    assert check_rollback("a", rel, [{"release": "a", "at": "2026-12-15T13:00Z"}])
    assert check_rollback("a", rel, [{"key": "p:fx-0009", "at": "2026-12-15T11:00Z"}])
    assert check_rollback("b", rel, [{"key": "p:fx-0009", "at": "2026-12-15T11:00Z"}]) == []
    assert check_rollback("zz", rel, [])
