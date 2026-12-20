"""Sections printed with the section sign on a heading line (FLAG-60132, FLAG-60133).

us-cfr: one file per section, first line "# § 1.1 Definitions." -> the label is "§ 1.1", the heading is carried.
us-tx administrative code: "# 1 Tex. Admin. Code § 3.11 - Title" -> the label is "§ 3.11" (never the title
number "1"), the address is the section, and no address repeats across the files of a chapter."""
from compiler.frontends.landprov import labels
from compiler.tests.landprov._lp_util import build, text, kind

CFR = {
    "README.md": b"# Title 1, Part 1\n\n| Provision | File |\n| --- | --- |\n| \xc2\xa7 1.1 | [sec-0001.md](sec-0001.md) |\n",
    "sec-0001.md": "# § 1.1 Definitions.\nAs used in this chapter, unless the context requires otherwise—\n"
                   "Agency means each authority of the United States.\n§ 2 of that Act is not affected.\n".encode(),
    "sec-0002.md": "# § 1.0-1 Internal Revenue Code of 1954 and regulations.\nThe Code was enacted in 1954.\n".encode(),
    "sec-0003.md": "# §§ 102.104-102.109 [Reserved]\n".encode(),
}
TX = {
    "section-3-1.md": "# 1 Tex. Admin. Code § 3.1 - Applicability\n\nSubchapters A through F apply to all grants.\n".encode(),
    "section-3-11.md": "# 1 Tex. Admin. Code § 3.11 - Grant and Supplemental Award Acceptance\n\n"
                       "The award documentation constitutes obligation of funds.\n".encode(),
    "section-3-21.md": "# 1 Tex. Admin. Code § 3.21 - Monitoring\n\nThe office monitors each grantee.\n".encode(),
}


def _heads(out, p):
    return [text(out, n) for n in out["node"] if n["kind"] == "heading" and n["parent_key"] == p["node_key"]]


def test_cfr_label_and_heading():
    out = build(CFR, 3, unit="2:test-cfr")
    ps = kind(out, "provision")
    assert [p.get("label_raw") for p in ps] == ["§ 1.1", "§ 1.0-1", "§§ 102.104-102.109"]
    assert [_heads(out, p) for p in ps] == [["Definitions."], ["Internal Revenue Code of 1954 and regulations."],
                                           ["[Reserved]"]]
    # the address and the text of each section are unchanged: one provision per file, whole file text
    assert [p["ext"]["provision_candidate"] for p in ps] == ["sec-0001", "sec-0002", "sec-0003"]
    assert text(out, ps[0]) == CFR["sec-0001.md"].decode().strip()
    assert all(p["label_source"] == "text" for p in ps)


def test_tx_label_is_the_section_not_the_title_number():
    out = build(TX, 3, unit="s:test-tx")
    ps = kind(out, "provision")
    assert [p.get("label_raw") for p in ps] == ["§ 3.1", "§ 3.11", "§ 3.21"]
    assert [p["ext"]["provision_candidate"] for p in ps] == ["sec:3.1", "sec:3.11", "sec:3.21"]
    assert not any(p["ext"].get("address_repeated") for p in ps)
    assert [_heads(out, p) for p in ps] == [["Applicability"], ["Grant and Supplemental Award Acceptance"],
                                           ["Monitoring"]]
    assert text(out, ps[1]) == TX["section-3-11.md"].decode().strip()


def test_heading_span_lies_inside_its_provision():
    for files, unit in ((CFR, "2:test-cfr"), (TX, "s:test-tx")):
        out = build(files, 3, unit=unit)
        by = {n["node_key"]: n for n in out["node"]}
        for h in out["node"]:
            p = by.get(h["parent_key"])
            if h["kind"] == "heading" and p and p["kind"] == "provision":
                assert h["segments"][0][0] == p["segments"][0][0]
                ps = [x for x in p["segments"] if x[0] == h["segments"][0][0]]
                assert not any(x[1] < h["segments"][0][2] and h["segments"][0][1] < x[2] for x in ps)
                lo, hi = min(x[1] for x in ps + h["segments"]), max(x[2] for x in ps + h["segments"])
                assert text(out, p).encode() == out["_blobs"][h["segments"][0][0]][lo:hi]


def test_only_a_heading_line_is_read_this_way():
    # running text that cites a section is not a designation
    assert labels.line_label("1 Tex. Admin. Code § 3.1 applies to the grant.")[0] == "pt:1"
    assert labels.text_label("§ 5 Abs. 2 des Gesetzes gilt entsprechend.") is None
    assert labels.line_label("# 1 Tex. Admin. Code § 3.11 - Title") == ("sec:3.11", "§ 3.11")
    assert labels.text_label("# § 1.0-1 Internal Revenue Code")[1] == "§ 1.0-1"
    out = build({"a-001.md": "§ 5 Abs. 2 des Gesetzes gilt entsprechend.\nMehr Text hier.\n".encode()}, 1)
    ps = kind(out, "provision")
    assert len(ps) == 1 and not ps[0].get("label_raw") and not _heads(out, ps[0])


def test_cfr_label_with_paragraph_and_suffix():
    # "§ 7.57(d)-1": a paragraph letter in brackets and a hyphen suffix belong to the printed label
    lab = labels.text_label("# § 7.57(d)-1 Election with respect to straight line recovery of intangibles.")
    assert lab == ("sec:7.57", "§ 7.57(d)-1")
    out = build({"README.md": b"# Part 7\n",
                 "sec-0057-d-0001.md": "# § 7.57(d)-1 Election with respect to recovery.\n(a) Purpose. Rules.\n".encode()},
                1, unit="2:test-cfr")
    ps = kind(out, "provision")
    assert [p.get("label_raw") for p in ps] == ["§ 7.57(d)-1"]
    assert [_heads(out, p) for p in ps] == [["Election with respect to recovery."]]
