from compiler.frontends.fmx.marks import pis, pairs, pair_detail

O = b'<?CLG.MDFO ID="%s"?>'
C = b'<?CLG.MDFC IDREF="%s"?>'


def _d(*parts):
    return pair_detail(pis(b"<A>" + b"".join(parts) + b"</A>"))


def test_sequential_reuse_pairs():
    d = _d(O % b"a", C % b"a", O % b"a", C % b"a")
    assert len(d["spans"]) == 2 and not d["ambiguous"] and not d["orphan_close"]


def test_duplicate_open_withheld():
    d = _d(O % b"a", O % b"a", C % b"a")
    assert d["spans"] == [] and d["ambiguous"][0]["id"] == "a" and len(d["ambiguous"][0]["opens"]) == 2


def test_orphans_conserved():
    d = _d(C % b"x", O % b"y")
    assert d["orphan_close"] and d["orphan_open"]
    s, u = pairs(pis(b"<A>" + C % b"x" + O % b"y" + b"</A>"))
    assert s == [] and u == 2


def test_pi_in_comment_ignored():
    assert pis(b"<A><!-- <?CLG.MDFO ID='a'?> --></A>") == []
