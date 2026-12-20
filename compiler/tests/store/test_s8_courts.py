"""S8 for court decisions: a withdrawn source wins over every reader, promotion and roll-back,
the tombstone is minimal and permanent, and the court rows hold decision relations only."""
import json

import pytest

from compiler.store import canonical_json, build_key, Withdrawn
from helpers import make_manifest, tombstone, SCHEMA, ADAPTER

DATA = {'d1': b'DECIDE :\n\nArticle 1er : rejet.', 'd2': b'DECIDE :\n\nArticle 1er : annulation.'}


def _emit(tmp_path, monkeypatch):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out, m = {}, ident.Minter()
    for key, data in DATA.items():
        row = dict(decision_id=key, fetched_at='2026-12-14T00:00:00Z', upstream_license='Licence Ouverte 2.0')
        adapter.emit(out, 'fr-ce', row, '%s.txt' % key, data, m, 'r')
    return out


def _court_unit(store, out):
    tables = {name: b''.join(canonical_json(r) + b'\n' for r in rows)
              for name, rows in sorted(out.items()) if not name.startswith('_')}
    sources = sorted(r['source_sha256'] for r in out['source'])
    snapshot = sources[0]
    return {"source": {"kind": "snapshot", "id": snapshot}, "adapter_version": ADAPTER,
            "build_key": build_key(snapshot, ADAPTER, SCHEMA), "tree": store.put_tree(tables),
            "source_list": store.put_blob(canonical_json(sources)), "licence": "open",
            "counts": {"nodes": len(out.get('node', [])), "sources": len(sources)}}, sources


def _release(store, rid, units):
    m = make_manifest(store, rid, units)
    store.stage_release(m)
    store.sign_off(rid, role="fixture-verifier", statement="synthetic fixture")
    store.promote(rid)


def test_withdrawn_decision_source_blocks_readers_promotion_and_rollback(store, tmp_path, monkeypatch):
    rec, sources = _court_unit(store, _emit(tmp_path, monkeypatch))
    assert len(sources) == 2
    _release(store, "r1", {"fr-ce": rec, "acts": 1})
    pinned = store.release("current")
    assert pinned.read("fr-ce", "decision")
    _release(store, "r2", {"acts": 2})
    report = store.revoke([tombstone(sources[1])])
    assert report["affected"] == {"r1": ["fr-ce"]}
    with pytest.raises(Withdrawn) as e:
        pinned.read("fr-ce", "decision")
    assert "publisher_removed" in str(e.value)
    assert list(pinned.withdrawn()) == ["fr-ce"]
    with pytest.raises(Withdrawn):
        store.rollback()                       # roll-back to r1 would restore the withdrawn decision
    assert store.release("current").id == "r2"
    with pytest.raises(Withdrawn):             # a rebuild on the withdrawn source is refused before ingest
        store.stage_release(make_manifest(store, "r3", {"fr-ce": rec}))


def test_tombstone_is_minimal_and_carries_no_text_or_parties():
    t = tombstone("a" * 64)
    assert set(t) <= {"source_sha256", "document", "reason", "reason_raw", "on", "observed_at",
                      "date_basis", "text_retained"}
    assert not any(k in json.dumps(t) for k in ("party", "parties", "name", "text\":"))


PERSONAL = ("party", "parties", "person", "litigant", "claimant", "defendant", "appellant", "respondent",
            "judge_name", "counsel", "lawyer")


def test_court_rows_hold_decision_relations_only(tmp_path, monkeypatch):
    out = _emit(tmp_path, monkeypatch)
    for name, rows in out.items():
        if name.startswith('_'):
            continue
        assert not any(p in name for p in PERSONAL), name
        for r in rows:
            keys = set(r) | set((r.get('ext') or {}) if isinstance(r.get('ext'), dict) else ())
            assert not [k for k in keys if any(p in k for p in PERSONAL)], (name, keys)
