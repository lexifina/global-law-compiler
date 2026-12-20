"""Unparsed pieces carry a reason code; restarts, other streams and blank or unread pages are told apart."""
import pytest

EN = "The parties shall apply this agreement from the first day of the year and the other party.\n"
FR = "Les parties appliquent cet accord à compter du premier jour de l\x27année et de la partie.\n"


def _plan(pages):
    from compiler.frontends.un_pdf import adapter, extract
    ex = extract.split(("\f".join(pages) + "\f").encode())
    return ex, adapter.plan(ex["text"], ex["page_map"])


def _kinds(parts):
    return [(k, d[1] if k == "provision" else d) for k, s, e, d, r in parts]


def test_reason_codes_are_known():
    from compiler.frontends.un_pdf import adapter
    assert set(adapter.UNPARSED_REASONS) == {"annex", "after_unread", "stream_unresolved", "no_open_run", "closing", "after_list", "division_text", "column_interleave", "unowned", "missing_number"}


def test_text_after_unread_page():
    ex, parts = _plan(["Article 1\n" + EN + "Article 2\n" + EN, "12\n", EN + EN, "Article 3\n" + EN])
    assert _kinds(parts) == [("provision", 1), ("provision", 2), ("furniture", [2]),
                             ("unparsed", "after_unread"), ("provision", 3)]


def test_annex_until_next_heading():
    ex, parts = _plan(["Article 1\n" + EN + "Article 2\n" + EN, "ANNEX\n" + EN + EN, "Article 3\n" + EN])
    assert _kinds(parts) == [("provision", 1), ("provision", 2), ("unparsed", "annex"), ("provision", 3)]


def test_blank_page_is_not_unread():
    ex, parts = _plan(["Article 1\n" + EN, "   \n", "Article 2\n" + EN])
    assert ex["blank"] == [2]
    assert _kinds(parts) == [("provision", 1), ("provision", 2)]
    assert not any(k in ("unparsed", "furniture") for k, *_ in parts)


def test_same_stream_restart_opens_new_run():
    ex, parts = _plan(["Article 1\n" + EN + "Article 2\n" + EN, "Article 1\n" + EN + "Article 2\n" + EN])
    assert _kinds(parts) == [("provision", 1), ("provision", 2), ("provision", 1), ("provision", 2)]
    runs = [r for *_, r in parts]
    assert runs[0] == runs[1] and runs[2] == runs[3] and runs[0] != runs[2]
    assert not any(k == "unparsed" for k, *_ in parts)


def test_other_stream_is_not_unparsed():
    ex, parts = _plan(["Article 1\n" + EN + "Article 2\n" + EN, "Article premier\n" + FR + "Article 2\n" + FR])
    assert _kinds(parts) == [("provision", 1), ("provision", 2), ("provision", 1), ("provision", 2)]
    assert not any(k == "unparsed" for k, *_ in parts)


def test_pieces_tile_text():
    for pages in (["Article 1\n" + EN, "12\n", EN, "Article 2\n" + EN],
                  ["Article 1\n" + EN, "ANNEX\n" + EN, "Article 2\n" + EN]):
        ex, parts = _plan(pages)
        assert parts[0][1] == 0 and parts[-1][2] == len(ex["text"])
        assert all(a[2] == b[1] for a, b in zip(parts, parts[1:]))
