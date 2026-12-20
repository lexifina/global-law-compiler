"""Lines between two articles that belong to neither (synthetic copies shaped like held texts): a lone page number
printed between pages of a Vietnamese gazette text is furniture; a short unnumbered Spanish heading line before the
next article is a heading, not part of the article before it (B1.4 spots VN nghi-dinh, MX decreto)."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass   # noqa: F401

VN = ("# NGHỊ ĐỊNH\n\nQuy định về hoạt động triển lãm\n\n"
      "## Điều 1. Phạm vi điều chỉnh\n\nNghị định này quy định về hoạt động triển lãm tại Việt Nam.\n\n"
      "## Điều 2. Đối tượng áp dụng\n\nNghị định này áp dụng đối với tổ chức, cá nhân tham gia triển lãm.\n\n4\n\n\n"
      "## Điều 3. Giải thích từ ngữ\n\nTrong Nghị định này, các từ ngữ dưới đây được hiểu như sau.\n")
MX = ("DECRETO que establece las disposiciones para el otorgamiento de aguinaldo.\n\n"
      "  Del objeto y ámbito de aplicación institucional\n \n"
      "  Artículo Primero.- El presente Decreto tiene por objeto establecer las disposiciones.\n"
      "  Artículo Segundo.- Los poderes Legislativo y Judicial podrán aplicar este Decreto.\n"
      "  De las disposiciones administrativas\n \n"
      "  Artículo Tercero.- La Secretaría queda facultada para interpretar el presente Decreto.\n")


def _txt(A, n):
    return A[n["segments"][0][1]:n["segments"][0][2]].decode()


def _tree(t, rid, unit):
    A = t.encode()
    b, [(tid, st)] = bundle([(rec(rid, unit=unit), A)])
    return A, b, b.rows("node")


def test_vn_lone_page_number_is_furniture():
    A, b, nodes = _tree(VN, "vnp1", "2:vn-congbao-secondary")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert len(prov) == 3
    d2 = next(p for p in prov if _txt(A, p).startswith("## Điều 2"))
    assert _txt(A, d2).rstrip().endswith("triển lãm.")
    assert any(n["kind"] == "furniture" and _txt(A, n).strip() == "4" for n in nodes)
    all_pass(b)


def test_mx_unnumbered_heading_before_article():
    A, b, nodes = _tree(MX, "mxh1", "2:mx-dof")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert len(prov) == 3
    assert not any("De las disposiciones" in _txt(A, p) for p in prov)
    h = [n for n in nodes if n["kind"] == "heading" and "De las disposiciones" in _txt(A, n)]
    assert len(h) == 1 and h[0]["ext"]["role"] == "unnumbered_heading"
    all_pass(b)


def test_page_number_inside_text_kept():
    t = VN.replace("triển lãm.\n\n4\n\n\n", "triển lãm theo khoản\n4\n\n\n")
    A, b, nodes = _tree(t, "vnp2", "2:vn-congbao-secondary")
    assert not any(n["kind"] == "furniture" and _txt(A, n).strip() == "4" for n in nodes)


def test_es_division_line_joins_heading():
    t = ("DECRETO que aprueba el reglamento.\n\n"
         "  Artículo 3.- De la obligación de transparencia. Todos los actos se publicarán.\n\n"
         "                 Párrafo 2°\n"
         "          Del llamado a concurso y de los proyectos de emergencia\n\n"
         "  Artículo 4.- Del llamado a concurso. El Servicio llamará a concurso.\n")
    A, b, nodes = _tree(t, "clh1", "2:cl-diario-oficial")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert len(prov) == 2
    assert not any("Párrafo" in _txt(A, p) for p in prov)
    h = [n for n in nodes if n["kind"] == "heading" and "Del llamado" in _txt(A, n)]
    assert len(h) == 1 and _txt(A, h[0]).strip().startswith("Párrafo 2°")
    all_pass(b)


def test_plain_section_signs_under_markdown_parts():
    """'## Teil' headings over plain numbered section-sign lines: each section is a provision (FLAG-10257)."""
    t = "# Gesetz\n\n" + "".join(f"## Teil {j}\n\nText.\n\n" for j in range(2))
    for i in range(1, 6):
        t += f"\u00a7 {i}  Geltungsbereich.\n\n    (1) Text.\n\n"
    A, b, nodes = _tree(t, "dep1", "2:de-bgbl")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert len(prov) == 5
    assert all(_txt(A, p).startswith(f"\u00a7 {i} ") for i, p in enumerate(prov, 1))
    all_pass(b)


def test_cited_section_signs_stay_inside():
    """Section-sign lines that do not form one rising series from 1 are not split out."""
    t = ("# Gesetz\n\n## Teil 1\n\nText.\n\n## Teil 2\n\nText.\n\n## Teil 3\n\n"
         "\u00a7 7  gilt entsprechend.\n\n\u00a7 3  bleibt unber\u00fchrt.\n\n")
    A, b, nodes = _tree(t, "dep2", "2:de-bgbl")
    assert not any(_txt(A, n).startswith("\u00a7 7") for n in nodes if n["kind"] == "provision")


def test_run_on_article_series_after_enacting_line():
    """'Article premier :' after 'Arr\u00eate :', then 'Article 2 :' and 'Article 3 :' run on after a table line and a
    sentence (cg order-1279-fr): one rising series, each article a provision."""
    t = ("ARR\u00caT\u00c9 n\u00b0 1279 du 23 mai 2025\n\nVu la Constitution ;\nArr\u00eate :\n"
         "Article premier : Il est accord\u00e9 \u00e0 l\u2019institut l\u2019accr\u00e9ditation du dipl\u00f4me suivant :\n\n"
         "Dipl\u00f4me Mention Niveau\nBAC + 5\n2. Management des risques maritimes et\nFluviaux.\n"
         "Article 2 : Les programmes de formation accr\u00e9dit\u00e9s de l\u2019institut des hautes \u00e9tudes maritimes sont "
         "\u00e9valu\u00e9s tous les cinq ans.\n"
         "Article 3 : Les programmes accr\u00e9dit\u00e9s de l\u2019institut des hautes \u00e9tudes maritimes et fluviales font "
         "l\u2019objet d\u2019un suivi.\nFait \u00e0 Brazzaville, le 23 mai 2025\n")
    A, b, nodes = _tree(t, "cg1", "2:cg-congo-brazzaville-sgg-gazette-secondary-2025-2025-wlr-r2-et")
    prov = [_txt(A, n) for n in nodes if n["kind"] == "provision"]
    assert [x.split(" :")[0] for x in prov] == ["Article premier", "Article 2", "Article 3"]
    all_pass(b)


def test_article_reference_after_sentence_stays_inside():
    """A lower-case word after 'Article 2 :' on a run-on line is a reference, not a provision head."""
    t = ("Arr\u00eate :\nArticle premier : Le texte vise les dispositions de la loi ainsi que\n"
         "Article 2 : de la loi n\u00b0 5 du 5 mars 2025 relative aux attributions du ministre de l\u2019enseignement sup\u00e9rieur.\n")
    A, b, nodes = _tree(t, "cg2", "2:cg-congo-brazzaville-sgg-gazette-secondary-2025-2025-wlr-r2-et")
    prov = [_txt(A, n) for n in nodes if n["kind"] == "provision"]
    assert not any(x.startswith("Article 2") for x in prov)


def test_wrapped_contents_entry_is_not_a_section():
    """A 'SECTION 3' line between two dotted contents entries is a contents entry, not a provision."""
    t = ("Regulation\n\nContents\n   ORO.FC.240 Operation on more than one type ........................\n"
         "   SECTION 3 \u2013 Additional requirements for commercial operations\n"
         "   referred to in ORO.FC.005(b)(1) and (2) ........................\n\n"
         "Section 1 \u2014 Skill retention.\n\nText.\n\nSection 2 \u2014 Equivalency of approaches.\n\nText.\n")
    A, b, nodes = _tree(t, "mv1", "2:mv-legacy-gazette-secondary-03")
    prov = [_txt(A, n).strip() for n in nodes if n["kind"] == "provision"]
    assert [x[:9] for x in prov] == ["Section 1", "Section 2"]

