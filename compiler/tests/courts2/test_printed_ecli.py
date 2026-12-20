"""FLAG-40155: a printed ECLI that runs past the grammar is never cut to a prefix (abstain)."""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "frontends")]
from courts2 import citepat


def spans(court, text):
    return [text[a:b] for t, a, b in citepat.find(court, text) if text[a:b].startswith("ECLI")]


def test_whole_token_kept():
    for c in ("br-tst", "hr-vsrh"):
        for head in ("vidi ", "理由 ", "المادة ٣ "):
            t = head + "ECLI:CZ:US:2024:17.1."
            assert spans(c, t) == ["ECLI:CZ:US:2024:17.1"], (c, head, spans(c, t))


def test_attached_ordinal_abstains():
    for c in ("br-tst", "hr-vsrh"):
        for end in ("Pl.US-st.17.2024.1", "17-st.2", "Pl.US-st.3.96.1", "17_x"):
            t = "vidi ECLI:CZ:US:2024:" + end + "."
            got = spans(c, t)
            assert got in ([], ["ECLI:CZ:US:2024:" + end]), (c, end, got)
            assert all(g == "ECLI:CZ:US:2024:" + end for g in got), (c, end, got)


def test_overlong_ordinal_abstains():
    for c in ("br-tst", "hr-vsrh"):
        t = "vidi ECLI:HR:VSRH:2020:" + "A" * 30 + " i dalje"
        assert spans(c, t) == [], (c, spans(c, t))
