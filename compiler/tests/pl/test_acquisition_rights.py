"""FLAG-70139: every acquisition row carries its rights, licence, quoted terms and retrieval basis;
every rendition binds format, ordered components, recipe and its exact acquisition; expressions
are work-scoped in both key profiles; tree and rendition keys do not depend on the added fields."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT.parent))
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "frontends"))
sys.path.insert(0, str(ROOT / "frontends" / "pl_prov"))
from glcv import keys as refkeys                   # noqa: E402
from glcv.checks import run_all                    # noqa: E402
from pl_prov import adapter                        # noqa: E402
import run_bundle as RB                            # noqa: E402
from test_adapter import files, README, A          # noqa: E402


def _b():
    b, _ = RB.build(files(), "run-test", {A: README})
    return b


def test_acquisition_rights_and_basis():
    b = _b()
    acq = b.rows("acquisition")
    assert acq
    for a in acq:
        assert a["licence"] == adapter.LICENCE
        assert a["rights"] == "open"
        assert a["rights_basis"].startswith("ustawa z dnia 4 lutego 1994 r. o prawie autorskim")
        assert "akty normatywne lub ich urzędowe projekty" in a["terms_clause"]
        assert a["licence_file"] == {"path": "LICENSE", "git_blob": adapter.LICENSE_BLOB}
        want = "https://eli.gov.pl/api/acts/DU/2004/86" if a["path"].startswith(A + "/") else None
        assert a["retrieved_from"] == want          # acts without a README keep None
        assert a["retrieved_at"] is None              # not recorded per file: never invented
        assert adapter.PIN in a["retrieval_basis"] and "2026-12-11T06:06:23Z" in a["retrieval_basis"]
        assert a["commit"] == adapter.PIN and a["observed_on"] == adapter.OBSERVED_ON


def test_unknown_address_is_withheld_not_invented():
    data = files()[0][1]
    b, _ = RB.build([(A + "/par-001.md", data, None)], "run-test", {})
    a = b.rows("acquisition")[0]
    assert a["retrieved_from"] is None and a["commit"] == adapter.PIN


def test_rendition_binds_components_format_recipe_acquisition():
    b = _b()
    acq = {a["acquisition_id"]: a for a in b.rows("acquisition")}
    texts = {t["text_sha256"] for t in b.rows("text")}
    for r in b.rows("rendition"):
        assert r["format"] == "marked_text"
        assert r["recipe"] == "pl_prov@1"
        assert r["components"] == [r["text"]] and r["text"] in texts
        assert r["acquisition"] in acq
    trees = b.rows("tree")
    rend = {r["rendition_id"]: r for r in b.rows("rendition")}
    for t in trees:
        assert rend[t["rendition"]]["acquisition"] == t["acquisition"]


def test_expression_work_scoped_both_profiles(monkeypatch):
    for k in (RB.keys, refkeys):
        monkeypatch.setattr(RB, "keys", k)
        b = _b()
        works = {}
        for r in b.rows("rendition"):
            works.setdefault(r["expression"], set()).add(r["work"])
        assert all(len(w) == 1 for w in works.values()), works


def test_checks_still_pass():
    res, _ = run_all(_b())
    bad = [(r["check"], r["examples"][:1]) for r in res if not r["ok"]]
    assert not bad, bad
