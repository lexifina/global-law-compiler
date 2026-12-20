"""Parallel language texts, annex starts and misread headings in UN treaty PDFs (adapter 0.2)."""
from test_un_pdf import _build, _nodes, _checks_ok
from compiler.frontends.un_pdf import adapter

EN = "The parties shall apply this agreement from the first day of the year and the other party."
FR = "Les parties appliquent cet accord à compter du premier jour de l'année et de la partie."


def pg(*lines):
    return ("\n".join(lines) + "\n").encode()


def test_alternating_texts_two_divisions():
    raw = b"\f".join([pg("Article 1", EN, "Article 2", EN), pg("Article premier", FR, "Article 2", FR),
                      pg("Article 3", EN, "Article 4", EN), pg("Article 3", FR, "Article 4", FR)]) + b"\f"
    b, st = _build([("t1", "a/t1.pdf", raw, b"%PDF-t1")])
    prov = [n for n in _nodes(b) if n["kind"] == "provision"]
    assert st[0]["provisions"] == 8
    divs = [n for n in _nodes(b) if n["kind"] == "division"]
    assert len(divs) == 2
    for d in divs:
        kids = [n for n in prov if n["parent_key"] == d["node_key"]]
        assert [n["ext"]["number"] for n in kids] == [1, 2, 3, 4]
    for n in prov:
        assert all(s[2] > s[1] for s in n["segments"])
        assert n["quality"] == "print_derived"
    _checks_ok(b)


def test_annex_after_last_article_is_unparsed():
    raw = b"\f".join([pg("Article 1", EN, "Article 2", EN), pg("ANNEX", "SCHEDULE II TO ANNEX", EN)]) + b"\f"
    b, st = _build([("t2", "a/t2.pdf", raw, b"%PDF-t2")])
    prov = [n for n in _nodes(b) if n["kind"] == "provision"]
    assert [n["ext"]["page"] for n in prov] == [[1, 1], [1, 1]]
    un = [n for n in _nodes(b) if n["kind"] == "unparsed"]
    # each annex or schedule start begins its own unparsed node
    assert len(un) == 2 and all(n["ext"]["page"] == [2, 2] and n["ext"]["reason"].startswith("annex") for n in un)
    _checks_ok(b)


def test_misread_heading_only_as_next_number():
    data = pg("Article 1", EN, "Article 2", EN, "ARTlCLE 3", EN, "ARTlCLE 7", EN).replace(b"\n", b"\n")
    H = adapter.headings(data, lambda s: False)
    assert [h[2] for h in H] == [1, 2, 3]
    data = pg("Article I", EN, "Article H", EN)
    assert [h[2] for h in adapter.headings(data, lambda s: False)] == [1, 2]
    data = pg("Article I", EN, "Article III", EN, "Article H", EN)
    assert [h[2] for h in adapter.headings(data, lambda s: False)] == [1, 3]


def test_single_heading_gives_shallow_tree():
    raw = pg("Article 1", EN) + b"\f" + pg(EN) + b"\f"
    b, st = _build([("t3", "a/t3.pdf", raw, b"%PDF-t3")])
    assert st[0].get("shallow") and st[0]["provisions"] == 0
    _checks_ok(b)
