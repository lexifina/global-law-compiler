"""US Statutes at Large layouts of 2:us-sal-split (measured): pre.md + sec-N.md / heading-NNNNN.md in index.txt
order, or text.md alone (whole act). Expected counts are read from the fixtures' own words."""
import pytest

UNIT = {"unit": "2:test-us", "part": "nat2", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}


def _prov(out):
    return [r for r in out["node"] if r.get("kind") == "provision"]


def _row(name, stated, pre=0):
    return {"act_id": name, "corpus_path": name, "title": "Public Law 1-1", "official_url": None,
            "stated": stated, "stated_pre": pre}


SEC = {"index.txt": b"pre.md\nsec-1.md\nsec-2.md\n", "title.md": b"Private Law 104-1\n",
       "pre.md": b"Private Law 104-1 An Act For the relief of X. Be it enacted by the Senate and House,\n",
       "sec-1.md": b"SECTION 1. FINDING AND PURPOSE. (a) Finding.--The Congress finds.\n",
       "sec-2.md": b"SEC. 2. PAYMENT. (a) In General.--Not later than 30 days.\n"}
HEAD = {"index.txt": b"pre.md\nheading-00001.md\nheading-00002.md\n",
        "pre.md": b"An Act To authorize appropriations.\n",
        "heading-00001.md": "## SHORT TITLE.\n\nThis Act may be cited as the \u201cX Act of 2015\u201d.\n".encode(),
        "heading-00002.md": b"## DEFINITIONS.\n\nIn this Act the term Secretary means.\n"}
WHOLE = {"index.txt": b"text.md\n", "title.md": b"Resolution\n",
         "text.md": b"Resolved by the Senate and House of Representatives,\n\nThat John White be paid.\n"}


def _build(files, row):
    from compiler.frontends.landprov import adapter
    return adapter.build_act(UNIT, row, files)


def test_sections_and_preamble():
    out = _build(SEC, _row("a", 3, 1))
    assert len(_prov(out)) == 2
    assert out["index_act"][0]["provisions"] == 2      # body rows: index 3 minus 1 preamble row
    assert not out["index_act"][0].get("explanation")


def test_headings_one_provision_per_file():
    assert len(_prov(_build(HEAD, _row("b", 3, 1)))) == 2


def test_whole_text_is_one_tree():
    out = _build(WHOLE, _row("c", 1))
    assert out["tree"] and out["_stats"]["nodes"] >= 1


def test_same_bytes_two_paths_same_tree_text():
    a, b = _build(SEC, _row("x/a", 3, 1)), _build(SEC, _row("y/a", 3, 1))
    assert sorted(t["text_sha256"] for t in a["text"]) == sorted(t["text_sha256"] for t in b["text"])
    assert len(_prov(a)) == len(_prov(b))


@pytest.mark.parametrize("files,row", [(SEC, _row("a", 3, 1)), (HEAD, _row("b", 3, 1)), (WHOLE, _row("c", 1))])
def test_validator_green(files, row):
    from compiler.frontends.landprov import run
    v = run.verify_one(_build(files, row), "test")
    assert v["replay"] == "pass" and v["validator"] == "pass", v["failed_checks"]
