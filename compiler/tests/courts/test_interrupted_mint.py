"""A process stopped between minting a pair and writing its binding line leaves trailing unbound
registry rows. A restart notes them and retires them with a tombstone (never given again) only in recover(),
after the pinned heads were checked, so a rejected restart writes nothing (FLAG-20212); any other gap still fails."""
import json
from pathlib import Path

import pytest

from compiler.frontends.courts.ident import Minter
from compiler.ids import registry


def _interrupt(path, kinds):
    r = registry.Registry(path)
    return [r.mint(k, "first_seen", "courts-b1") for k in kinds]


@pytest.mark.parametrize("kinds", [("work",), ("work", "expression")])
def test_trailing_unbound_retired(tmp_path, kinds):
    path = str(tmp_path / "registry")
    m = Minter(path)
    a = m.work_expr("case:a")
    lost = _interrupt(path, kinds)
    before = Path(path).read_bytes()
    m2 = Minter(path)
    assert m2.seen == {"case:a": a}
    assert Path(path).read_bytes() == before      # nothing written before recover()
    assert m2.pending == lost
    m2.recover()
    for k in lost:
        assert m2.reg.is_retired(k)
    b = m2.work_expr("case:b")
    assert not set(b) & set(lost) and not set(b) & set(a)
    m3 = Minter(path)
    assert m3.seen == {"case:a": a, "case:b": b}


def test_unbound_in_the_middle_still_fails(tmp_path):
    path = str(tmp_path / "registry")
    m = Minter(path)
    m.work_expr("case:a"); m.work_expr("case:b")
    f = Path(path + ".bind.jsonl")
    lines = f.read_text().splitlines()
    f.write_text(lines[1] + "\n")          # first pair's line removed: chain breaks
    with pytest.raises(ValueError):
        Minter(path)


def test_dropped_last_binding_line_is_not_retired_silently(tmp_path):
    """A pair whose binding line was written and later removed is a truncated binding file, which the
    shard manifests' pinned head catches (verify_against); the restart itself retires only and records it."""
    path = str(tmp_path / "registry")
    m = Minter(path)
    m.work_expr("case:a")
    head = m.head()
    b = m.work_expr("case:b")
    f = Path(path + ".bind.jsonl")
    f.write_text(f.read_text().splitlines()[0] + "\n")
    m2 = Minter(path)
    m2.verify_against(head)                # the earlier pin is still a prefix
    m2.recover()
    assert all(m2.reg.is_retired(k) for k in b)
    assert m2.recovered == list(b)


def test_rejected_restart_writes_nothing(tmp_path):
    path = str(tmp_path / "registry")
    m = Minter(path)
    m.work_expr("case:a"); m.work_expr("case:b")
    pin = m.head()
    f = Path(path + ".bind.jsonl")
    saved = f.read_bytes()
    before = Path(path).read_bytes()
    f.write_bytes(saved.splitlines(keepends=True)[0])
    with pytest.raises(ValueError):
        Minter(path).verify_against(pin)
    assert Path(path).read_bytes() == before
    f.write_bytes(saved)
    m3 = Minter(path)
    assert m3.head() == pin and m3.pending == []


def test_first_mint_recovers(tmp_path):
    path = str(tmp_path / "registry")
    m = Minter(path)
    m.work_expr("case:a")
    lost = _interrupt(path, ("work", "expression"))
    m2 = Minter(path)
    b = m2.work_expr("case:b")
    assert all(m2.reg.is_retired(k) for k in lost) and not set(b) & set(lost)
    assert Minter(path).seen == {"case:a": m2.seen["case:a"], "case:b": b}
