"""K15 (18 Dec 2026): a key carried to a relabelled provision (SPEC 4 later generations, rule 3) stays on its new address in
the next generation. Before the fix the next mint read rule 1 against the registry's first sightings only, so the carried
address looked new and was minted again (pf-5 -> pf-6: 75,239 of 75,239 carried keys lost)."""
import importlib.util
import os
import sys

import pytest

duckdb = pytest.importorskip("duckdb")
pq = pytest.importorskip("pyarrow.parquet")
pa = pytest.importorskip("pyarrow")

HERE = os.path.dirname(os.path.abspath(__file__))
K1 = os.environ.get("K1_GLOBAL") or os.path.join(HERE, "..", "..", "..", "tools", "provenance_keys", "k1_global.py")


def _k1():
    spec = importlib.util.spec_from_file_location("k1_global_under_test", K1)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _occ(con, rows):
    con.execute("CREATE OR REPLACE TABLE occ (jurisdiction VARCHAR, level VARCHAR, unit VARCHAR, act_id VARCHAR, "
                "address VARCHAR, text_sha256 VARCHAR)")
    con.executemany("INSERT INTO occ VALUES (?,?,?,?,?,?)", rows)


def _generation(k1, con, tmp, reg, prev_rows, cur_rows):
    """One later generation as k1_global.main runs it: carry_over, then new addresses, then each occurrence's key."""
    pq.write_table(pa.table({k: [r[i] for r in prev_rows] for i, k in enumerate(
        ("provision_key", "address", "text_sha256", "level", "unit", "act_id", "jurisdiction"))}), f"{tmp}/prev.parquet")
    con.execute("CREATE OR REPLACE TABLE prev (seq BIGINT, provision_key VARCHAR, kind VARCHAR, reason VARCHAR, "
                "generation VARCHAR, address VARCHAR)")
    con.executemany("INSERT INTO prev VALUES (?, ?, 'provision', 'first_sighting', 'pf-1', ?)", reg)
    con.execute("CREATE OR REPLACE TABLE carry (address VARCHAR, provision_key VARCHAR, old_address VARCHAR, outcome VARCHAR)")
    _occ(con, cur_rows)
    stats = {}
    k1.carry_over(con, [f"{tmp}/prev.parquet"], stats)
    new = {a for (a,) in con.execute("SELECT DISTINCT address FROM occ WHERE address NOT IN (SELECT address FROM prev) "
                                     "AND address NOT IN (SELECT address FROM carry) AND address NOT IN (SELECT address FROM kept)"
                                     ).fetchall()}
    keys = dict(con.execute("SELECT address, provision_key FROM (SELECT address, provision_key FROM prev UNION ALL "
                            "SELECT address, provision_key FROM carry UNION ALL SELECT address, provision_key FROM kept) "
                            "WHERE address IN (SELECT address FROM occ)").fetchall())
    return new, keys, stats


def test_carried_key_survives_the_next_generation(tmp_path):
    k1 = _k1()
    con = duckdb.connect()
    a = "leg:xx/h:act#"
    reg = [(1, "p:1", a + "art:1"), (2, "p:2", a + "art:2")]
    # generation n: art:1 was relabelled sec:1 (same act, same words): p:1 carried to sec:1
    new, keys, st = _generation(k1, con, tmp_path, reg,
                                [("p:1", a + "art:1", "t1", "national", "xx", "act", "xx"), ("p:2", a + "art:2", "t2", "national", "xx", "act", "xx")],
                                [("xx", "national", "xx", "act", a + "sec:1", "t1"), ("xx", "national", "xx", "act", a + "art:2", "t2")])
    assert new == set() and keys == {a + "sec:1": "p:1", a + "art:2": "p:2"} and st["carry_relabelled"] == 1
    # generation n+1, nothing changed: sec:1 is not in the registry (never first-sighted) but keeps p:1
    new, keys, st = _generation(k1, con, tmp_path, reg,
                                [("p:1", a + "sec:1", "t1", "national", "xx", "act", "xx"), ("p:2", a + "art:2", "t2", "national", "xx", "act", "xx")],
                                [("xx", "national", "xx", "act", a + "sec:1", "t1"), ("xx", "national", "xx", "act", a + "art:2", "t2")])
    assert new == set() and keys == {a + "sec:1": "p:1", a + "art:2": "p:2"}
    assert st["carry_kept"] == 1 and st["carry_relabelled"] == 0
    # generation n+2: sec:1 relabelled again (s:1): p:1 carried once more, from its kept address
    new, keys, st = _generation(k1, con, tmp_path, reg,
                                [("p:1", a + "sec:1", "t1", "national", "xx", "act", "xx"), ("p:2", a + "art:2", "t2", "national", "xx", "act", "xx")],
                                [("xx", "national", "xx", "act", a + "s:1", "t1"), ("xx", "national", "xx", "act", a + "art:2", "t2")])
    assert new == set() and keys == {a + "s:1": "p:1", a + "art:2": "p:2"} and st["carry_relabelled"] == 1


def test_a_live_key_is_never_carried_twice(tmp_path):
    """A key still held at its address is not an orphan, even when another of its earlier addresses left."""
    k1 = _k1()
    con = duckdb.connect()
    a = "leg:xx/h:act#"
    reg = [(1, "p:1", a + "art:1")]
    new, keys, st = _generation(k1, con, tmp_path, reg,
                                [("p:1", a + "sec:1", "t1", "national", "xx", "act", "xx"), ("p:1", a + "art:1", "t1", "nat2", "yy", "act", "xx")],
                                [("xx", "national", "xx", "act", a + "sec:1", "t1"), ("xx", "nat2", "yy", "act", a + "sec:9", "t1")])
    assert keys.get(a + "sec:1") == "p:1" and st["carry_relabelled"] == 0 and new == {a + "sec:9"}


def test_a_key_with_two_earlier_addresses_is_carried_once(tmp_path):
    """The earlier release held one key at two addresses (its first sighting, live again, and a kept carry); both leave and
    one new address has the words: one carry row, not two (two rows gave that address two keys: pf-10 mint refused)."""
    k1 = _k1()
    con = duckdb.connect()
    a = "leg:xx/h:act#"
    reg = [(1, "p:1", a + "art:1")]
    new, keys, st = _generation(k1, con, tmp_path, reg,
                                [("p:1", a + "art:1", "t1", "nat2", "yy", "act", "xx"), ("p:1", a + "sec:1", "t1", "national", "xx", "act", "xx")],
                                [("xx", "national", "xx", "act", a + "s:1", "t1")])
    assert keys == {a + "s:1": "p:1"} and new == set() and st["carry_relabelled"] == 1
