"""A title file of a Brazilian state act (000-titulo.md: title, summary and enacting words; index path
['title:0']) is held as a preamble node, never as a provision, and the plan counts it as a held-out row."""
from _lp_util import build, text, kind

FILES = {"000-titulo.md": ("# LEI Nº 11.921, DE 13 DE ABRIL DE 2005\n\nDispõe sobre a denominação de escola.\n\n"
                           "O GOVERNADOR DO ESTADO DE SÃO PAULO:\nFaço saber que a Assembleia Legislativa decreta e eu "
                           "promulgo a seguinte lei:\n").encode(),
         "art-0001.md": "Artigo 1º - Passa a denominar-se \"Professor X\" a Escola Estadual do Bairro Y.\n".encode(),
         "art-0002.md": "Artigo 2º - Esta lei entra em vigor na data de sua publicação.\n".encode(),
         "README.md": b"# Lei 11.921\n"}


def test_title_file_role():
    from compiler.frontends.landprov import adapter, run
    for nm in ("000-titulo.md", "titulo.md", "000-título.md", "00-titulo.md"):
        assert adapter.file_role(nm) == "preamble", nm
    for nm in ("art-0001.md", "titulo-01.md", "capitulo-01.md", "subtitulo.md"):
        assert adapter.file_role(nm) == "provision", nm
    assert "preamble" in run.HELD_OUT


def test_title_file_is_a_preamble_node():
    out = build(FILES, 3, stated_pre=1)
    prov = kind(out, "provision")
    assert len(prov) == 2 and all(text(out, p).startswith("Artigo") for p in prov)
    pre = kind(out, "preamble")
    assert len(pre) == 1 and pre[0]["ext"]["file"] == "000-titulo.md"
    assert "LEI Nº 11.921" in text(out, pre[0]) and "promulgo a seguinte lei:" in text(out, pre[0])
    assert out["index_act"][0]["provisions"] == 2


def test_title_block_without_blank_line_is_cut_at_enacting_formula():
    t = ("LEI N. 720, DE 24 DE OUTUBRO DE 1975\nDeclara de utilidade pública o Centro de Campinas\n"
         "O GOVERNADOR DO ESTADO DE SÃO PAULO:\nFaço saber que a Assembléia Legislativa decreta e eu "
         "promulgo a seguinte lei:\n")
    out = build({"000-titulo.md": t.encode(), "art-0001.md": "Artigo 1º - Texto.\n".encode()}, 1,
                unit="s:br-test", stated_pre=1)
    h = kind(out, "heading", "title")
    assert len(h) == 1 and "O GOVERNADOR" not in text(out, h[0]) and text(out, h[0]).startswith("LEI N. 720")
    e = kind(out, "enacting_words")
    assert len(e) == 1 and text(out, e[0]).startswith("O GOVERNADOR") and text(out, e[0]).endswith("seguinte lei:")
