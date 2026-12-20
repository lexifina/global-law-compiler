"""The heading of the next subdivision printed at the end of an article, just before the next article (synthetic
copies shaped like held texts: FR JO decree 97-300 'Chapitre II' with its caption, FR JO arrêté 2016-05-19
'## Section 2 : ...', CG order 11315 'Sous- section 2 : ...' wrapped over three lines, US FR 'Subpart B—...'
before '**§ ...**'): a heading, not part of the article before it (B1.3 screen, B1.7 #5)."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass   # noqa: F401


def _txt(A, n):
    return A[n["segments"][-1][1]:n["segments"][-1][2]].decode()


def _tree(t, rid, unit):
    A = t.encode()
    b, [(tid, st)] = bundle([(rec(rid, unit=unit), A)])
    return A, b, b.rows("node")


def _check(t, rid, unit, head, nprov):
    A, b, nodes = _tree(t, rid, unit)
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert len(prov) == nprov
    assert not any(head in _txt(A, p) for p in prov)
    h = [n for n in nodes if n["kind"] == "heading" and head in _txt(A, n)]
    assert len(h) == 1
    all_pass(b)
    return A, h[0], prov


FR_MD = ("# Décret portant création de la réserve naturelle\n\n"
         "## Article\n\nArt. 1er. - Sont classées en réserve naturelle les parcelles cadastrales suivantes.\n\n"
         "La route départementale D 43 n'est pas comprise dans la réserve.\n\n"
         "Chapitre II\n\nGestion de la réserve naturelle\n\n"
         "## Article\n\nArt. 2. - Le préfet confie par voie de convention la gestion de la réserve naturelle.\n\n"
         "## Article\n\nArt. 3. - Il est créé un comité consultatif.\n")


def test_fr_chapter_and_title_case_caption_before_article():
    A, h, prov = _check(FR_MD, "fn1", "2:fr-jo-r1", "Chapitre II", 3)
    assert "Gestion de la réserve naturelle" in _txt(A, h)
    assert _txt(A, prov[0]).rstrip().endswith("dans la réserve.")


FR_SEC = ("# Arrêté relatif aux avertissements sanitaires\n\n"
          "### Article 10\n\nI. - L'avertissement est centré sur les surfaces qu'il occupe.\n\n"
          "## Section 2 : Papier à rouler les cigarettes\n\n"
          "### Article 11\n\nI. - Toutes les unités de conditionnement portent un avertissement.\n\n"
          "### Article 12\n\nToutes les unités de conditionnement portent un message.\n")


def test_fr_hashed_section_line_before_article():
    _check(FR_SEC, "fn2", "2:fr-jo-r5", "Section 2 : Papier", 3)


CG = ("ARRETE N° 11315 portant attributions et organisation de l'inspection\n\n"
      "Article 15 : La section du contrôle est dirigée par un chef de section.\n"
      "Article 16 : La section du contrôle des questions\ndiplomatiques et politiques à l'administration centra-\n"
      "le est dirigée et animée par un chef de section.\nElle est chargée, notamment, de :\n"
      "- contrôler et suivre les questions diplomatiques et\npolitiques au niveau de l'administration centrale.\n"
      "Sous- section 2 : De la section du contrôle des\nquestions diplomatiques\n"
      "et politiques au niveau des services extérieurs\n"
      "Article 17 : La section du contrôle des questions\ndiplomatiques est dirigée par un chef de section.\n")


def test_cg_wrapped_subsection_heading_before_article():
    A, h, prov = _check(CG, "cgn1", "2:cg-congo-brazzaville-sgg-gazette-secondary-2011-2011-wlr-r2-et",
                        "Sous- section 2", 3)
    assert _txt(A, h).rstrip().endswith("services extérieurs")


US = ("# Rules and Regulations\n\n## PART 1984—PROCEDURES\n\n"
      "**§ 1984.105**\n\n**Issuance of findings.**\n\n(a) The Assistant Secretary will issue findings.\n\n"
      "## Subpart B—Litigation\n\n"
      "**§ 1984.106**\n\n**Objections to the findings.**\n\n(a) Any party may file objections.\n\n"
      "**§ 1984.107**\n\n**Hearings.**\n\n(a) Hearings will be conducted de novo.\n")


def test_us_subpart_line_before_section():
    A, b, nodes = _tree(US, "usn1", "2:us-fr-r3")
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert prov and not any("Subpart B" in _txt(A, p) for p in prov)
    assert any(n["kind"] in ("heading", "division") and "Subpart B" in _txt(A, n) for n in nodes)
    all_pass(b)


def test_negatives_stay_in_article():
    # amending words quoting a new section after ':'; an authority line 'also issued under'; an open quotation
    t = CG.replace("politiques au niveau de l'administration centrale.\nSous- section 2",
                   "politiques au niveau de l'administration centrale ; elle est chargée de :\nSous- section 2")
    A, b, nodes = _tree(t, "cgn3", "2:cg-congo-brazzaville-sgg-gazette-secondary-2011-2011-wlr-r2-et")
    assert not any(n["kind"] == "heading" and "Sous- section 2" in _txt(A, n) for n in nodes)
    t = FR_SEC.replace("occupe.\n\n## Section 2", "occupe :\n\n« Section 2")
    A, b, nodes = _tree(t, "fn4", "2:fr-jo-r5")
    assert not any(n["kind"] == "heading" and "Section 2 : Papier" in _txt(A, n) for n in nodes)
    t = US.replace("## Subpart B—Litigation", "Section 11.15(e) also issued under sec. 501, 85 Stat. 290")
    A, b, nodes = _tree(t, "usn2", "2:us-fr-r2")
    assert not any(n["kind"] == "heading" and "also issued" in _txt(A, n) for n in nodes)


FR_CAPS = ("# Loi de finances pour 1996\n\n## Article\n\nArt. 33. - I. - Le régime est modifié.\n\n"
           "II. - Les dispositions du I s'appliquent aux fusions réalisées à compter du 1er janvier 1996.\n\n"
           "## Article\n\nII. - AUTRES DISPOSITIONS\n\n"
           "## Article\n\nArt. 34. - I. - Outre l'abattement préalable, il est fait application du taux.\n\n"
           "## Article\n\nArt. 35. - Le taux est fixé à 5 %.\n")


def test_fr_capitals_roman_part_line_before_article():
    A, h, prov = _check(FR_CAPS, "fn5", "2:fr-jo-r1", "AUTRES DISPOSITIONS", 3)
    assert _txt(A, prov[0]).rstrip().endswith("janvier 1996.")
    # a roman paragraph in ordinary case stays in the article
    t = FR_CAPS.replace("II. - AUTRES DISPOSITIONS", "III. - Le présent article entre en vigueur.")
    A, b, nodes = _tree(t, "fn6", "2:fr-jo-r1")
    assert not any(n["kind"] == "heading" and "III. -" in _txt(A, n) for n in nodes)
