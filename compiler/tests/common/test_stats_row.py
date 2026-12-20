"""Tests for common/stats_row: the row shapes below are the field layouts of the frontends' stats.jsonl."""
import json

import pytest

from compiler.frontends.common import stats_row as sr

GAZETTE = {"id": "2:x/1", "tree_id": "t:a", "sha_ok": True, "validator": "pass", "failed_checks": [],
           "errors": [], "replay": "pass", "provisions": 1, "stated": 1, "unparsed": 0, "unit": "2:x", "acq": "commit"}
LAND_ACT_FAIL = dict(GAZETTE, validator="fail", failed_checks=["C04_keys"], provisions=34, stated=34)
COURTS_FAIL = {"id": "c:1", "tree_id": "t:b", "sha_ok": True, "validator_ok": False, "replay": "ok",
               "checks": 31, "checks_failed": {"K06_decision_citations": "missing ECLI in citation"},
               "provisions": 10, "stated": None}
UK = {"id": "u:1", "tree_id": "t:c", "sha_ok": True, "provisions": 50, "stated": 50, "unparsed": 0}
PDF_NOTREE = {"id": "p:1", "tree_id": None, "sha_ok": False, "errors": ["textless"], "provisions": 0}


def test_list_writer_passes():
    r = sr.normalize(GAZETTE)
    assert r.basic_ok and r.validator_ok and r.replay_ok and r.count_ok is True
    assert r.extra == {"acq": "commit"}


def test_list_writer_fails():
    r = sr.normalize(LAND_ACT_FAIL)
    assert not r.basic_ok and r.failed == {"C04_keys": ""} and r.validator_ok is False


def test_dict_writer_fails_with_detail():
    r = sr.normalize(COURTS_FAIL)
    assert not r.basic_ok
    assert r.failed["K06_decision_citations"] == "missing ECLI in citation"
    assert r.replay_ok is True and r.count_ok is None


def test_no_validator_field_is_not_a_failure():
    r = sr.normalize(UK)
    assert r.validator_ok is None and r.basic_ok


def test_no_tree_never_basic_ok():
    r = sr.normalize(PDF_NOTREE)
    assert not r.has_tree and not r.basic_ok and r.errors == ("textless",)


def test_unknown_verdict_is_none():
    assert sr.normalize(dict(GAZETTE, replay="skipped")).replay_ok is None


def test_bool_not_counted_as_int():
    assert sr.normalize(dict(GAZETTE, stated=True)).stated is None


def test_read_and_summary():
    lines = [json.dumps(x) for x in (GAZETTE, LAND_ACT_FAIL, COURTS_FAIL, UK, PDF_NOTREE)] + [""]
    s = sr.summary(sr.read(lines))
    assert s["rows"] == 5 and s["trees"] == 4 and s["basic_ok"] == 2
    assert s["basic_rate"] == 0.5
    assert s["failed_by_check"] == {"C04_keys": 1, "K06_decision_citations": 1}


def test_bad_json_names_line():
    with pytest.raises(ValueError, match="line 2"):
        list(sr.read(['{"id": 1}', "{bad"]))
