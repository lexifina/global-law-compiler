"""A municipal reform published as one file (cr municipal articulo-1.md): its articles are the amended text
it carries, so the file stays one provision. A contents list (dot leaders) and an article designation
followed by the act it belongs to ("Artículo 34 de la Ley ...") open no article. Recall: an act whose own
articles run 1, 2, 3 in one file is still split, and so is one whose intro names no amendment."""
UNIT = {"unit": "l:test-cr", "part": "loc", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}


def _build(files, stated=1):
    from compiler.frontends.landprov import adapter
    row = {"act_id": "municipal/test/2014/r", "corpus_path": "municipal/test/2014/r", "title": "t",
           "official_url": "https://example.invalid/a", "stated": stated, "stated_pre": 0, "single_file": False}
    return adapter.build_act(UNIT, row, files)


def _prov(out):
    return [n for n in out["node"] if n["kind"] == "provision"]


REFORM = ("MUNICIPALIDAD DE PRUEBA\nREFORMA PARCIAL AL REGLAMENTO DE BECAS\n"
          "Por acuerdo N° 8 el Concejo dispuso aprobar la siguiente reforma parcial al Reglamento de becas:\n"
          "Artículo 3º—La Dirección Financiera informará el monto disponible.\n"
          "Artículo 6º—Corresponde a la Dirección administrar la información.\n"
          "Artículo 7º—Las becas se pagarán mensualmente.\n")
MODIF = ("MUNICIPALIDAD DE PRUEBA\nEl Concejo acordó modificar los artículos 2º y 5º del Reglamento de Caja:\n"
         "Artículo 2º—Se establece un fondo de caja chica.\nArtículo 5º—El límite máximo para la compra es de ¢100.000,00.\n")
OWN = ("MUNICIPALIDAD DE PRUEBA\nREGLAMENTO DE CAJA\nEl Concejo aprueba el siguiente reglamento:\n"
       "Artículo 1º—Objeto.\nArtículo 2º—Ámbito.\nArtículo 3º—Vigencia.\n")
PLAIN = ("MUNICIPALIDAD DE PRUEBA\nREGLAMENTO DE CAJA\nEl Concejo aprueba el siguiente reglamento:\n"
         "Artículo 4º—Objeto.\nArtículo 5º—Ámbito.\n")


def test_reform_articles_are_amended_text():
    out = _build({"articulo-1.md": REFORM.encode(), "index.txt": b"articulo-1.md\n"})
    p = _prov(out)
    assert len(p) == 1 and out["_stats"].get("amended_text") == 1
    assert len(_build({"articulo-1.md": MODIF.encode(), "index.txt": b"articulo-1.md\n"})["node"]) > 0
    assert len(_prov(_build({"articulo-1.md": MODIF.encode(), "index.txt": b"articulo-1.md\n"}))) == 1


def test_own_articles_from_one_still_split():
    assert len(_prov(_build({"articulo-1.md": OWN.encode(), "index.txt": b"articulo-1.md\n"}, stated=3))) == 3


def test_no_amending_words_still_split():
    assert len(_prov(_build({"articulo-1.md": PLAIN.encode(), "index.txt": b"articulo-1.md\n"}, stated=2))) == 2


TOC = ("MUNICIPALIDAD DE PRUEBA\nREGLAMENTO DE RENOVACIÓN URBANA\nTABLA DE CONTENIDO\n"
       "Artículo 1. Objetivo. ............................................ 3\n"
       "Artículo 2. Glosario. ............................................ 4\n"
       "REGLAMENTO DE RENOVACIÓN URBANA\nArtículo 1. Objetivo.\nEl objetivo es autorizar la intervención.\n")


def test_contents_entries_open_no_article():
    out = _build({"articulo-1.md": TOC.encode(), "articulo-2.md": "Artículo 2. Glosario.\nTexto.\n".encode(),
                  "index.txt": b"articulo-1.md\narticulo-2.md\n"}, stated=2)
    assert len(_prov(out)) == 2


REF = ("- SECCIÓN SEGUNDA - PROHIBICIONES\nOBJETIVIDAD\nArtículo 11. Prohibiciones.\n"
       "Artículo 34 de la Ley General de Control Interno 8292.\n")


def test_article_of_another_act_opens_no_article():
    out = _build({"articulo-11.md": REF.encode(), "articulo-12.md": "Artículo 12. Deberes.\nTexto.\n".encode(),
                  "index.txt": b"articulo-11.md\narticulo-12.md\n"}, stated=2)
    assert len(_prov(out)) == 2
