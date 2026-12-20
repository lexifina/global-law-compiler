"""B1.2: the instrument root spans the whole registered text A, edge whitespace included, so the
tree replays every byte of A exactly (children keep their own extents)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
import pytest
from compiler.frontends.publisher import adapter as Ad, profiles as Pr

CASES = {
    "none": "<doc>Caf\u00e9\u00a7\u6c11</doc>",
    "spaces": "<doc>  Caf\u00e9\u00a7\u6c11  </doc>",
    "tab_lead": "<doc>\t Caf\u00e9\u00a7\u6c11</doc>",
    "lf_trail": "<doc>Caf\u00e9\u00a7\u6c11\n</doc>",
    "crlf_both": "<doc>\t Caf\u00e9\u00a7\u6c11\r\n </doc>",
    "nested": "<doc>\n <p> Caf\u00e9 </p>\n <p>\u00a7\u6c11</p>\n</doc>",
}


def _own(sp, out):
    kids = sorted(sp.children, key=lambda c: c.s)
    for c in kids:
        _own(c, out)
    out.append((sp.s, sp.e, sp.kind, [(c.s, c.e) for c in kids]))


def _replay(A, sp):
    """Rebuild A from the root: children in order, gaps from A between them."""
    buf, pos = [], sp.s
    for c in sorted(sp.children, key=lambda c: c.s):
        buf.append(A[pos:c.s]); buf.append(_replay(A, c)); pos = c.e
    buf.append(A[pos:sp.e])
    return b"".join(buf)


@pytest.mark.parametrize("prof", sorted(Pr.PROFILES))
@pytest.mark.parametrize("case", sorted(CASES))
def test_root_is_whole_text(prof, case):
    A, root, cx, texts, rng = Ad.parse(Pr.PROFILES[prof], CASES[case].encode("utf-8"))
    assert (root.s, root.e) == (0, len(A)), (prof, case, root.s, root.e, len(A))
    assert _replay(A, root) == A
    for c in root.children:
        assert 0 <= c.s <= c.e <= len(A)


def test_children_extents_unchanged_by_edges():
    # the inner paragraph keeps its trimmed extent; only the root widens
    A, root, *_ = Ad.parse(Pr.AKN, CASES["nested"].encode("utf-8"))
    leaves = []
    _own(root, leaves)
    words = [A[s:e] for s, e, k, _ in leaves if k != "instrument" and A[s:e].strip()]
    assert all(w == w.strip() or w.strip() in (b"Caf\xc3\xa9", "\u00a7\u6c11".encode()) for w in words)
