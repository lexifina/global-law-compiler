from compiler.tests.landact.test_adapter import bundle, rec


def test_orphan_explanation_resets_chapter_stack():
    text = ("# Regeling\n\nHOOFDSTUK 5 ALGEMEEN\n\n## Section 15\n\nArtikel 15 Begrippen\n\nTekst.\n\nHOOFDSTUK 6 SLOTBEPALINGEN\n\n"
            "## Section 16\n\nArtikel 16 Inwerkingtreding\n\nTekst.\n\n"
            "## Section 17\n\nArtikel 17 intrekking\n\nTekst.\n\n"
            "## Section 18\n\nArtikel 18 citeertitel\n\nTekst.\n\n"
            "## Toelichting (nota-toelichting)\n\nToelichting\n\n"
            "Hoofdstuk 1 Algemene toelichting\n\nInleiding\n\nTekst.\n\n"
            "Hoofdstuk 2 Artikelsgewijze toelichting\n\nArtikel 1 / begrippen\n\nTekst.\n\n"
            "Artikel 2 / bereik\n\nTekst.\n\nArtikel 3 / Inwerkingtreding\n\nTekst.").encode()
    b, _ = bundle([(rec("regeling", "l:nl-local-cvdr"), text)])
    divs = [n for n in b.rows("node") if n["kind"] == "division"]
    start = text.index(b"Toelichting\n")
    intro, = [n for n in divs if n["segments"][0][1] == start]
    assert all(n["segments"][0][2] <= start for n in divs if n["segments"][0][1] < start)
    assert intro["segments"][0][2] == len(text)
