"""Gazette layouts read from real files of the family (synthetic copies, no corpus access): the BGBl text-layer
item (key list with 'key: value', body heading, interleaved-column note: no split, whole text), the JO notice
('- key : value', 'Art. 1er. -'), the Federal Register document ('Sec. 663.23'), and heading negatives."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass, adapter   # noqa: F401
from compiler.frontends.gazette.desig import classify_line, starts_heading

BGBL = ("# Gesetz zur Reform der beruflichen Bildung (Berufsbildungsreformgesetz - BerBiRefG)\n\n"
        "- Fundstelle: BGBl. I 2005 S. 931 (Nr. 20, ausgegeben am 2005-03-31)\n"
        "- Datum des Gesetzes/der Verordnung: 2005-03-23\n"
        "- PDF: https://media.offenegesetze.de/bgbl1/2005/bgbl1_2005_20.pdf#page=3\n\n"
        "## Text\n\n"
        "Text aus der Textschicht der PDF-Ausgabe, ungeprüft; zweispaltige Seiten erscheinen verschränkt.\n\n"
        "<!-- Seite 1 -->\nBundesgesetzblatt Jahrgang 2005 Teil I Nr. 20                    931\n"
        "Inhaltsübersicht\nArtikel 1    Berufsbildungsgesetz (BBiG)\n§ 10  Vertrag\n"
        "Artikel 2    Änderung der Handwerksordnung\n§ 11  Vertragsniederschrift\n"
        "Artikel 1                                Unterabschnitt 4\nBerufsbildungsgesetz\n"
        "Artikel 2\nDie Handwerksordnung wird wie folgt geändert:\n").encode()
JO = ("# Arrêté du 7 février 1995 modifiant l'arrêté du 25 juillet 1991\n\n- Nature : Arrete\n"
      "- Date de signature : 1995-02-07\n- NOR : SPSP9500123A\n\n"
      "Le ministre d'Etat, ministre des affaires sociales,\nArrêtent :\n\n"
      "Art. 1er. - A l'article 4 de l'arrêté du 25 juillet 1991 modifié susvisé, les mots sont remplacés.\n\n"
      "Art. 2. - Le directeur général de la santé est chargé de l'exécution du présent arrêté.\n").encode()
FR = ("# Fisheries off West Coast States\n\n[Federal Register Volume 59, Number 4 (Thursday, January 6, 1994)]\n\n"
      "For the reasons set out in the preamble, 50 CFR part 663 is amended as follows:\n\n"
      "Sec. 663.7  [Amended]\n\n2. In Sec. 663.7, paragraph (e) is removed.\n\n"
      "Sec. 663.23  Catch restrictions.\n\n(a) General. The following restrictions apply.\n\n"
      "Sec. 663.31  Definitions.\n\nIn this subpart: Fishing year means the year.\n").encode()


def test_bgbl_text_layer_interleaved_split_at_anchors():
    """Interleaved columns: the provision anchors are read in running order; one provision per anchor, its words
    only partly its own (quality parse_partial, reading_order interleaved_columns); words before the first anchor
    are a lead-in note."""
    b, [(tid, st)] = bundle([(rec("bg", unit="2:de-bgbl", print_derived=True), BGBL)])
    assert not st["whole_text"] and st["provisions"] == 2 and st["partial_order"] == "interleaved_columns"
    roles = [n.get("ext", {}).get("role") for n in b.rows("node") if n["kind"] in ("note", "heading")]
    assert roles[:4] == ["title", "publisher_key_list", "body_heading", "extraction_note"]
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [p["ext"]["path"] for p in prov] == [["art:1"], ["art:2"]]
    assert all(p["quality"] == "parse_partial" and p["ext"]["reading_order"] == "interleaved_columns"
               and "provision_key" in p for p in prov)
    # the lead-in holds designation cells (the contents list 'Artikel 1    ...'): its structure was not read, so
    # the lead note is parse_partial and its span is listed as not read (B1.3, b1r6)
    lead = [n for n in b.rows("node") if n.get("ext", {}).get("role") == "lead_in"]
    assert len(lead) == 1 and lead[0]["quality"] == "parse_partial"
    mixed = [n for n in b.rows("node") if n.get("ext", {}).get("role") == "interleaved_body"]
    assert len(mixed) == 1 and mixed[0]["quality"] == "parse_partial"
    a, e = mixed[0]["segments"][0][1:3]
    assert BGBL[a:e] == b"Unterabschnitt 4\nBerufsbildungsgesetz"
    assert all(n["quality"] == "print_derived" for n in b.rows("node")
               if n["kind"] != "provision" and n not in lead + mixed)
    all_pass(b)


def test_bgbl_interleaved_lead_with_other_symbol_marked():
    """A treaty's paragraphs (§ 1, § 2) are the anchors; the approving act's 'Artikel 1/Artikel 2' lines before
    them stay in the lead-in note, which is marked (parse_partial, span not read) rather than read as ok."""
    head = BGBL.split(b"<!-- Seite 1 -->")[0] + b"<!-- Seite 1 -->\n"
    body = ("Gesetz zu dem Abkommen\nArtikel 1                     Artikel 2\nDem Abkommen wird zugestimmt.\n"
            "Abkommen\n\u00a7 1\nDie Vertragsparteien arbeiten zusammen.\n\u00a7 2\nDas Abkommen gilt.\n"
            "\u00a7 3\nEs tritt in Kraft.\n").encode()
    b, [(tid, st)] = bundle([(rec("bgl", unit="2:de-bgbl", print_derived=True), head + body)])
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [p["ext"]["path"] for p in prov] == [["par:1"], ["par:2"], ["par:3"]]
    lead = [n for n in b.rows("node") if n.get("ext", {}).get("role") == "lead_in"]
    assert len(lead) == 1 and lead[0]["quality"] == "parse_partial"
    s0, a0, e0 = lead[0]["segments"][0][:3]
    p = (head + body).index(b"Artikel 1                     Artikel 2")
    assert a0 <= p < e0
    assert any(r["span"][1] <= p < r["span"][2] for r in b.rows("notread"))
    all_pass(b)


def test_bgbl_interleaved_plain_lead_stays_ok():
    head = BGBL.split(b"<!-- Seite 1 -->")[0] + b"<!-- Seite 1 -->\n"
    body = "Abkommen\nDie Parteien\n\u00a7 1\nText eins.\n\u00a7 2\nText zwei.\n".encode()
    b, [(tid, st)] = bundle([(rec("bgp", unit="2:de-bgbl", print_derived=True), head + body)])
    lead = [n for n in b.rows("node") if n.get("ext", {}).get("role") == "lead_in"]
    assert len(lead) == 1 and lead[0]["quality"] == "print_derived"
    all_pass(b)


BGBL1 = BGBL.split(b"<!-- Seite 1 -->")[0] + b"<!-- Seite 1 -->\nArtikel 1\nDieses Gesetz tritt am Tag nach der Verkuendung in Kraft.\n"


def test_bgbl_text_layer_interleaved_one_anchor_abstains_whole_text():
    b, [(tid, st)] = bundle([(rec("bg1", unit="2:de-bgbl", print_derived=True), BGBL1)])
    assert st["whole_text"] and st["provisions"] == 1 and st["abstained"] == "interleaved_columns"
    prov = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert prov[0]["ext"]["split"] == "abstained:interleaved_columns" and prov[0]["quality"] == "parse_partial"
    all_pass(b)


def test_bgbl_key_list_without_space_before_colon():
    t = BGBL.replace("zweispaltige Seiten erscheinen verschränkt".encode(), b"einspaltig")
    b, [(tid, st)] = bundle([(rec("bg2", unit="2:de-bgbl"), t)])
    roles = [n.get("ext", {}).get("role") for n in b.rows("node") if n["kind"] in ("note", "heading")]
    assert "publisher_key_list" in roles and "body_heading" in roles
    assert st["abstained"] is None
    all_pass(b)


def test_jo_notice_articles():
    b, [(tid, st)] = bundle([(rec("jo", unit="2:fr-jo-r1"), JO)])
    assert st["provisions"] == 2 and st["preamble"] == 1 and not st["whole_text"]
    labs = [n.get("label_raw") for n in b.rows("node") if n["kind"] == "provision"]
    assert labs == ["Art. 1er.", "Art. 2."]
    all_pass(b)


def test_federal_register_sections():
    b, [(tid, st)] = bundle([(rec("fr", unit="2:us-fr-r1"), FR)])
    paths = [n["ext"]["path"] for n in b.rows("node") if n["kind"] == "provision"]
    assert paths == [["sec:663.7"], ["sec:663.23"], ["sec:663.31"]]
    all_pass(b)


def test_heading_negatives_and_positives():
    for s in ("1 § i lagen", "3. cikk szerint"):
        c = classify_line(s)
        assert c and not starts_heading(s, c)
    for s in ("1 §", "2 luku Yleiset säännökset"):
        c = classify_line(s)
        assert c and starts_heading(s, c)


def test_consecutive_divisions_own_their_heading_once():
    data = (b'# Decret\n\n- Nature : Decret\n\nDecrete :\n\n## Tarifs applicables\n\n'
            b'### Section I : Regime interieur\n\n#### Article 1\n\nTexte.\n\n#### Article 2\n\nSuite.\n')
    b, _ = bundle([(rec('nested', unit='2:fr-jo-r1'), data)])
    all_pass(b)
    heads = [data[s:e] for n in b.rows('node') if n['kind'] == 'heading'
             for _, s, e, *_ in n['segments']]
    assert b'## Tarifs applicables' in heads
    assert b'### Section I : Regime interieur' in heads
