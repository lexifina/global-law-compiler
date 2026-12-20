"""Replays the shared numeral regression set (scripts/fixtures/numerals.jsonl) against the hook.
One set for every consumer (layout lanes, landprov, PDF readers): positives keep the printed
designation, key None means the hook must abstain. The set is not a heading detector test."""
import json
import os
import pytest
from scripts import hook

P = os.path.join(os.path.dirname(hook.__file__), "fixtures", "numerals.jsonl")
ROWS = [json.loads(x) for x in open(P, encoding="ascii")]


def test_set_has_negatives_and_positives():
    assert len(ROWS) >= 120
    assert sum(r["key"] is None for r in ROWS) >= 25
    assert len({r["gid"] for r in ROWS if r["gid"]}) >= 28


@pytest.mark.parametrize("r", ROWS, ids=[str(i) for i in range(len(ROWS))])
def test_row(r):
    read = hook.lead_designation if r.get("reader") == "lead_designation" else hook.designation
    got = read(r["gid"], r["line"])
    assert (None if got is None else "%s:%s" % (got.step, got.label)) == r["key"]
    if got is not None:
        assert got.raw.strip() and got.raw.strip()[0] == r["line"].strip()[0] or r["line"].lstrip().startswith("[")
