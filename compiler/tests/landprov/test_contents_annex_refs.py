"""Three layouts found in the B1 review. (1) A one-file municipal act whose first line has no designation,
with a TABLA DE CONTENIDO block of dot-leader entries, then the title, then Artículo 1: front words are a
preamble, the block a contents note, the title and opening words after it a preamble, Artículo 1 its own
provision. (2) A sole article followed by signing lines and an attached document with its own TABLE OF
CONTENTS: the article stays one provision, the signing lines a signature, the attached document an annex.
(3) "Article 5 of Protocol 31 to the Agreement shall be amended" under "# Article 1" is a sentence of
article 1, not article 5. Recall: a real Article 2 after Article 1 still splits; a contents block with no
leaders still parses."""
UNIT = {"unit": "l:test-x", "part": "loc", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}


def _build(files, stated=1):
    from compiler.frontends.landprov import adapter
    row = {"act_id": "decision/2022/9", "corpus_path": "decision/2022/9", "title": "t",
           "official_url": "https://example.invalid/a", "stated": stated, "stated_pre": 0, "single_file": False}
    return adapter.build_act(UNIT, row, files)


def _kinds(out, k):
    return [n for n in out["node"] if n["kind"] == k]


def _text(out, n, files):
    sha = {m["text_sha256"]: m["file"] for m in out["_member_map"]}
    s = n["segments"][0]
    return files[sha[s[0]]][s[1]:s[2]].decode()


MUNI = ("MUNICIPALIDAD DE PRUEBA\nPLAN REGULADOR\nSesión ordinaria del Concejo.\n"
        "TABLA DE CONTENIDO\n"
        "Capítulo 1 - DISPOSICIONES GENERALES ...............................\n"
        "Artículo 1. Objetivo. ...............................................\n"
        "Artículo 2. Glosario. ...............................................\n"
        "REGLAMENTO DE RENOVACIÓN\nEl presente reglamento regula los procesos.\n"
        "Capítulo 1 - DISPOSICIONES GENERALES\nArtículo 1. Objetivo.\nEl objetivo es autorizar.\n")


def test_contents_block_then_single_article():
    f = {"articulo-1.md": MUNI.encode(), "articulo-2.md": "Artículo 2. Glosario.\nTexto.\n".encode(),
         "index.txt": b"articulo-1.md\narticulo-2.md\n"}
    out = _build(f, stated=2)
    p = _kinds(out, "provision")
    assert len(p) == 2
    assert any(_text(out, n, f).startswith("Artículo 1. Objetivo.\nEl objetivo") for n in p)
    notes = [n for n in _kinds(out, "note") if n.get("ext", {}).get("role") == "contents_list"]
    assert len(notes) == 1 and _text(out, notes[0], f).startswith("TABLA DE CONTENIDO")
    assert len(_kinds(out, "preamble")) == 2


SOLE = ("# Sole article\nThe revised financial rules, attached to this Decision, are hereby adopted.\n"
        "For the Regional Steering Committee\nThe President\n"
        "FINANCIAL RULES APPLICABLE TO THE COMMUNITY\nTABLE OF CONTENTS\nTITLE I:\nSUBJECT MATTER\n"
        "TITLE II:\nOBLIGATIONS\nTITLE I\nSUBJECT MATTER\n")


def test_attached_document_after_sole_article_is_annex():
    f = {"art-sole.md": SOLE.encode(), "art-001.md": b"# Article 1\nThese rules apply.\n"}
    out = _build(f, stated=2)
    p = _kinds(out, "provision")
    sole = [n for n in p if _text(out, n, f).startswith("# Sole article")]
    assert len(sole) == 1 and _text(out, sole[0], f).rstrip().endswith("hereby adopted.")
    assert len(_kinds(out, "signature")) == 1
    anx = _kinds(out, "annex")
    assert len(anx) == 1 and _text(out, anx[0], f).startswith("FINANCIAL RULES")


def test_article_of_another_act_is_a_sentence():
    f = {"art-001.md": b"# Article 1\nArticle 5 of Protocol 31 to the Agreement shall be amended as follows.\n"
                       b"Article 58 of Regulation (EU) 2016/1628 is replaced.\n"}
    out = _build(f, stated=1)
    assert len(_kinds(out, "provision")) == 1


def test_real_next_article_still_splits():
    f = {"art-001.md": b"# Article 1\nThis Regulation applies.\nArticle 2\nIt enters into force today.\n"}
    out = _build(f, stated=2)
    assert len(_kinds(out, "provision")) == 2


def test_article_of_this_kind_without_reference_still_splits():
    f = {"art-001.md": b"# Article 1\nScope.\nArticle 2 Definitions\nFor the purposes of this act.\n"}
    out = _build(f, stated=2)
    assert len(_kinds(out, "provision")) == 2
