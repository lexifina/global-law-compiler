"""PORT1: per-country switch list of the courts family (ports.py) is applied at import and gates only its countries."""
from compiler.frontends.courts import adapter, ports


def test_ported_countries_are_switched_on():
    for name, ccs in ports.PORTS.items():
        assert set(ccs) <= getattr(adapter, name), name
    ports.apply(adapter)   # idempotent
    assert "pt" in adapter.LABEL_JOIN and "de" not in adapter.LABEL_JOIN


def test_pt_number_alone_opens_its_paragraph():
    # pt-stj (PORT1 sample, main 664ebe29): "I." printed alone above the paragraph it numbers
    t = "Código Civil.\n\nI.\n\nCom base nos fundamentos invocados, entende-se que o conceito de sessão.\n\n1.1.\n\n1.\n\nII\n"
    a = t.index("I.\n"); x = t.index("Com base"); y = t.index("\n\n1.1.")
    p = t.index("1.1."); q = t.index("\n\n1.\n") + 2
    pieces = [(0, 13, "paragraph"), (a, a + 2, "paragraph"), (x, y, "paragraph"), (p, p + 4, "paragraph"),
              (q, q + 2, "paragraph")]
    out = adapter._join_labels(t, pieces, "pt-stj")
    assert (a, y, "paragraph") in out                                  # number + its text: one paragraph
    assert (p, p + 4, "paragraph") in out and (q, q + 2, "paragraph") in out   # a number before a number stays
