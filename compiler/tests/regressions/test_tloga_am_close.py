"""Dated execution lines are distinct from the last numbered item."""
import pytest

BODY = "Հոդված 1.\n1․ Կարգը հաստատել։\n"
TAIL = "ՎԱՐՉԱՊԵՏ       Ա. Ա.\n\nԵրևան\n\n" + " " * 70 + "08.01.2024\n"


@pytest.mark.parametrize("end", [TAIL, TAIL.replace("\n\n", "\n")])
def test_execution_owner(end):
    pytest.importorskip("pyarrow")
    parser = pytest.importorskip("compiler.frontends.scripts.b1")
    out = {"tree": []}
    rec = dict(act=1, unit="armenia-law", gid="hy-Armn/1", file="case.md")
    raw = (BODY + end).encode()
    marks = parser.read_marks(rec["gid"], raw, rec["unit"], rec["file"])
    parser.nodes(out, "t:" + "a" * 64, raw, parser.sha(raw), marks, rec, "w:test")
    def owners(token):
        at = raw.index(token.encode())
        return [n["kind"] for n in out["node"] for _, a, b, *_ in n["segments"]
                if a <= at < b]
    if owners("Կարգը")[-1] not in ("paragraph", "provision"):
        pytest.fail("lost operative item")
    for token in ("ՎԱՐՉԱՊԵՏ", "Երևան", "08.01.2024"):
        assert owners(token)[-1] == "signature"


@pytest.mark.parametrize("end,owned,expect", [
    pytest.param(TAIL, False, True, marks=pytest.mark.xfail(reason="FLAG-10350", raises=AssertionError)),
    (TAIL, True, False), ("Երևան քաղաքի մասին։\n", False, False),
    ("Donné à Bruxelles, le 8 janvier 2024.\n", False, True),
])
def test_closing_screen(end, owned, expect):
    from compiler.tests.shared import absorb
    raw = (BODY + end).encode()
    cut = len(BODY.encode())
    rows = [dict(kind="provision", node_key="a", segments=[["b", 0, len(raw)]])]
    if owned:
        rows.append(dict(kind="signature", node_key="s", parent_key="a",
                         segments=[["b", cut, len(raw)]]))
    hits = absorb.scan_tree(rows, lambda _: raw)
    assert any(h.cls == "signature" and h.node_key == "a" and h.offset >= cut
               for h in hits) == expect
