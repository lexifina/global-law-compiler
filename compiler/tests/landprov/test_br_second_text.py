"""A Brazilian state provision file (art-NNNN.md) that prints, after its own last article and the act's
signature and publication lines, a second act (a republication or a correction: its title lines, the enacting
formula 'O GOVERNADOR ...:' / 'Faço saber ... promulgo a seguinte lei:' and its own Artigo 1º ...): the own
article ends before the second act, which is a carried container whose articles are
notes (article_printed_again) outside the act's counts. Measured on the B1 sample at 267ab9a (art-0003 of Lei 11.699/2004, art-0004 of Lei 10.502/2000)."""
from _lp_util import build, text, kind

OWN = ("Artigo 3º - Esta lei entra em vigor na data de sua publicação.\nPalácio dos Bandeirantes, 21 de maio de 2004\n"
       "CLÁUDIO LEMBO\nPublicada na Assessoria Técnico-Legislativa, aos 21 de maio de 2004.\n")
SECOND = ("Retificação - LEI Nº 11.699, DE 21 DE MAIO DE 2004\nLeia-se como segue e não como constou:\n"
          "O VICE-GOVERNADOR, EM EXERCÍCIO NO CARGO DE GOVERNADOR DO ESTADO DE SÃO PAULO:\n"
          "Faço saber que a Assembléia Legislativa decreta e eu promulgo a seguinte lei:\n"
          "Artigo 1º - vetado.\nArtigo 2º - Texto do segundo artigo.\nArtigo 3º - Esta lei entra em vigor.\n"
          "Publicada na Assessoria Técnico-Legislativa, aos 21 de maio de 2004.\n")
FILES = {"art-0001.md": "Artigo 1º - Fica denominada Escola X.\n".encode(),
         "art-0002.md": "Artigo 2º - Texto.\n".encode(),
         "art-0003.md": (OWN + SECOND).encode()}


def test_second_text_is_carried_and_outside_counts():
    out = build(FILES, 3, unit="s:br-test")
    prov = [p for p in kind(out, "provision") if (p.get("ext") or {}).get("part") != "second_text"]
    assert len(prov) == 3
    own3 = [p for p in prov if (p.get("ext") or {}).get("file") == "art-0003.md"]
    assert len(own3) == 1 and text(out, own3[0]).rstrip().endswith("data de sua publicação.")
    sig = [n for n in kind(out, "signature") if (n.get("ext") or {}).get("part") != "second_text"]
    assert any(text(out, n).startswith("Palácio dos Bandeirantes") for n in sig)
    assert "Retificação" not in text(out, own3[0]) and "Faço saber" not in text(out, own3[0])
    car = kind(out, "carried")
    assert len(car) == 1 and car[0]["ext"]["role"] == "second_text"
    # the second printing repeats the act's articles: notes naming them, never provisions of their own
    inner = [n for n in kind(out, "note", "article_printed_again") if n["parent_key"] == car[0]["node_key"]]
    assert [text(out, p).split(" -")[0] for p in inner if text(out, p).startswith("Artigo")] == \
        ["Artigo 1º", "Artigo 2º", "Artigo 3º"]
    assert out["index_act"][0]["provisions"] == 3


def test_quoted_formula_without_following_article_is_not_cut():
    t = ("Artigo 1º - Fica revogada a fórmula \"Faço saber que a Assembleia decreta\" do texto anterior.\n"
         "Publicada na Assessoria.\n")
    out = build({"art-0001.md": t.encode()}, 1, unit="s:br-test")
    assert not kind(out, "carried")
    assert len(kind(out, "provision")) == 1
