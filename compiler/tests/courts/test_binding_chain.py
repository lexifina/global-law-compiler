"""FLAG-20182: the binding file is chained and checked against the registry (its own hash chain)."""
import json
from pathlib import Path

import pytest

from compiler.frontends.courts import ident
from compiler.frontends.courts.ident import Minter, bind_hash, BIND_GENESIS


def _write(path, n=3):
    m = Minter(path)
    pairs = {("case:%d" % i): m.work_expr("case:%d" % i) for i in range(n)}
    return m, pairs


def _rechain(rows):
    prev = BIND_GENESIS
    for i, r in enumerate(rows, 1):
        r["seq"], r["prev"] = i, prev
        r["hash"] = bind_hash(r)
        prev = r["hash"]
    return rows


def _rewrite(file, rows):
    file.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))


@pytest.mark.parametrize("field", ["expression", "work", "decision"])
def test_swap_with_rehashed_chain_fails(tmp_path, field):
    path = str(tmp_path / "registry")
    m, _ = _write(path)
    pin = m.head()      # what bulk writes into each finished shard manifest
    file = Path(path + ".bind.jsonl")
    rows = [json.loads(x) for x in file.read_text().splitlines()]
    rows[0][field], rows[1][field] = rows[1][field], rows[0][field]
    _rewrite(file, _rechain(rows))
    if field == "decision":
        # the registry records keys, not decision ids: the pinned manifest head catches it
        with pytest.raises(ValueError, match="binding_pin"):
            Minter(path).verify_against(pin)
        return
    with pytest.raises(ValueError, match="binding_registry"):
        Minter(path)


def test_reordered_lines_rehashed_fail(tmp_path):
    path = str(tmp_path / "registry")
    _write(path)
    file = Path(path + ".bind.jsonl")
    rows = [json.loads(x) for x in file.read_text().splitlines()]
    rows[0], rows[1] = rows[1], rows[0]
    _rewrite(file, _rechain(rows))
    with pytest.raises(ValueError, match="binding_registry"):
        Minter(path)


def test_edit_without_rehash_fails(tmp_path):
    path = str(tmp_path / "registry")
    _write(path)
    file = Path(path + ".bind.jsonl")
    rows = [json.loads(x) for x in file.read_text().splitlines()]
    rows[2]["generation"] = "other"
    _rewrite(file, rows)
    with pytest.raises(ValueError, match="binding_chain"):
        Minter(path)


def test_old_format_refused(tmp_path):
    path = str(tmp_path / "registry")
    _write(path, 1)
    file = Path(path + ".bind.jsonl")
    r = json.loads(file.read_text())
    _rewrite(file, [{k: r[k] for k in ("decision", "work", "expression", "generation")}])
    with pytest.raises(ValueError, match="binding_unauthenticated"):
        Minter(path)


def test_truncated_binding_vs_pinned_head_fails(tmp_path):
    path = str(tmp_path / "registry")
    m, _ = _write(path)
    pin = m.head()
    file = Path(path + ".bind.jsonl")
    lines = file.read_text().splitlines(True)
    file.write_text("".join(lines[:2]))
    # the registry still holds the third pair: incomplete binding is refused at load
    with pytest.raises(ValueError):
        Minter(path).verify_against(pin)


def test_append_keeps_pinned_head(tmp_path):
    path = str(tmp_path / "registry")
    m, pairs = _write(path)
    pin = m.head()
    m2 = Minter(path)
    m2.verify_against(pin)
    assert m2.seen == pairs
    m2.work_expr("case:new")
    m3 = Minter(path)
    m3.verify_against(pin)
    assert m3.head()["bind_seq"] == 4
    assert {k: m3.seen[k] for k in pairs} == pairs


def test_pin_from_other_chain_fails(tmp_path):
    a, b = str(tmp_path / "a"), str(tmp_path / "b")
    ma, _ = _write(a)
    mb = Minter(b)
    for i in range(4):
        mb.work_expr("other:%d" % i)
    with pytest.raises(ValueError, match="binding_pin"):
        Minter(b).verify_against(ma.head())
