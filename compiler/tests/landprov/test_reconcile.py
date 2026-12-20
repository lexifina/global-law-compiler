"""C08 reconciliation of whole-text acts: index pieces that are not provisions of the act are explained
only per measured row; anything unclassified, or a tree that leaves text outside its nodes, stays strict."""
from compiler.frontends.landprov import reconcile as R

TEXT = "\n".join([
    "## An Act", "", "To amend the Tariff Act.", "",
    "## CHAIRMAN OF THE COMMISSION.", "",
    "Paragraph (3)(A) of section 330(c) of the Tariff Act of 1930 is amended to read as follows: \u201c(3) text.\u201d.", "",
    "## Conforming amendment.\u2014", "",
    "Paragraph (3)(C) of section 330(c) of such Act is amended by striking the last sentence.", "",
    "Township 6 South, Range 1 East", "", "Section 13: All,", "",
    "Paragraph (1) does not apply with respect to a regulation.", ""])


def rows(*extra):
    r = [dict(path=["pre"], label_raw=None, text="To amend", line_start=1),
         dict(path=["par:3"], label_raw="Paragraph (3)", text="(A) of section 330(c) of the Tariff Act of 1930 is amended",
              line_start=7),
         dict(path=["par:3"], label_raw="Paragraph (3)", text="(C) of section 330(c) of such Act is amended by striking",
              line_start=11),
         dict(path=["sec:13"], label_raw="Section 13", text=": All,", line_start=15),
         dict(path=["par:1"], label_raw="Paragraph (1)", text="does not apply with respect to a regulation.",
              line_start=17)]
    return r + list(extra)


def test_classes():
    L = TEXT.split("\n")
    assert [R.classify(r, L) for r in rows()] == ["nonbody", "amendment_instruction", "amendment_instruction",
                                                  "land_description", "reference_in_sentence"]


def test_explained_when_all_rows_classified_and_text_whole():
    rec = R.reconcile("a", 5, 1, 1, rows(), TEXT, True)
    assert rec["explained"] and "2 amendment instruction" in rec["explanation"]
    assert rec["classes"] == {"amendment_instruction": 2, "land_description": 1, "reference_in_sentence": 1}


def test_strict_when_a_row_is_unclassified():
    odd = dict(path=["sec:2"], label_raw="Section 2", text="The Secretary shall publish a report.", line_start=5)
    rec = R.reconcile("a", 6, 1, 1, rows(odd), TEXT, True)
    assert not rec["explained"] and rec["explanation"] is None and rec["classes"]["other"] == 1


def test_strict_when_text_not_held_whole():
    assert not R.reconcile("a", 5, 1, 1, rows(), TEXT, False)["explained"]


def test_uncovered_bytes():
    A = b"abc\n\ndef\n"
    nodes = [dict(parent_key=None, segments=[["t", 0, 9, None]]), dict(parent_key="r", segments=[["t", 0, 3, None]])]
    assert R.uncovered(nodes, "t", A) == 3
    nodes.append(dict(parent_key="r", segments=[["t", 5, 9, None]]))
    assert R.uncovered(nodes, "t", A) == 0


def test_explain_whole_with_contents_list():
    """A whole-text folder also holds index.txt (metadata): the explanation must still be reached."""
    from compiler.frontends.landprov import adapter, run
    from glcv import keys
    unit = dict(unit="2:t", holding="2:t", licence="L", retrieved_from="https://example.invalid", commit="c",
                observed_on="2026-12-01")
    files = {"text.md": TEXT.encode("utf-8"), "index.txt": b"text.md\n"}
    row = dict(unit="2:t", act_id="a/pl-1-1", corpus_path="a/pl-1-1", stated=5, stated_pre=1, files=1,
               official_url="https://example.invalid/a", title="An Act")
    one = adapter.build_act(unit, row, files, None, "t")
    run._explain_whole(one, row, files, rows())
    ia = one["index_act"][0]
    assert one["_stats"].get("c08_classes"), one["_stats"]
    assert "not provisions of this act" in (ia.get("explanation") or ""), ia
