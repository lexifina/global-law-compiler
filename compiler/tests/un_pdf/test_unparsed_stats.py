"""Stat reason counts add up to the unparsed count, also when a tree falls back to shallow."""
from compiler.frontends.un_pdf import adapter
from glcv import keys


def _stat(txt):
    rows = {}
    ex = dict(text=txt, page_map=[[1, 0, len(txt)]], blank=[], pages=1, stream_pages=1,
              raw_sha256=adapter.sha(txt), replaced=0)
    rec = dict(id="unts-ii-9", path="test.pdf", official_url="https://example.invalid/")
    _, st = adapter.emit(rows, rec, b"test", keys, "r", ex=ex)
    return rows, st


def _check(st):
    assert sum(v for k, v in st.items() if k.startswith("unparsed_")) == st["unparsed"]


def test_shallow_has_no_stale_reasons():
    txt = b"Preamble text of the instrument.\nANNEX\nSchedule of tariffs and other matter.\n"
    rows, st = _stat(txt)
    assert st["provisions"] == 0 and st.get("shallow")
    _check(st)


def test_run_counts_add_up():
    txt = b"".join(b"Article %d\nThe parties shall apply this agreement.\n" % i for i in range(1, 4))
    txt += b"ANNEX\nList of goods.\n"
    rows, st = _stat(txt)
    assert st["provisions"] == 3
    _check(st)
    assert st["unparsed"] == sum(1 for n in rows["node"] if n["kind"] == "unparsed"
                                 and n.get("quality") == "parse_partial")
