"""FLAG-60104: every provision heading the publisher prints yields a label and a key.

Forms measured on corpus 049d739ed5fb (142,471 provision files; 355 headings were not read
before this change): "# Artykuł 2" (ustawa/1949/447), ranges "# Art. 84-90." (234, e.g.
ustawa/1999/802), ranges with letters "# Art. 37-41a.", "# Art. 43a-43d.", and modifier-letter
superscripts "# Art. 130¹ᵃ.", "# Art. 22¹ʰ.", "# Art. 18³ᶜᵃ." (ustawa/1964/296, 1974/141).
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "frontends" / "pl_prov"))
import pytest
from pl_prov import adapter

CASES = [
    ("# Art. 5.", "Art. 5", "art:5"),
    ("# § 18.", "§ 18", "par:18"),
    ("# Art. 3a.", "Art. 3a", "art:3a"),
    ("# Artykuł 2", "Artykuł 2", "art:2"),
    ("# Art. 84-90.", "Art. 84-90", "art:84-90"),
    ("# Art. 37-41a.", "Art. 37-41a", "art:37-41a"),
    ("# Art. 43a-43d.", "Art. 43a-43d", "art:43a-43d"),
    ("# Art. 130¹ᵃ.", "Art. 130¹ᵃ", "art:130¹ᵃ"),
    ("# Art. 22¹ʰ.", "Art. 22¹ʰ", "art:22¹ʰ"),
    ("# Art. 18³ᶜᵃ.", "Art. 18³ᶜᵃ", "art:18³ᶜᵃ"),
    ("# Art. 70ᵃ.", "Art. 70ᵃ", "art:70ᵃ"),
]


@pytest.mark.parametrize("line,raw,key", CASES)
def test_heading_read(line, raw, key):
    h = adapter.parse_heading(line)
    assert (h["label_raw"], h["label_key"]) == (raw, key)


def test_range_marked():
    assert adapter.parse_heading("# Art. 84-90.")["range"] == ["84", "90"]
    assert adapter.parse_heading("# Art. 5.")["range"] is None


@pytest.mark.parametrize("line", ["# KONSTYTUCJA RZECZYPOSPOLITEJ POLSKIEJ", "# Art. ", "# Artykuły",
                                  "# Art. 5 i 6.", "## Art. 5."])
def test_not_a_heading(line):
    assert adapter.parse_heading(line)["label_raw"] is None


A = "ustawa/1999/802"


def test_range_tree_label_end_and_stated(tmp_path):
    import run_bundle as RB
    body = "## Rozdzia\u0142 14\n\n## Zmiany\n\n# Art. 84-90.\n\n(pomini\u0119te).\n".encode()
    art2 = "# Artyku\u0142 2\n\nWykonanie ustawy niniejszej porucza si\u0119 Prezesowi Rady Ministr\u00f3w.\n".encode()
    sys.path.insert(0, str(ROOT / "tests"))
    from glcv.bundle import Bundle
    b0, stats = RB.build([(A + "/art-084-do-90.md", body, None), ("ustawa/1949/447/art-002.md", art2, None)], "run-t")
    b0.save(str(tmp_path / "b"))
    b = Bundle.load(str(tmp_path / "b"))
    by = {s["path"]: s for s in stats}
    for p in by:
        assert by[p]["stated"] == by[p]["provisions"] == 1
    pv = {n["tree_id"]: n for n in b.rows("node") if n["kind"] == "provision"}
    r = pv[by[A + "/art-084-do-90.md"]["tree_id"]]
    assert (r["label_raw"], r["label_end"], r["ext"]["label_key"]) == ("Art. 84", "90", "art:84-90")
    assert r["state_printed"] == "omitted_by_publisher" and r["ext"]["provision_candidate"].startswith("p:pl-")
    a = pv[by["ustawa/1949/447/art-002.md"]["tree_id"]]
    assert (a["label_raw"], a["ext"]["label_key"], a["ext"]["file_label"]) == ("Artyku\u0142 2", "art:2", "art:2")
    assert "file_label_differs" not in a["ext"]


def test_range_tree_passes_harness(tmp_path):
    import run_bundle as RB
    sys.path.insert(0, str(ROOT / "tests"))
    from glcv.bundle import Bundle
    from glcv.checks import run_all
    body = "# Art. 84-90.\n\n(pominięte).\n".encode()
    b0, _ = RB.build([(A + "/art-084-do-90.md", body, None)], "run-t")
    b0.save(str(tmp_path / "b"))
    res, _ = run_all(Bundle.load(str(tmp_path / "b")))
    bad = {r["check"]: r["examples"] for r in res if not r["ok"]}
    assert not bad, bad


def test_titled_preamble_is_preamble(tmp_path):
    import run_bundle as RB
    sys.path.insert(0, str(ROOT / "tests"))
    from glcv.bundle import Bundle
    from glcv.checks import run_all
    body = ("# KONSTYTUCJA RZECZYPOSPOLITEJ POLSKIEJ\n\nz dnia 2 kwietnia 1997 r.\n\n"
            "W trosce o byt i przyszłość naszej Ojczyzny.\n").encode()
    b0, st = RB.build([("konstytucja/1997/483/preambula.md", body, None)], "run-t")
    b0.save(str(tmp_path / "b"))
    b = Bundle.load(str(tmp_path / "b"))
    assert st[0]["kind"] == "preamble" and st[0]["provisions"] == st[0]["stated"] == 0
    kinds = [n["kind"] for n in b.rows("node")]
    assert kinds == ["instrument", "preamble", "heading", "recital"]
    assert not [n for n in b.rows("node") if n["kind"] == "provision"]
    res, _ = run_all(b)
    bad = {r["check"]: r["examples"] for r in res if not r["ok"]}
    assert not bad, bad


# Six index files carry a Polish letter in the name (ustawa/1982/124/art-095ł.md, 1991/350/art-022ł,
# 1991/408/art-032ł, 1992/86/art-016ł, 1995/1/art-037ł, 1999/930/art-106ł): eligible and labelled.
@pytest.mark.parametrize("path", ["ustawa/1982/124/art-095ł.md", "ustawa/1999/930/art-106ł.md"])
def test_polish_letter_file_is_provision(path):
    assert adapter.is_provision(path)


def test_polish_letter_heading():
    hd = adapter.parse_heading("# Art. 95ł.")
    assert hd["label_raw"] == "Art. 95ł" and hd["label_key"] == "art:95ł"


@pytest.mark.parametrize("path", ["ustawa/1982/124/art-095ł.md.bak", "ustawa/1982/124/README.md"])
def test_still_not_provision(path):
    assert not adapter.is_provision(path)
