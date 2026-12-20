"""FLAG-70169: the text row a tree joins to names that tree's acquisition, even on equal bytes."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "frontends" / "pl_prov"))
from glcv.bundle import Bundle
from glcv.checks import run_all
from pl_prov import adapter
import run_bundle as RB
from test_adapter import README, REP, A, files


def _b(tmp_path):
    b, _ = RB.build(files(), "run-test", {A: README})
    b.save(str(tmp_path / "b"))
    return Bundle.load(str(tmp_path / "b"))


def test_equal_bytes_one_text_row_per_acquisition(tmp_path):
    b = _b(tmp_path)
    h = adapter.sha(adapter.as_text(REP))
    rows = [t for t in b.rows("text") if t["text_sha256"] == h]
    acqs = {a["acquisition_id"] for a in b.rows("acquisition") if a["source_sha256"] == adapter.sha(REP)}
    assert len(rows) == len(acqs) == 3
    assert {t["acquisition"] for t in rows} == acqs


def test_every_tree_joins_text_with_own_acquisition(tmp_path):
    b = _b(tmp_path)
    pairs = {(t["text_sha256"], t["acquisition"]) for t in b.rows("text")}
    rend = {r["rendition_id"]: r for r in b.rows("rendition")}
    n = 0
    for tr in b.rows("tree"):
        r = rend[tr["rendition"]]
        assert r["acquisition"] == tr["acquisition"]
        assert (r["text"], tr["acquisition"]) in pairs
        n += 1
    assert n >= 7  # the tax-held folder makes no tree


def test_harness_still_clean(tmp_path):
    res, _ = run_all(_b(tmp_path))
    bad = {r["check"]: r["examples"] for r in res if not r["ok"]}
    assert not bad, bad
