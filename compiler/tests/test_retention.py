"""IDENTITY.md: across a parser change, identical text keeps provision key and expression key;
occurrence keys may change and are never what is compared."""
from fixtures.synth import build
from glcv.retention import retention

def test_parser_change_keeps_keys():
    r = retention(build("fixture-parser-1"), build("fixture-parser-2"))
    assert r["ok"] and r["den"] > 0 and r["provision_keys_compared"] > 0
    assert r["occurrence_keys_changed"] == r["den"]   # occurrence keys did change

def test_changed_provision_key_fails():
    new = build("fixture-parser-2")
    next(n for n in new.rows("node") if n.get("provision_key"))["provision_key"] = "p:other"
    assert not retention(build("fixture-parser-1"), new)["ok"]

def test_lost_node_fails():
    new = build("fixture-parser-2")
    new.tables["node"] = new.rows("node")[:-1]
    assert not retention(build("fixture-parser-1"), new)["ok"]
