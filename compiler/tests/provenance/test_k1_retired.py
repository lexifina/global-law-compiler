"""Review ruling 18 Dec 2026 (ENG1 diff, ENG2 merge): a ledger key whose provision left the index without an alias
keeps its old p: as 'retired' (tables/<cc>.retired.parquet); resolved rows never change; two old keys stay missing."""
import importlib.util
import os

import pytest

duckdb = pytest.importorskip("duckdb")
pa = pytest.importorskip("pyarrow")
pq = pytest.importorskip("pyarrow.parquet")

HERE = os.path.dirname(os.path.abspath(__file__))
K1 = os.path.join(HERE, "..", "..", "..", "tools", "provenance_keys", "k1_global.py")


def _apply_retired():
    # only the function: k1_global imports the compiler package at module level
    src = open(K1, encoding="utf-8").read()
    i = src.index("def apply_retired("); j = src.index("\ndef log(", i)
    ns = {"glob": __import__("glob")}
    exec(src[i:j], ns)
    return ns["apply_retired"]


def test_missing_becomes_retired_resolved_untouched(tmp_path):
    con = duckdb.connect()
    con.execute("""CREATE TABLE alias_ledger AS SELECT * FROM (VALUES
        ('ledger-key', 'k1', NULL, 'missing', NULL::VARCHAR[], 'national', 'xx', 'ledger:national'),
        ('ledger-key', 'k2', 'p:9', 'resolved', NULL::VARCHAR[], 'national', 'xx', 'ledger:part+unit+prov'),
        ('ledger-key', 'k3', NULL, 'missing', NULL::VARCHAR[], 'national', 'xx', 'ledger:national'),
        ('ledger-key', 'k4', NULL, 'missing', NULL::VARCHAR[], 'national', 'xx', 'ledger:national'))
        t(scheme, value, provision_key, status, candidates, level, unit, basis)""")
    pq.write_table(pa.table({"cc": ["xx"] * 5, "old_prov": ["a#1", "a#2", "a#3", "a#4", "a#4"],
                             "old_p": ["p:1", "p:2", None, "p:4", "p:5"], "key": ["k1", "k2", "k3", "k4", "k4"],
                             "reason": ["span not found", "x", "y", "z", "z"]}), tmp_path / "xx.retired.parquet")
    n = _apply_retired()(con, str(tmp_path / "*.retired.parquet"))
    rows = {r[0]: r[1:] for r in con.execute("SELECT value, provision_key, status, basis FROM alias_ledger").fetchall()}
    assert n == 1
    assert rows["k1"] == ("p:1", "retired", "retired: span not found")
    assert rows["k2"] == ("p:9", "resolved", "ledger:part+unit+prov")   # a resolved row is never changed
    assert rows["k3"][1] == "missing"                                     # no old key known: stays missing
    assert rows["k4"][1] == "missing"                                     # two old keys: never guessed
    assert len(rows) == 4                                                 # no row added, none dropped


def test_no_table_no_change(tmp_path):
    con = duckdb.connect()
    con.execute("CREATE TABLE alias_ledger AS SELECT 'ledger-key' scheme, 'k1' value, NULL provision_key, 'missing' status")
    assert _apply_retired()(con, str(tmp_path / "*.retired.parquet")) == 0
