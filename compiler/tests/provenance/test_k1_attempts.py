"""ENG3 (18 Dec 2026): pf-13 was refused from 13:00Z ("an occurrence has no key"): a failed mint attempt left
build/global-pf-13/reg_addr.parquet (the new addresses of its own inputs) and key shards, and each later attempt of the
same generation, over more units, reused them, so 315,519 addresses first seen after that attempt had no key.
A retry keys its own inputs only: the registry it mints is the one a mint in a fresh directory gives."""
import importlib.util
import os
import sys
from multiprocessing.dummy import Pool as ThreadPool

import pytest

duckdb = pytest.importorskip("duckdb")
pytest.importorskip("pyarrow")

HERE = os.path.dirname(os.path.abspath(__file__))
K1 = os.path.join(HERE, "..", "..", "..", "tools", "provenance_keys", "k1_global.py")
PREV = [("leg:xx/h:a#art:1", 1), ("leg:xx/h:a#art:2", 2), ("leg:xx/h:a#art:3", 3)]   # earlier release: serials 1-3


@pytest.fixture
def k1(tmp_path, monkeypatch):
    monkeypatch.setenv("K1_ROOT", str(tmp_path))
    spec = importlib.util.spec_from_file_location("k1_global_attempts", K1)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    monkeypatch.setattr(mod, "Pool", ThreadPool)      # key shards written in threads (no pickling of the test module)
    return mod


def attempt(k1, g, new):
    """One mint attempt in working directory g: occurrences of the earlier release's addresses plus `new`."""
    os.makedirs(g, exist_ok=True)
    con = duckdb.connect()
    con.execute("CREATE TABLE occ (address VARCHAR, unit VARCHAR)")
    con.executemany("INSERT INTO occ VALUES (?, 'xx')", [(a,) for a, _ in PREV] + [(a,) for a in new] + [(new[0],)])
    con.execute("CREATE TABLE prev (seq BIGINT, provision_key VARCHAR, kind VARCHAR, reason VARCHAR, generation VARCHAR, "
                "address VARCHAR)")
    con.executemany("INSERT INTO prev VALUES (?, ?, 'provision', 'first_sighting', 'pf-12', ?)",
                    [(s, k1.pk.provision_key(s), a) for a, s in PREV])
    con.execute("CREATE TABLE carry (address VARCHAR, provision_key VARCHAR, old_address VARCHAR, outcome VARCHAR)")
    con.execute("CREATE TABLE kept (address VARCHAR, provision_key VARCHAR)")
    newsrc = ("(SELECT DISTINCT address FROM occ) a WHERE address NOT IN (SELECT address FROM prev) "
              "AND address NOT IN (SELECT address FROM carry) AND address NOT IN (SELECT address FROM kept)")
    stats = {}
    k1.key_occurrences(con, g, "pf-13", 3, newsrc, 2, stats)
    reg = con.execute("SELECT seq, provision_key, address FROM registry ORDER BY seq").fetchall()
    keyed = con.execute("SELECT count(*), count(provision_key) FROM prov").fetchone()
    return reg, keyed, stats


def test_a_retry_mints_its_own_inputs_not_an_earlier_attempts(k1, tmp_path, monkeypatch):
    g = str(tmp_path / "build/global-pf-13")
    monkeypatch.setattr(k1, "CHUNK", 2)                 # several key shards, as at scale
    # attempt 1 (fewer units) fails after ranking and writing keys (12:30Z run: refused later, at the copy step)
    attempt(k1, g, ["leg:xx/h:b#art:2", "leg:xx/h:b#art:4"])
    # attempt 2 of the same generation, more units changed since: new addresses before, between and after the earlier ones
    new = ["leg:xx/h:b#art:1", "leg:xx/h:b#art:2", "leg:xx/h:b#art:3", "leg:xx/h:b#art:4", "leg:xx/h:c#art:1"]
    reg, keyed, stats = attempt(k1, g, new)
    fresh, fresh_keyed, _ = attempt(k1, str(tmp_path / "fresh/global-pf-13"), new)
    assert keyed == fresh_keyed == (3 + 5 + 1, 3 + 5 + 1)      # every occurrence has its key
    assert reg == fresh                                          # the same serials and keys as a fresh mint
    assert [r[2] for r in reg[3:]] == sorted(new) and [r[0] for r in reg] == list(range(1, 9))
    assert reg[:3] == [(s, k1.pk.provision_key(s), a) for a, s in PREV]   # earlier keys never reassigned
    assert stats["addresses_new"] == 5 and stats["addresses"] == 8
    assert sorted(os.listdir(f"{g}/keys")) == ["000000000004.parquet", "000000000006.parquet", "000000000008.parquet"]


def test_clear_attempt_keeps_only_this_runs_input_check(k1, tmp_path):
    g = tmp_path / "global-pf-13"
    for d in ("keys", "duck", "obj", "obj.duck"):
        (g / d).mkdir(parents=True)
        (g / d / "x.parquet").write_text("stale")
    for f in ("reg_addr.parquet", "registry.parquet", "provisions-idx-fix.parquet", "provisions-jud.parquet",
              "crosswalk.parquet", "k1.duckdb", "k1.duckdb.wal", "stats.json", "inputs.json", "input_verify.json"):
        (g / f).write_text("stale")
    k1.clear_attempt(str(g))
    assert os.listdir(g) == ["input_verify.json"]
