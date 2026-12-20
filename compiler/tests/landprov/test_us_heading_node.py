"""A provision file that opens with its own heading line ('## SHORT TITLE.') and then its body, with no
printed number (2:us-sal-split heading-NNNNN.md): the heading line is a heading node under the provision
and the provision's own words are the body after it. Expected values are read from the fixtures."""
import pytest

from _lp_util import kind, text

UNIT = {"unit": "2:test-us", "part": "nat2", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
H1 = "## PERMANENT RESIDENT STATUS FOR X.\n\n## In General.\u2014\n\nNotwithstanding subsections (a) and (b), X shall be eligible.\n"
HEAD = {"index.txt": b"pre.md\nheading-00001.md\nheading-00002.md\n",
        "pre.md": b"An Act For the relief of X.\n",
        "heading-00001.md": H1.encode(),
        "heading-00002.md": b"## DETERMINATION OF BUDGETARY EFFECTS.\n\nThe budgetary effects of this Act shall be determined.\n"}
SEC = {"index.txt": b"pre.md\nsec-1.md\nsec-2.md\n", "title.md": b"Private Law 104-1\n",
       "pre.md": b"Private Law 104-1 An Act For the relief of X. Be it enacted by the Senate and House,\n",
       "sec-1.md": b"SECTION 1. FINDING AND PURPOSE. (a) Finding.--The Congress finds.\n",
       "sec-2.md": b"SEC. 2. PAYMENT. (a) In General.--Not later than 30 days.\n"}
MARKED = {"index.txt": b"pre.md\nheading-00001.md\n", "pre.md": b"An Act To do a thing.\n",
          "heading-00001.md": b"## SEC. 3. PAYMENT.\n\nThe Secretary shall pay the sum.\n"}
BARE = {"index.txt": b"pre.md\nheading-00001.md\nheading-00002.md\n", "pre.md": b"An Act To do a thing.\n",
        "heading-00001.md": b"## SHORT TITLE.\n",
        "heading-00002.md": b"## DEFINITIONS.\n\nIn this Act the term Secretary means.\n"}


SOLE = {"art-sole.md": b"# Sole article\n\nThe revised rules are hereby adopted.\n",
        "art-001.md": b"# Article 1\nThese rules apply.\n"}


def _row(name, stated, pre=0):
    return {"act_id": name, "corpus_path": name, "title": "Public Law 1-1", "official_url": None,
            "stated": stated, "stated_pre": pre}


def _build(files, row):
    from compiler.frontends.landprov import adapter
    return adapter.build_act(UNIT, row, files)


def _prov(out):
    return kind(out, "provision")


def _kids(out, n, k="heading"):
    return [c for c in out["node"] if c.get("parent_key") == n["node_key"] and c["kind"] == k]


def _own(out, n):
    return "".join(out["_blobs"][th][s:e].decode("utf-8") for th, s, e, _ in n["segments"])


def test_heading_line_is_a_heading_child():
    out = _build(HEAD, _row("b", 3, 1))
    p = _prov(out)
    assert len(p) == 2
    h = [_kids(out, n) for n in p]
    assert [len(x) for x in h] == [1, 1]
    assert text(out, h[0][0]) == "## PERMANENT RESIDENT STATUS FOR X."
    assert text(out, h[1][0]) == "## DETERMINATION OF BUDGETARY EFFECTS."


def test_provision_own_words_are_the_body_after_the_heading():
    out = _build(HEAD, _row("b", 3, 1))
    p = _prov(out)
    assert [len(n["segments"]) for n in p] == [1, 1]
    assert [n["segments"][0][3] for n in p] == ["closing", "closing"]
    assert _own(out, p[0]) == "## In General.\u2014\n\nNotwithstanding subsections (a) and (b), X shall be eligible."
    assert _own(out, p[1]) == "The budgetary effects of this Act shall be determined."
    h = _kids(out, p[0])[0]
    assert h["segments"][0][2] <= p[0]["segments"][0][1]          # heading ends before the body starts


def test_only_the_leading_heading_line_is_taken():
    out = _build(HEAD, _row("b", 3, 1))
    under = [h for n in _prov(out) for h in _kids(out, n)]
    assert len(under) == 2                                         # '## In General.' stays in the body
    assert not any("In General" in text(out, h) for h in kind(out, "heading"))


def test_no_byte_of_the_file_is_lost():
    out = _build(HEAD, _row("b", 3, 1))
    p = _prov(out)[0]
    h = _kids(out, p)[0]
    th, s, e = h["segments"][0][:3]
    blob = out["_blobs"][th]
    assert blob == H1.encode()
    assert s == 0 and p["segments"][0][2] == len(H1.encode().rstrip())
    assert blob[e:p["segments"][0][1]].strip() == b""             # only blank bytes between heading and body


def test_heading_provisions_keep_null_label_and_address():
    out = _build(HEAD, _row("b", 3, 1))
    p = _prov(out)
    assert [n.get("label_raw") for n in p] == [None, None]
    assert [n["ext"]["provision_candidate"] for n in p] == ["heading-00001", "heading-00002"]


def test_marked_line_with_a_printed_number_is_a_label_not_a_heading():
    out = _build(MARKED, _row("m", 2, 1))
    p = _prov(out)
    assert len(p) == 1 and p[0]["label_raw"] == "SEC. 3." and p[0]["label_source"] == "text"
    assert _kids(out, p[0]) == [] and p[0]["segments"][0][3] is None


def test_file_with_only_a_heading_line_is_unchanged():
    out = _build(BARE, _row("o", 3, 1))
    p = _prov(out)
    one = [n for n in p if n["ext"]["provision_candidate"] == "heading-00001"]
    assert len(one) == 1 and _kids(out, one[0]) == [] and text(out, one[0]) == "## SHORT TITLE."
    two = [n for n in p if n["ext"]["provision_candidate"] == "heading-00002"]
    assert len(_kids(out, two[0])) == 1


def test_section_files_unchanged():
    out = _build(SEC, _row("a", 3, 1))
    p = _prov(out)
    assert [n["label_raw"] for n in p] == ["SECTION 1.", "SEC. 2."]
    assert all(_kids(out, n) == [] for n in p) and all(n["segments"][0][3] is None for n in p)


@pytest.mark.parametrize("files,row", [(HEAD, _row("b", 3, 1)), (MARKED, _row("m", 2, 1)), (BARE, _row("o", 3, 1))])
def test_validator_and_replay_pass(files, row):
    from compiler.frontends.landprov import run
    v = run.verify_one(_build(files, row), "test")
    assert v["replay"] == "pass" and v["validator"] == "pass", v["failed_checks"]


def test_counts_unchanged_by_the_heading_child():
    out = _build(HEAD, _row("b", 3, 1))
    assert out["index_act"][0]["provisions"] == 2


def test_marked_first_line_in_another_file_is_not_a_heading_child():
    out = _build(SOLE, _row("s", 2))
    p = [n for n in _prov(out) if text(out, n).startswith("# Sole article")]
    assert len(p) == 1 and _kids(out, p[0]) == [] and p[0]["segments"][0][3] is None


def test_member_map_binds_heading_and_body_without_gap():
    from compiler.frontends.landprov import members
    out = _build(HEAD, _row("b", 3, 1))
    inv = [(m["position"], m["path"], HEAD[m["file"]]) for m in out["_member_map"]]
    assert members.replay(out["_member_map"], inv, out["node"], out["_blobs"]) == []
    two = [m for m in out["_member_map"] if m["file"] == "heading-00001.md"][0]
    assert sorted((s, e) for _, s, e in two["leaf_spans"]) == [(0, 35), (37, len(H1.encode()) - 1)]
