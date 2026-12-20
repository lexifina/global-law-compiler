"""Bangladesh bdlaws acts (land acts, unit 2:bd-bdlaws): sections at their side titles, chapters and parts as
divisions, omitted sections, schedules and the publisher footnote block (V34, 18 December 2026).
Before this, the whole body after the title was one provision (census whole_act 179 of 183 in-scope acts)."""
import unicodedata

from compiler.frontends.landact import adapter as A

HEAD = "---\ntitle: \"x\"\n---\n\n# পরীক্ষা আইন, ২০২০\n\n( ২০২০ সনের ৪ নং আইন )\n\nযেহেতু ...; সেহেতু এতদ্দ্বারা নিম্নরূপ আইন করা হইল :-\n\n"


def _layout(body):
    s = unicodedata.normalize("NFC", HEAD + body)
    lines, fm, front, chunks, whole = A.layout(s, "bd")
    return lines, chunks, whole


def test_side_titles_split_sections_with_chapters_and_footnotes():
    body = ("## প্রথম অধ্যায়\n\n## প্রারম্ভিক\n\n### সংক্ষিপ্ত শিরোনাম\n\n১। (১) এই আইন ...।\n\n(২) ইহা ...।\n\n"
            "### সংজ্ঞা\n\n২। বিষয় ...।\n\n## দ্বিতীয় অধ্যায়\n\n## তহবিল\n\n### তহবিল গঠন\n\n[^3][৩। তহবিল ...।\n\n"
            "### তহবিল ব্যবস্থাপনা\n\n৩ক। সংযোজিত ...।\n\n### [বিলুপ্ত]\n\n[^4][***]\n\n### বিধি\n\n৫ । সরকার ...।\n\n"
            "## Publisher footnotes\n\n[^3]: সংশোধিত\n")
    lines, chunks, whole = _layout(body)
    assert not whole
    got = [(c["path"], c.get("label_raw"), c.get("context")) for c in chunks]
    assert got == [(["pre"], None, []), (["sec:1"], "১।", ["chap:i"]), (["sec:2"], "২।", ["chap:i"]),
                   (["sec:3"], "৩।", ["chap:ii"]), (["sec:3ক"], "৩ক।", ["chap:ii"]), (["omitted:1"], None, ["chap:ii"]),
                   (["sec:5"], "৫ ।", ["chap:ii"]), (["footnote"], None, [])]
    for c in chunks:                       # chapter lines stay outside every chunk (division heading leaves)
        assert not any(lines[i].startswith("## ") and "অধ্যায়" in unicodedata.normalize("NFC", lines[i])
                       for i in range(c["a"], c["b"]) if c["path"] != ["footnote"])
    sec1 = chunks[1]
    assert lines[sec1["a"]].startswith("### ") and sec1["caption"] == sec1["a"]


def test_uncaptioned_numbers_alone_do_not_split():
    body = "১। এই আইন ...।\n\n২। ইহা ...।\n\n৩। ...।\n"
    lines, chunks, whole = _layout(body)
    assert whole and [c["path"] for c in chunks] == [["text"]]


def test_one_section_is_no_series():
    body = "### সংক্ষিপ্ত শিরোনাম\n\n১। এই আইন ...।\n"
    lines, chunks, whole = _layout(body)
    assert whole and [c["path"] for c in chunks] == [["text"]]


def test_schedule_after_the_last_section_only():
    body = ("### প্রথম\n\n১। ... তফসিল ...।\n\n### দ্বিতীয়\n\n২। ...।\n\nতফসিল\n\n১। প্রথম দফা\n\n২। দ্বিতীয় দফা\n")
    lines, chunks, whole = _layout(body)
    assert [c["path"] for c in chunks] == [["pre"], ["sec:1"], ["sec:2"], ["sch:1"]]
