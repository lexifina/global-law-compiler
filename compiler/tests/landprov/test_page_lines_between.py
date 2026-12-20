"""F8: page lines between the children of a landprov provision become furniture children in text order (TR council
decisions: "... yapılması" / "-2-" / "(2) Belediye ..."), with the siblings after them re-keyed by occurrence path."""
from compiler.frontends.landprov import adapter as LA


class _Keys:
    @staticmethod
    def node_key(tid, path):
        return "n:" + ".".join(str(x) for x in path)


PAD = "Komisyonumuzca yapılan inceleme sonucunda; 5216 sayılı Büyükşehir Belediyesi Kanunu uyarınca karar verildi " * 3


def _tree(label):
    lines = [PAD + "ve", "(1) Birinci fıkra " + PAD, "-2-", "(2) İkinci fıkra " + PAD, "a) bent " + PAD, "Son söz " + PAD]
    A = "\n".join(lines).encode()
    at = lambda t: A.index(t.encode())
    T = LA.Tree(_Keys, "t")
    root = T.add("instrument", None, "h", 0, len(A))
    prov = T.add("provision", root, "h", 0, len(A), label_raw=label)
    p1 = T.add("paragraph", prov, "h", at("(1)"), at("-2-") - 1)
    p2 = T.add("paragraph", prov, "h", at("(2)"), at("Son söz") - 1)
    T.add("point", p2, "h", at("a) bent"), at("Son söz") - 1)
    return T, A, prov, p1, p2


def test_page_line_between_children_is_furniture_in_text_order():
    for label in ("1.", None):          # numbered, or a file held whole: "-2-" is an explicit page line
        T, A, prov, p1, p2 = _tree(label)
        assert LA._furniture_between(T, [("a.md", A, "h")]) == 1
        kids = sorted((n for n in T.nodes if n["parent_key"] == prov["node_key"]), key=lambda n: n["ord"])
        assert [n["kind"] for n in kids] == ["paragraph", "furniture", "paragraph"]
        f = kids[1]
        assert A[f["segments"][0][1]:f["segments"][0][2]] == b"-2-" and f["ext"]["role"] == "folio"
        for n in T.nodes:                   # every key is its occurrence path again, parents follow
            assert n["node_key"] == _Keys.node_key("t", n["_p"])
        point = next(n for n in T.nodes if n["kind"] == "point")
        assert point["parent_key"] == p2["node_key"] == "n:1.3" and point["node_key"] == "n:1.3.1"
        assert T.nxt[p2["node_key"]] == 1 and T.nxt[prov["node_key"]] == 3


def test_line_inside_a_child_or_at_the_edge_stays():
    T, A, prov, p1, p2 = _tree("1.")
    p1["segments"][0][2] = A.index(b"(2)") - 1      # the first paragraph now holds the page line itself
    assert LA._furniture_between(T, [("a.md", A, "h")]) == 0
