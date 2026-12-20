"""FLAG-70211 / FLAG-70268: every shard manifest marks its numeric t/n/b rows as parser-local drafts and
earlier-generation paragraph keys as retired (promotion goes through core-derived rows or a pinned sidecar)."""
import inspect
from compiler.frontends.courts import run


def test_key_status_declared():
    ks = run.KEY_STATUS
    assert all(ks[k] == "draft_parser_local" for k in "tnb")
    assert ks["unbound"] == "quarantine"
    assert ks["earlier_generation_paragraph_keys"] == "retired_not_addressable"


def test_key_status_written_to_manifest():
    assert "key_status=KEY_STATUS" in inspect.getsource(run.write_shard)
