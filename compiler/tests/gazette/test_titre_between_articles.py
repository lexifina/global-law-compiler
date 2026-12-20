"""A plain structure line with its capital title between article wrappers ('## Article') opens a division and
belongs to neither article (FLAG-10281, fr-jo-r1 1995/04/arrete-1995-03-01-370310 and 1990/12/decret-90-1111).
Amending words ending in ':' keep a quoted 'TITRE' inside the provision, and a numbered heading-only article
('## Điều 17. ...') before a 'Mục 2.' line stays a provision (vn-congbao 2026/124-2026-vbhn-tt-bct)."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass


def owners(b, data, token):
    pos = data.index(token)
    return sorted(n["kind"] for n in b.rows("node") for _, s, e, _ in n["segments"]
                  if s <= pos < e and n["kind"] not in ("instrument",))


def build(text, unit="2:fr-jo-r1"):
    data = text.encode()
    b, st = bundle([(rec("acts/1", unit=unit), data)])
    all_pass(b)
    return b, data


def test_titre_opens_division_between_wrappers():
    b, data = build("# Décret\n\n## Article\n\nArt. 4. - La formation est prévue.\n\n## Article\n\n"
                    "TITRE II\n\nLES UNITES DE FORMATION\n\n## Article\n\nArt. 5. - Les unités.\n")
    assert "provision" in owners(b, data, b"Art. 4.") and "division" not in owners(b, data, b"Art. 4.")
    assert owners(b, data, b"Art. 5.") == ["division", "provision"]
    assert owners(b, data, b"TITRE II") == ["division", "heading"]


def test_titre_after_amending_colon_stays_in_provision():
    b, data = build("# Décret\n\n## Article\n\nArt. 4. - Il est inséré un titre ainsi rédigé :\n\n"
                    "TITRE III\n\nDISPOSITIONS NOUVELLES\n\n## Article\n\nArt. 5. - Les unités.\n")
    assert "division" not in owners(b, data, b"TITRE III")
    assert "provision" in owners(b, data, b"TITRE III")


def test_numbered_heading_only_article_stays_provision():
    b, data = build("# Thông tư\n\n## Điều 16. Mối hàn chịu lực\n\nNội dung.\n\n"
                    "## Điều 17. Cột chống thủy lực\n\nMục 2. Giàn và giá chống thủy lực\n\n"
                    "## Điều 18. Lối đi\n\nNội dung khác.\n", unit="2:vn-congbao-secondary")
    assert "provision" in owners(b, data, "Điều 17.".encode())


def test_partie_titre_and_captions_between_wrappers():
    # fr-jo-r1 1995/12/loi-95-1347: 'Deuxième partie' + capital title, 'TITRE Ier' + title, then a bare wrapper
    # holding the captions 'I. - ...' / 'A. - Budget général' before the next article
    b, data = build("# Loi\n\n## Article\n\nArt. 7. - L'ajustement est fixé.\n\nDeuxième partie\n\n"
                    "MOYENS DES SERVICES\n\nTITRE Ier\n\nDISPOSITIONS APPLICABLES\n\n## Article\n\n"
                    "I. - OPERATIONS A CARACTERE DEFINITIF\n\nA. - Budget général\n\n## Article\n\n"
                    "Art. 8. - Il est ouvert des crédits.\n")
    assert "division" not in owners(b, data, b"Art. 7.")
    assert owners(b, data, "Deuxième partie".encode()) == ["division", "heading"]
    assert owners(b, data, b"TITRE Ier") == ["division", "division", "heading"]
    assert owners(b, data, b"I. - OPERATIONS") == ["division", "division", "heading"]
    assert owners(b, data, "Budget général".encode()) == ["division", "division", "heading"]
    assert owners(b, data, b"Art. 8.") == ["division", "division", "provision"]


def test_titre_before_plain_article_line():
    # fr-jo-r2 2000/09/decret-2000-846 (statuts): plain 'Article 6' lines, no '#' wrappers
    b, data = build("# Décret\n\n## Annexe\n\n## Statuts\n\nArticle 5\n\nDurée\n\nLa société est constituée.\n\n"
                    "TITRE II\n\nAPPORTS. - CAPITAL SOCIAL\n\nArticle 6\n\nApports\n\nL'Etat a apporté.\n\n"
                    "Article 7\n\nCapital\n\nLe capital est fixé.\n", unit="2:fr-jo-r2")
    assert owners(b, data, b"TITRE II") == ["division", "heading"]
    assert "division" not in owners(b, data, "constituée".encode())
    assert "provision" in owners(b, data, "L'Etat a apporté".encode())
    assert "division" in owners(b, data, "L'Etat a apporté".encode())


def test_caption_with_sentence_stays_in_provision():
    # 'B. - L'article 256 bis du même code est ainsi modifié :' is amending text, not a caption
    b, data = build("# Loi\n\n## Article\n\nArt. 3. - Objet.\n\nTITRE II\n\nDISPOSITIONS\n\n## Article\n\n"
                    "Art. 4. - A. - Texte.\n\nB. - L'article 256 bis du même code est ainsi modifié :\n\n"
                    "## Article\n\nArt. 5. - Suite.\n")
    assert "provision" in owners(b, data, b"B. - L'article")
