"""B1.4 and B1.7 cases of the 40478b0 review: division headings inside an article run, a title page of
the next language text, a cross-reference line that reads as a heading, and a declared list of articles."""
from compiler.frontends.un_pdf import adapter

EN = "The Parties shall apply the provisions of this instrument to all of their territories and the measures.\n"
FR = "Les Parties appliquent les dispositions de la présente convention dans les territoires et aux mesures.\n"
ES = "Las Partes aplican las disposiciones del presente convenio en los territorios y por las medidas del Consejo.\n"


def plan(pages):
    data, pm, pos = b"", [], 0
    for i, t in enumerate(pages, 1):
        b = t.encode()
        pm.append([i, pos, pos + len(b)])
        data += b
        pos += len(b)
    pieces = adapter.plan(data, pm)
    assert b"".join(data[a:z] for _, a, z, _, _ in pieces) == data   # gap-free, in order
    assert all(p[2] == q[1] for p, q in zip(pieces, pieces[1:]))
    return data, pieces


def text_of(data, kind, pieces):
    return [data[a:z].decode() for k, a, z, _, _ in pieces if k == kind]


def test_upper_case_section_heading_ends_the_article():
    t = ("Article 2\n" + FR + "\n        SECTION V.    FRAIS\n\n\n          Article 3\n" + FR +
         "\n\n            CHAPITRE VI\n\n         MESURES D'APPLICATION\n\n\n   Article 4\n" + FR)
    data, P = plan(["Article 1\n" + FR * 3, t])
    prov = text_of(data, "provision", P)
    assert [p.split("\n")[0].strip() for p in prov] == ["Article 1", "Article 2", "Article 3", "Article 4"]
    assert not any("SECTION" in p or "CHAPITRE" in p for p in prov)
    heads = text_of(data, "heading", P)
    assert [h.split()[0] for h in heads] == ["SECTION", "CHAPITRE"]
    assert all(r == P[0][4] for k, a, z, i, r in P if k == "heading")   # inside the same run


def test_division_heading_before_article_one_stays_front_matter():
    data, P = plan(["CHAPTER I\n\nGENERAL\n\nArticle 1\n" + EN + "Article 2\n" + EN])
    assert [k for k, *_ in P] == ["note", "provision", "provision"]


def test_cross_reference_section_in_running_text_is_not_a_heading():
    data, P = plan(["Article 1\n" + EN + "as provided in\nSECTION 2\n" + EN + "Article 2\n" + EN])
    assert "heading" not in [k for k, *_ in P]


def test_title_page_of_next_language_text_is_not_annex_of_the_previous():
    p1 = "Article 1\n" + FR * 2 + "Article 2\n" + FR * 2 + "EN FOI DE QUOI les soussignés ont signé.\n"
    p2 = "C O N V E N I O  I N T E R N A C I O N A L\n\n   NACIONES UNIDAS 2015\n"
    p3 = "Capítulo I\n  Objetivos generales\n  Artículo 1\n" + ES * 2 + "  Artículo 2\n" + ES * 2
    data, P = plan([p1, p2, p3])
    title = data.index(b"C O N V E N I O")
    piece = [p for p in P if p[1] <= title < p[2]][0]
    assert piece[0] == "note" and piece[4] == [p for p in P if p[0] == "provision"][-1][4]
    assert piece[1] == title


def test_cross_reference_article_line_is_not_a_heading():
    en = ("Article 3\n" + EN + "Article 4\n" + EN + "                                Article 5\n"
          "     Each of the contracting Governments shall undertake to maintain\n"
          "and operate the equipment installed on its territory and provided under\nArticle 4.\n"
          "                                Article 6\n" + EN)
    fr = "Article 1\n" + FR + "Article 2\n" + FR + "Article 3\n" + FR
    data, P = plan(["Article 1\n" + EN + "Article 2\n" + EN, fr, en])
    labels = [(i[0], i[1]) for k, a, z, i, r in P if k == "provision"]
    assert labels.count(("Article 4", 4)) == 1
    art5 = [data[a:z].decode() for k, a, z, i, r in P if k == "provision" and i[1] == 5][0]
    assert art5.rstrip().endswith("provided under\nArticle 4.")


def declared(intro, n=10, after="2. In reply.\n", body=" That the Parties shall apply the terms of the provision."):
    body = "".join(f" {i}.   {body}\n" for i in range(1, n + 1))
    return intro + "\n" + body + "         M.A.        G.W.F.\n\n\n      The delegation submitted this proposal.\n" + after


def test_declared_list_of_articles():
    en = declared("recommendations for a modus vivendi composed of ten\narticles the text of which is as follows")
    fr = declared("des recommandations relatives à un modus vivendi en dix\narticles dont la teneur est reproduite ci-dessous :",
                  after="La délégation a soumis cette proposition.\n", body="Que les Parties appliquent les dispositions de la présente convention.")
    data, P = plan([en, fr])
    prov = [(i[0], i[1], r) for k, a, z, i, r in P if k == "provision"]
    assert [p[1] for p in prov] == list(range(1, 11)) * 2
    assert prov[0][0] == "1." and prov[0][2] != prov[10][2]
    last = [data[a:z].decode() for k, a, z, i, r in P if k == "provision"][9]
    assert "delegation submitted" not in last
    at = data.index(b"The delegation")
    tail = [p for p in P if p[1] <= at < p[2]]
    assert len(tail) == 1 and tail[0][0] == "unparsed" and tail[0][3] == "after_list"


def test_declared_count_must_match_the_numbered_lines():
    data, P = plan([declared("a modus vivendi composed of ten\narticles as follows", 8, "")])
    assert "provision" not in [k for k, *_ in P]
    data, P = plan([declared("Items to be discussed:")])
    assert "provision" not in [k for k, *_ in P]


def test_build_with_division_heading_and_declared_list_passes_checks():
    from test_un_pdf import _build, _checks_ok, _nodes
    FRB = FR.encode()
    raw1 = (b"Article 1\n" + FRB * 3 + b"\f" + b"Article 2\n" + FRB + b"\n        SECTION V.    FRAIS\n\n\n"
            b"          Article 3\n" + FRB + b"\f")
    raw2 = declared("recommendations for a modus vivendi composed of ten\narticles the text of which is as follows").encode() + b"\f"
    b, st = _build([("d1", "a/d1.pdf", raw1, b"%PDF-d1"), ("d2", "a/d2.pdf", raw2, b"%PDF-d2")])
    n1 = _nodes(b, st[0]["tree_id"])
    assert [n["label_raw"] for n in n1 if n["kind"] == "provision"] == ["Article 1", "Article 2", "Article 3"]
    assert [n["kind"] for n in n1].count("heading") == 1
    n2 = [n for n in _nodes(b, st[1]["tree_id"]) if n["kind"] == "provision"]
    assert [n["label_raw"] for n in n2] == [f"{i}." for i in range(1, 11)]
    assert all(n["ext"].get("declared_count") == 10 for n in n2)
    _checks_ok(b)
