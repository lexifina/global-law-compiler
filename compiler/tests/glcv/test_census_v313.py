"""census-v3.13 (ACC5): court-family and scripts leads, each planted on a minimal tree; other families unchanged."""
from compiler.tests.glcv import census_v3 as C


def _dec(src: bytes, parts, family="courts"):
    """parts: (key, parent, kind, start_marker, end_marker or None, label)"""
    rows = [{"tree_id": "t", "node_key": "r", "kind": "decision", "segments": [["S", 0, len(src)]], "ext": {}}]
    for key, parent, kind, a, b, lab in parts:
        s = src.index(a)
        e = src.index(b) if b is not None else len(src)
        rows.append({"tree_id": "t", "node_key": key, "parent_key": parent, "kind": kind, "label_raw": lab,
                     "segments": [["S", s, e]], "ext": {}})
    _d, leads = C.check_tree(rows, lambda sha: src if sha == "S" else None, None, family)
    return {l[0] for l in leads}


FR = ("Vu la requete.\n\nConsiderant que M. A demande l'annulation ;\nConsidérant que la decision est legale ;\n"
      "Considérant, enfin, que la requete doit etre rejetee ;\n\nArticle 1er : La requete est rejetee.\n"
      "Article 2 : Notification.\n").encode()


def test_para_joined_and_designation_inside_reasoning():
    cls = _dec(FR, [("f", "r", "facts", b"Vu", b"Considerant que M.", None),
                    ("p0", "f", "paragraph", b"Vu", b"Considerant que M.", None),
                    ("g", "r", "reasoning", b"Considerant que M.", None, None),
                    ("p1", "g", "paragraph", b"Considerant que M.", None, None)])
    assert "court_para_joined" in cls and "designation" in cls
    assert "whole_act" in cls and C.gating("whole_act")     # v3.13 is additive: whole_act still routes in courts


def test_whole_act_unchanged_outside_court_families():
    cls = _dec(FR, [("p1", "r", "paragraph", b"Vu", None, None)], family="landact")
    assert "whole_act" in cls and C.gating("whole_act")
    assert not any(c.startswith("court_") for c in cls)


NL = ("1. Het geding\n\n1.1. Het bestreden besluit is genomen bij besluit van\n\n21 april 2011 vastgesteld.\n\n"
      "1.2.\n\nDe rechtbank verklaart het beroep gegrond. Zij stelt vast dat het besluit onjuist is. 1.3 Het "
      "college moet opnieuw beslissen. 1.4 De kosten worden vergoed.\n").encode()


def test_split_mid_label_only_runin():
    cls = _dec(NL, [("g", "r", "reasoning", b"1. Het", None, None),
                    ("h", "g", "heading", b"1. Het", b"1.1.", "1."),
                    ("a", "g", "paragraph", b"1.1.", b"21 april", "1.1."),
                    ("b", "g", "paragraph", b"21 april", b"1.2.", None),
                    ("c", "g", "paragraph", b"1.2.", b"De rechtbank", "1.2."),
                    ("d", "g", "paragraph", b"De rechtbank", None, None)])
    assert {"court_split_mid", "court_label_only", "court_numbered_runin"} <= cls


def test_split_mid_not_at_a_numbered_start():
    src = "1.1. Het besluit is genomen.\n\n1.2. De rechtbank oordeelt anders.\n".encode()
    cls = _dec(src, [("a", "r", "paragraph", b"1.1.", b"1.2.", "1.1."), ("b", "r", "paragraph", b"1.2.", None, "1.2.")])
    assert "court_split_mid" not in cls and "court_label_only" not in cls


CH = ("Erwägungen:\n1. a) Die Beschwerde ist zulässig.\n2.- a) Der Beschwerdeführer rügt eine Verletzung.\n"
      "V.\nDie Kosten trägt der Beschwerdeführer.\n").encode()


def test_numbered_line_inside_a_node():
    cls = _dec(CH, [("g", "r", "reasoning", b"Erw", None, None), ("p", "g", "paragraph", b"1. a)", None, "1.")])
    assert "court_numbered_inside" in cls


def test_split_inline_after_a_paragraph():
    src = "Article 1er : La decision de M. X... est annulee. Article 2 : Notification.\n".encode()
    cls = _dec(src, [("a", "r", "paragraph", b"Article 1er", b"Article 2", "Article 1er"),
                     ("b", "r", "paragraph", b"Article 2", None, "Article 2")])
    assert "court_split_inline" in cls


def test_caption_in_header_and_part_order():
    src = ("COUR DE CASSATION\nSur le moyen unique :\nVu l'article 1134 ;\nAttendu que l'arret a viole ce texte ;\n"
           "PAR CES MOTIFS : CASSE.\n").encode()
    cls = _dec(src, [("h", "r", "header", b"COUR", b"Vu l'", None), ("hc", "h", "heading", b"Sur le moyen", b"Vu l'", None),
                     ("g", "r", "reasoning", b"Vu l'", b"Vu l'", None),
                     ("f", "r", "facts", b"Vu l'", b"PAR CES", None), ("fp", "f", "paragraph", b"Vu l'", b"PAR CES", None),
                     ("o", "r", "operative_part", b"PAR CES", None, None)], family="p6courts")
    assert {"court_caption_in_header", "court_part_order"} <= cls


def test_folio_tail():
    src = "Le contrat a ete resilie par la societe. 10\nQICDRC 2021QICDRC 2021\nLa societe a fait appel.\n".encode()
    cls = _dec(src, [("a", "r", "paragraph", b"Le contrat", b"QICDRC", None), ("n", "r", "note", b"QICDRC", b"La soc", None),
                     ("b", "r", "paragraph", b"La soc", None, None)], family="courts_repo")
    assert "court_folio_tail" in cls


def test_scripts_front_matter_and_attachment():
    src = ("---\ntitle: X\nofficial_url: https://x\n---\n第1條 本辦法依法訂定之。\n第2條 本辦法自發布日施行。\n"
           "金門縣政府編制表.pdf\n").encode()
    rows = [{"tree_id": "t", "node_key": "r", "kind": "act", "segments": [["S", 0, len(src)]], "ext": {}},
            {"tree_id": "t", "node_key": "a", "parent_key": "r", "kind": "provision", "label_raw": "第1條",
             "segments": [["S", 0, src.index("第2條".encode())]], "ext": {}},
            {"tree_id": "t", "node_key": "b", "parent_key": "r", "kind": "provision", "label_raw": "第2條",
             "segments": [["S", src.index("第2條".encode()), len(src)]], "ext": {}}]
    _d, leads = C.check_tree(rows, lambda sha: src if sha == "S" else None, None, "scripts")
    cls = {l[0] for l in leads}
    assert {"front_matter_in_body", "attachment_in_body"} <= cls
    _d, leads = C.check_tree(rows, lambda sha: src if sha == "S" else None, None, "landact")
    assert not {"front_matter_in_body", "attachment_in_body"} & {l[0] for l in leads}


def test_split_mid_with_a_date_read_as_label():
    src = "1.1. In de nacht van\n\n14 op 15 januari 2008 zijn twee leerlingen lastiggevallen.\n".encode()
    cls = _dec(src, [("a", "r", "paragraph", b"1.1.", b"14 op", "1.1."), ("b", "r", "paragraph", b"14 op", None, "14")])
    assert "court_split_mid" in cls


def test_split_mid_in_a_summary_header_only_for_lower_case_continuations():
    src = ("## Sumário\n\nI - A prova testemunhal produzida em audiência está sujeita\n\nà livre apreciação do tribunal.\n\n"
           "Partes: A\n\nB\n").encode()
    cls = _dec(src, [("h", "r", "header", b"## Sum", None, None),
                     ("a", "h", "paragraph", b"I - A", b"\xc3\xa0 livre", "I"), ("b", "h", "paragraph", b"\xc3\xa0 livre", b"Partes", None),
                     ("c", "h", "paragraph", b"Partes", b"B\n", None), ("d", "h", "paragraph", b"B\n", None, None)])
    assert "court_split_mid" in cls
    src2 = "Uitspraak op het hoger beroep tegen de uitspraak van de rechtbank\n\n19 januari 2011, 08/8598\n".encode()
    cls2 = _dec(src2, [("h", "r", "header", b"Uitspraak", None, None), ("a", "h", "paragraph", b"Uitspraak", b"19 jan", None),
                       ("b", "h", "paragraph", b"19 jan", None, None)])
    assert "court_split_mid" not in cls2
