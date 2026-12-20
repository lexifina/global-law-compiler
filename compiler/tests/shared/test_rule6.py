"""Rule 6 review (repo-prov4, 16 Dec): RO inserted text after urmatorul cuprins, preamble issuers (IT, DZ), closing formula as a bare article (UY)."""
from compiler.tests.shared.absorb import scan_tree
from compiler.tests.shared.test_absorb import tree, high

def test_uy_closing_is_article_text_md_heading():
    t = "# Artículo 3\nTexto.\n\n# Artículo 4\n\nComuníquese, publíquese, etc.\n"
    rows, blob = tree(t, [("provision", "Artículo 3", "# Artículo 3", "# Artículo 4", None),
                          ("provision", "Artículo 4", "# Artículo 4", None, None)])
    assert high(rows, blob) == []

def test_it_preamble():
    t = "Art. 1\nTesto.\nLa Camera dei deputati ed il Senato della Repubblica hanno approvato;\nIL PRESIDENTE DELLA REPUBBLICA\nPROMULGA\nla seguente legge:\nArt. 2\nTesto.\n"
    rows, blob = tree(t, [("provision", "Art. 1", "Art. 1", "Art. 2", None),("provision", "Art. 2", "Art. 2", None, None)])
    assert high(rows, blob) == []

def test_dz_preamble():
    t = "Article 1er\nTexte.\n# Visas\nLe Premier ministre,\nSur le rapport du ministre des finances,\nArticle 2\nTexte.\n"
    rows, blob = tree(t, [("provision", "Article 1er", "Article 1er", "Article 2", None),("provision", "Article 2", "Article 2", None, None)])
    assert high(rows, blob) == []

def test_ro_insert():
    t = "Articolul I\n1. Articolul 45 se modifică și va avea următorul cuprins:\nArticolul 45\nTextul nou.\n"
    rows, blob = tree(t, [("provision", "Articolul I", "Articolul I", None, None)])
    assert high(rows, blob) == []


def test_positive_signature_still_found():
    t = "Article 1\nTexte.\nArticle 2\nTexte final.\nFait à Paris, le 3 mai 2001.\n"
    rows, blob = tree(t, [("provision", "Article 1", "Article 1", "Article 2", None),
                          ("provision", "Article 2", "Article 2", None, None)])
    assert ("signature", "Fait à") in high(rows, blob)


def test_positive_ro_article_without_insert():
    t = "Articolul 1\nText.\nArticolul 2\nText nou.\n"
    rows, blob = tree(t, [("provision", "Articolul 1", "Articolul 1", None, None)])
    assert [c for c, m in high(rows, blob)] == ["provision"]

