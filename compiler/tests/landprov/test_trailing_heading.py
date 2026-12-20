"""An article file that ends with the next chapter's heading and title line (cr-gaceta article files): the
heading is its own heading node and the article's provision ends before it."""
UNIT = {"unit": "2:test-cr", "part": "nat2", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}

ART46 = ("Artículo 46.—En caso de renuncia al manejo de la caja chica la jefatura deberá realizar el arqueo.\n\n"
         "Así mismo, deberá remitir a Tesorería la liquidación total.\n\nCAPÍTULO VIII\n\nDisposiciones finales\n")


def _build(files):
    from compiler.frontends.landprov import adapter
    row = {"act_id": "reglamento/test/1", "corpus_path": "reglamento/test/1", "title": "t",
           "official_url": "https://example.invalid/a", "stated": 2, "stated_pre": 0, "single_file": False}
    return adapter.build_act(UNIT, row, files)


def test_trailing_chapter_heading_is_not_in_the_article():
    files = {"articulo-45.md": "Artículo 45.—El jefe podrá efectuar revisiones.\n".encode(),
             "articulo-46.md": ART46.encode()}
    out = _build(files)
    prov = [n for n in out["node"] if n["kind"] == "provision"]
    heads = [n for n in out["node"] if n["kind"] == "heading" and n["ext"].get("role") == "structural_heading_following"]
    assert len(prov) == 2 and len(heads) == 1
    p46 = [n for n in prov if n["ext"]["file"] == "articulo-46.md"][0]
    (pt, ps, pe, _), (ht, hs, he, _) = p46["segments"][0], heads[0]["segments"][0]
    assert pt == ht and pe <= hs
    t = out["_blobs"][ht]
    assert t[hs:he].decode().startswith("CAPÍTULO VIII")
    assert t[hs:he].decode().rstrip().endswith("Disposiciones finales")
    assert "CAPÍTULO" not in t[ps:pe].decode()


def test_article_without_trailing_heading_unchanged():
    files = {"articulo-1.md": "Artículo 1.—Texto del capítulo I y la sección.\n".encode()}
    out = _build(files)
    assert not [n for n in out["node"] if n["kind"] == "heading"]
    assert len([n for n in out["node"] if n["kind"] == "provision"]) == 1


AR118 = ("Artículo 118.- Faltas que afecten la ética: el incumplimiento de un deber legalmente impuesto.\n"
         "Sección V\nFaltas que afecten la Racionalidad y\nLegalidad en la actuación\n\n\n")
EU1 = ("# Article 1\n1. In order to further the attainment of the aims of the common agricultural policy.\n"
       "2. In applying this Regulation account shall be taken of the general policy.\nTITLE I\n"
       "Information and consultation\n")


def _heads(out):
    return [n for n in out["node"] if n["kind"] == "heading" and n["ext"].get("role") == "structural_heading_following"]


def _check_split(out, fname, head):
    prov = [n for n in out["node"] if n["kind"] == "provision" and n["ext"]["file"] == fname]
    hs_ = [n for n in _heads(out) if n["ext"]["file"] == fname]
    assert len(prov) == 1 and len(hs_) == 1
    (pt, ps, pe, _), (ht, hs, he, _) = prov[0]["segments"][0], hs_[0]["segments"][0]
    t = out["_blobs"][ht]
    assert pt == ht and pe <= hs and t[hs:he].decode().startswith(head)
    assert head not in t[ps:pe].decode()
    return t[hs:he].decode()


def test_mixed_case_section_with_two_title_lines():
    files = {"art-117.md": "Artículo 117.- Texto.\n".encode(), "art-118.md": AR118.encode()}
    h = _check_split(_build(files), "art-118.md", "Sección V")
    assert h.rstrip().endswith("Legalidad en la actuación")


def test_upper_case_english_title_heading():
    files = {"art-001.md": EU1.encode(), "art-002.md": "# Article 2\nText.\n".encode()}
    h = _check_split(_build(files), "art-001.md", "TITLE I")
    assert h.rstrip().endswith("Information and consultation")


def test_cr_pair_still_split():
    test_trailing_chapter_heading_is_not_in_the_article()


def test_reference_sentence_is_not_a_heading():
    body = "Artículo 5.- Se aplica lo dispuesto en el\nTítulo II de esta ley.\n"
    out = _build({"art-5.md": body.encode()})
    assert not _heads(out)


def test_quoted_heading_is_not_split():
    body = ("Artículo 7.- Sustitúyese el encabezado por el siguiente:\n"
            "\"Sección V\n"
            "Faltas graves\"\n")
    out = _build({"art-7.md": body.encode()})
    assert not _heads(out)
    prov = [n for n in out["node"] if n["kind"] == "provision"]
    (pt, ps, pe, _) = prov[0]["segments"][0]
    assert "Sección V" in out["_blobs"][pt][ps:pe].decode()


def test_title_line_ending_a_sentence_is_not_taken():
    body = "Artículo 8.- Texto previo.\nSección V\nEsta sección rige desde su publicación.\n"
    out = _build({"art-8.md": body.encode()})
    assert not _heads(out)
