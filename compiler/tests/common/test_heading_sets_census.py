"""Census cases of 16 Dec (14 B1 markdown samples, 77,995 documents): heading sets fr, nl caption,
cs -Í ordinals, it Capitolo/ordinal words, es_ord, hu_final, fr_dispositif; trailing cs and pt."""
import pytest

from compiler.frontends.common.furniture import trailing_for
from compiler.frontends.common.heading_sets import headings_for
from compiler.frontends.common.span_close import close_span

CUT = [
    ("fr", "Article 3\nTexte.\nCHAPITRE 1ER : DISPOSITIONS COMMUNES\nArticle 4", "Article 3\nTexte.\n"),
    ("fr", "Article 3\nTexte.\nSection 1re. - Généralités\nArticle 4", "Article 3\nTexte.\n"),
    ("fr", "Article 3\nTexte.\nCHAPITRE Ibis. - (abrogé)\nArticle 4", "Article 3\nTexte.\n"),
    ("fr", "Article 3\nTexte.\nTitre 1er : Dispositions générales\nArticle 4", "Article 3\nTexte.\n"),
    ("nl", "Artikel 4\nTekst.\nHoofdstuk 2. Wijzigingen van het decreet van 1 juli 2005\nArtikel 5", "Artikel 4\nTekst.\n"),
    ("cs", "§ 2\nText.\nČÁST PRVNÍ\n§ 3", "§ 2\nText.\n"),
    ("cs", "§ 2\nText.\nHLAVA TŘETÍ\n§ 3", "§ 2\nText.\n"),
    ("it", "Art. 2\nTesto.\nTITOLO I Osservatorio cantonale\nArt. 3", "Art. 2\nTesto.\n"),
    ("it", "Art. 2\nTesto.\nCapitolo primo Attività di sostegno\nArt. 3", "Art. 2\nTesto.\n"),
    ("es_ord", "Artículo 40.- Texto.\nSECCIÓN SETIMA\nArtículo 41.-", "Artículo 40.- Texto.\n"),
    ("es_ord", "Artículo 9.- Texto.\nSECCIÓN PRIMERA\nArtículo 10.-", "Artículo 9.- Texto.\n"),
    ("es_ord", "Artículo 9.- Texto.\nTÍTULO II DISPOSICIONES FINALES\nArtículo 10.-", "Artículo 9.- Texto.\n"),
    ("es_ord", "Artículo 9.- Texto.\nCapítulo Segundo\nArtículo 10.-", "Artículo 9.- Texto.\n"),
    ("hu_final", "3. § Szöveg.\nZáró rendelkezések\n4. § Ez a rendelet", "3. § Szöveg.\n"),
    ("fr_dispositif", "Considérant que la requête doit être rejetée.\nArticle 1er : La requête est rejetée.\n"
     "Article 2 : La présente décision sera notifiée.", "Considérant que la requête doit être rejetée.\n"),
]

KEEP = [
    ("fr", "Article 3\nChapitre 2 du code est abrogé.\n"),
    ("it", "Art. 3\nCapitolo primo del regolamento si applica.\n"),
    ("es_ord", "Artículo 3.- Se aplica lo dispuesto en el\nCapítulo Segundo de la ley a los municipios.\n"),
    ("nl", "Artikel 4\nHoofdstuk 2. van de wet is van toepassing.\n"),
    ("cs", "§ 2\nČÁST PRVNÍ zákona se mění takto.\n"),
    ("fr_dispositif", "Considérant que\nl'article 3 du décret est applicable.\n"),
]


@pytest.mark.parametrize("name,text,kept", CUT)
def test_cut(name, text, kept):
    data = text.encode("utf-8")
    cut, why = close_span(data, 0, len(data), headings=headings_for(name))
    assert why == "heading" and data[:cut].decode("utf-8") == kept


@pytest.mark.parametrize("name,text", KEEP)
def test_keep(name, text):
    data = text.encode("utf-8")
    assert close_span(data, 0, len(data), headings=headings_for(name)) == (len(data), None)


@pytest.mark.parametrize("lang,text,kept", [
    ("cs", "Článek 5\nTato vyhláška nabývá účinnosti dnem vyhlášení.\nstarosta\nIng. Jan Novák",
     "Článek 5\nTato vyhláška nabývá účinnosti dnem vyhlášení.\n"),
    ("pt", "Artigo 3º - Esta lei entra em vigor na data de sua publicação.\n"
     "Palácio dos Bandeirantes, 10 de março de 2020.", "Artigo 3º - Esta lei entra em vigor na data de sua publicação.\n"),
])
def test_trailing_census(lang, text, kept):
    data = text.encode("utf-8")
    cut, why = close_span(data, 0, len(data), trailing=trailing_for(lang))
    assert why == "trailing" and data[:cut].decode("utf-8") == kept


def test_es_trailing_has_publiquese():
    assert "Publíquese" in trailing_for("es")
