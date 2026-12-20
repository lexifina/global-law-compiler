"""FLAG-20186: a sole-article heading in German, Italian or Dutch after a closing clause starts its
own provision and is not absorbed in the last numbered article; inline citations stay text."""
import pytest

DE = "Die Vertragsparteien wenden dieses Protokoll ab dem ersten Tag des Jahres an.\n"


def _plan(pages):
    from compiler.frontends.un_pdf import adapter, extract
    ex = extract.split(("\f".join(pages) + "\f").encode())
    return ex, adapter.plan(ex["text"], ex["page_map"])


def _provs(parts):
    return [d[0] for k, s, e, d, r in parts if k == "provision"]


@pytest.mark.parametrize("word, closing", [
    ("Einziger Artikel", "ZU URKUND DESSEN haben die Unterzeichneten dieses Protokoll unterschrieben.\n"),
    ("Articolo unico", "IN FEDE DI CHE i sottoscritti hanno firmato il presente Protocollo.\n"),
    ("Enig artikel", "TEN BLIJKE WAARVAN de ondergetekenden dit Protocol hebben ondertekend.\n"),
])
def test_sole_article_after_numbered_run(word, closing):
    page1 = "Artikel 1\n" + DE + "Artikel 2\n" + DE + closing
    page2 = "Haben folgendes vereinbart:\n               " + word + "\n" + DE + DE
    ex, parts = _plan([page1, page2])
    labels = _provs(parts)
    assert labels[:2] == ["Artikel 1", "Artikel 2"] and labels[-1] == word
    last2 = [p for p in parts if p[0] == "provision" and p[3][0] == "Artikel 2"][0]
    assert word.encode() not in ex["text"][last2[1]:last2[2]]
    assert any(p[0] == "unparsed" and p[3] == "closing" for p in parts)


@pytest.mark.parametrize("line", [
    "gemass seinem Einziger Artikel genannten Tag in Kraft.\n",
    "conformemente all'Articolo unico del predetto Protocollo, entra in vigore.\n",
    "Einziger Artikel des Abkommens vom 12. April 1957 bleibt in Kraft und gilt weiter.\n",
])
def test_inline_mentions_stay_text(line):
    ex, parts = _plan(["Artikel 1\n" + DE + line + DE + "Artikel 2\n" + DE])
    assert _provs(parts) == ["Artikel 1", "Artikel 2"]
