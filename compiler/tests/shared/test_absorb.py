"""Tests for absorb.py: one planted case per class, plus negatives that must not hit."""
import hashlib

from compiler.tests.shared.absorb import match_line, scan_tree


def tree(text, parts, kind_root="instrument"):
    """parts: list of (kind, label, start_marker, end_marker or None, parent_index or None)."""
    b = text.encode()
    sha = hashlib.sha256(b).hexdigest()
    rows = [{"tree_id": "t:x", "node_key": "n:0", "parent_key": None, "kind": kind_root,
             "label_raw": "", "segments": [[sha, 0, len(b)]]}]
    for i, (kind, label, sm, em, par) in enumerate(parts, 1):
        s = b.index(sm.encode())
        e = b.index(em.encode(), s + 1) if em else len(b)
        rows.append({"tree_id": "t:x", "node_key": "n:%d" % i,
                     "parent_key": "n:%d" % (par or 0), "kind": kind, "label_raw": label,
                     "segments": [[sha, s, e]]})
    return rows, (lambda h: b if h == sha else None)


def high(rows, blob):
    return [(h.cls, h.marker) for h in scan_tree(rows, blob) if h.conf in ("high", "root")]


def test_paragraph_section_inside_section_pl():
    t = "§ 1.\nTekst pierwszy.\n\n§ 2.\nTekst drugi.\n\n§ 3.\nTekst trzeci.\n"
    rows, blob = tree(t, [("provision", "§ 1.", "§ 1.", "§ 2.", None),
                          ("provision", "§ 2.", "§ 2.", None, None)])
    assert ("provision", "§ 3.") in high(rows, blob)


def test_signature_in_article_es():
    t = "Artículo 1.- Apruébase el convenio.\nArtículo 2.- Rige desde hoy.\nPublíquese y archívese.\n"
    rows, blob = tree(t, [("provision", "Artículo 1", "Artículo 1", "Artículo 2", None),
                          ("provision", "Artículo 2", "Artículo 2", None, None)])
    assert [c for c, _ in high(rows, blob)] == ["signature"]


def test_chapter_before_article_es():
    t = "Artículo 3.- Texto.\nCAPÍTULO II\nDe las sanciones\nArtículo 4.- Texto.\n"
    rows, blob = tree(t, [("provision", "Artículo 3", "Artículo 3", "Artículo 4", None),
                          ("provision", "Artículo 4", "Artículo 4", None, None)])
    assert ("division", "CAPÍTULO II") in high(rows, blob)


def test_operative_part_in_reasoning_fr():
    t = "Motifs\nLa Cour considère que le recours est fondé.\nPAR CES MOTIFS\nArticle 1er : La décision est annulée.\n"
    rows, blob = tree(t, [("reasoning", "", "Motifs", None, None)], kind_root="decision")
    assert "judgment" in [c for c, _ in high(rows, blob)]


def test_annex_after_last_article_pt():
    t = "Artigo 1.º\nTexto.\nArtigo 2.º\nTexto final.\nANEXO\nTabela de taxas\n"
    rows, blob = tree(t, [("provision", "Artigo 1.º", "Artigo 1", "Artigo 2", None),
                          ("provision", "Artigo 2.º", "Artigo 2", None, None)])
    assert ("annex", "ANEXO") in high(rows, blob)


def test_id_signature_and_lampiran():
    t = "Pasal 1\nTeks.\nPasal 2\nTeks akhir.\n\nDitetapkan di Jakarta\npada tanggal 1 Mei 2020\nLAMPIRAN I\nDaftar\n"
    rows, blob = tree(t, [("provision", "Pasal 1", "Pasal 1", "Pasal 2", None),
                          ("provision", "Pasal 2", "Pasal 2", None, None)])
    cls = [c for c, _ in high(rows, blob)]
    assert "signature" in cls and "annex" in cls


def test_dup_label_adjacent():
    t = "Article 5.\nText one.\nArticle 5.\nText two.\n"
    rows, blob = tree(t, [("provision", "Article 5", "Article 5.\nText one", "Article 5.\nText two", None),
                          ("provision", "Article 5", "Article 5.\nText two", None, None)])
    assert ("dup_label", "article 5") in high(rows, blob)


def test_dup_label_not_adjacent_is_not_hit():
    # a second act in the same file restarts numbering: § 1, § 2, § 1
    t = "§ 1.\nA.\n§ 2.\nB.\n§ 1.\nC.\n"
    rows, blob = tree(t, [("provision", "§ 1", "§ 1.\nA", "§ 2.", None),
                          ("provision", "§ 2", "§ 2.", "§ 1.\nC", None),
                          ("provision", "§ 1", "§ 1.\nC", None, None)])
    assert [c for c, _ in high(rows, blob) if c == "dup_label"] == []


def test_negative_section_cross_reference():
    assert match_line("Section 2.5 of this bill applies") is None
    assert match_line("Article 5 of the Treaty") is None
    assert match_line("Section 6033(a)") is None


def test_negative_citation_wrapped_line():
    t = ("Section 1.\nThe amount shall be computed in accordance with the rules laid down in\n"
         "Section 4. of the Principal Act.\nSection 2.\nText.\n")
    rows, blob = tree(t, [("provision", "Section 1", "Section 1.", "Section 2.", None),
                          ("provision", "Section 2", "Section 2.", None, None)])
    assert high(rows, blob) == []


def test_negative_law_report_citation_de():
    assert match_line("FamRZ 2018, 950") is None


def test_negative_quoted_text_after_as_follows():
    t = "Article 1.\nArticle 7 of the Act is replaced by the following:\n“Article 7.\nNew text.”\nArticle 2.\nText.\n"
    rows, blob = tree(t, [("provision", "Article 1", "Article 1.", "Article 2.", None),
                          ("provision", "Article 2", "Article 2.", None, None)])
    assert high(rows, blob) == []


def test_negative_enacting_in_preamble():
    t = "O PRESIDENTE DA REPÚBLICA\nFaço saber que o Congresso decreta:\nDECRETA:\nArt. 1º Texto.\n"
    rows, blob = tree(t, [("preamble", "", "O PRESIDENTE", "Art. 1", None),
                          ("provision", "Art. 1", "Art. 1", None, None)])
    assert high(rows, blob) == []


def test_negative_paragraph_sign_inside_article_br():
    t = "Art. 1º Fica criado o programa.\n§ 1º O programa terá duração de um ano.\n§ 2º Revoga-se.\nArt. 2º Vigência.\n"
    rows, blob = tree(t, [("provision", "Art. 1", "Art. 1", "Art. 2", None),
                          ("provision", "Art. 2", "Art. 2", None, None)])
    assert [c for c, _ in high(rows, blob) if c == "provision"] == []


def test_negative_signature_inside_signature_node():
    t = "Article 1.\nText.\nFait à Paris, le 1er mars 2020.\nLe Premier ministre,\n"
    rows, blob = tree(t, [("provision", "Article 1", "Article 1", "Fait à", None),
                          ("signature", "", "Fait à", None, None)])
    assert high(rows, blob) == []


def test_preamble_holding_sections_is_hit():
    t = "Uchwała nr 1\nNa podstawie art. 18 ustawy\n§ 1.\nA.\n§ 2.\nB.\n§ 3.\nC.\n"
    rows, blob = tree(t, [("preamble", "", "Uchwała", None, None)])
    assert len([c for c, _ in high(rows, blob) if c == "provision"]) >= 2


def test_multilingual_markers():
    for line, cls in [("Điều 3. Hiệu lực", "provision"), ("제2조(정의)", "provision"),
                      ("第十二条　前条の規定", "provision"), ("Статья 4.", "provision"),
                      ("MADDE 5 –", "provision"), ("Članak 7.", "provision"),
                      ("المادة 3 -", "provision"), ("Pasal 9", "provision"),
                      ("BAB II", "division"), ("第3章", "division"), ("Hoofdstuk 2", "division"),
                      ("별표 1", None), ("Nơi nhận:", "signature"), ("SENTENCJA", "judgment"),
                      ("Entscheidungsgründe", "judgment")]:
        m = match_line(line)
        assert (m[0] if m else None) == cls or (cls is None and m and m[0] == "annex"), (line, m)


def test_enacting_closing_preamble_ch_is_not_hit():
    t = "Präambel\n\nDer Schweizerische Bundesrat,\n\ngestützt auf Artikel 4,\n\nverordnet:\n"
    rows, blob = tree(t, [("provision", "Präambel", "Präambel", None, None)])
    assert "enacting" not in [c for c, _ in high(rows, blob)]


def test_judgment_own_heading_pt_is_not_hit():
    t = "ISTO POSTO\nACORDAM\nos Ministros da Quarta Turma, por unanimidade, negar provimento.\n"
    rows, blob = tree(t, [("operative_part", "", "ISTO POSTO", None, None)], kind_root="decision")
    assert "judgment" not in [c for c, _ in high(rows, blob)]


def test_dispositivo_in_running_text_is_not_hit():
    t = "Fundamentação\nVIOLAÇÃO DIRETA E LITERAL A\nDISPOSITIVO DA CONSTITUIÇÃO FEDERAL. INOCORRÊNCIA.\n"
    rows, blob = tree(t, [("paragraph", "", "Fundamentação", None, None)], kind_root="decision")
    assert "judgment" not in [c for c, _ in high(rows, blob)]


def test_wrapped_abbreviation_citation_hu_is_not_hit():
    t = "1. §\nA Ve. 78. § (1) bekezdésének első mondata nem a Ve.\n130. § (1) bekezdésével van kapcsolatban.\n"
    rows, blob = tree(t, [("provision", "1. §", "1", None, None)])
    assert "provision" not in [c for c, _ in high(rows, blob)]


def test_quoted_node_is_low():
    t = "«\nArt. 7\n-bis\n(Permesso)\nArt. 8\nTesto»\n"
    rows, blob = tree(t, [("paragraph", "", "«", None, None)])
    assert high(rows, blob) == [] or all(c != "provision" for c, _ in high(rows, blob))


def test_article_heading_appendix_is_not_hit():
    t = "Article 38\nAppendix\nThe appendix to this Charter shall form an integral part of it.\n"
    rows, blob = tree(t, [("provision", "Article 38", "Article 38", None, None)])
    assert "annex" not in [c for c, _ in high(rows, blob)]


def test_hu_section_inside_preamble_still_hit():
    t = "A Kormány rendelete\n1. §\nSzöveg.\n2. §\nSzöveg.\n3. §\nVége.\n"
    rows, blob = tree(t, [("preamble", "", "A Kormány", None, None)])
    assert len([c for c, _ in high(rows, blob) if c == "provision"]) >= 2


# ---- v3: shared markers (patches/shared-absorb.patch), descendant holes, touching segments, quote extent, reopened trees
def test_shared_patch_markers_recall():
    for line, cls in [("Beilage 2", "annex"), ("2. melléklet", "annex"), ("PRILOG II", "annex"),
                      ("Geschehen zu Bern am 3. März 2001", "signature"), ("Ordiniamo che il presente decreto", "signature"),
                      ("Given under my Seal at Port Louis", "signature"), ("Promulgado em 4 de maio", "signature"),
                      ("Голова Верховної Ради України", "signature"), ("AUX MOTIFS QUE", "judgment"),
                      ("ONTSTAAN EN LOOP VAN HET GEDING", "judgment"), ("Judgment", "judgment")]:
        m = match_line(line)
        assert m and m[0] == cls, (line, m)


def test_grandchild_in_child_hole_not_counted_by_grandparent():
    t = "Division 1\nArticle 1\nHeading\nText.\nArticle 2\nMore.\n"
    b = t.encode(); sha = hashlib.sha256(b).hexdigest()
    a1, a2 = b.index(b"Article 1"), b.index(b"Article 2")
    h = b.index(b"Heading")
    rows = [{"tree_id": "t:x", "node_key": "n:0", "parent_key": None, "kind": "division", "label_raw": "Division 1",
             "segments": [[sha, 0, a1]]},
            {"tree_id": "t:x", "node_key": "n:1", "parent_key": "n:0", "kind": "provision", "label_raw": "Article 1",
             "segments": [[sha, a1, h], [sha, h + 8, a2]]},
            {"tree_id": "t:x", "node_key": "n:2", "parent_key": "n:1", "kind": "heading", "label_raw": "",
             "segments": [[sha, h, h + 8]]},
            {"tree_id": "t:x", "node_key": "n:3", "parent_key": "n:0", "kind": "provision", "label_raw": "Article 2",
             "segments": [[sha, a2, len(b)]]}]
    rows[0]["segments"] = [[sha, 0, len(b)]]
    assert high(rows, lambda x: b if x == sha else None) == []


def test_touching_segments_line_read_whole():
    t = "Artículo 1.- Texto.\nArtículo 2.- Otro.\n"
    b = t.encode(); sha = hashlib.sha256(b).hexdigest()
    a2 = b.index("Artículo 2".encode())
    cut = a2 + 3
    rows = [{"tree_id": "t:x", "node_key": "n:0", "parent_key": None, "kind": "instrument", "label_raw": "", "segments": [[sha, 0, 0]]},
            {"tree_id": "t:x", "node_key": "n:1", "parent_key": "n:0", "kind": "provision", "label_raw": "Artículo 1",
             "segments": [[sha, 0, cut], [sha, cut, len(b)]]}]
    assert ("provision", "Artículo 2.") in high(rows, lambda x: b if x == sha else None)


def test_marker_after_closed_quote_is_high():
    t = "«Art. 7-bis. Testo inserito.»\nPAR CES MOTIFS\nArt. 8\nAltro.\n"
    rows, blob = tree(t, [("provision", "", "«Art. 7-bis", None, None)])
    assert ("provision", "Art. 8") in high(rows, blob)
    t2 = "«Art. 7-bis. Testo inserito.\nArt. 8\nancora citato.»\n"
    rows2, blob2 = tree(t2, [("provision", "", "«Art. 7-bis", None, None)])
    assert ("provision", "Art. 8") not in high(rows2, blob2)


def test_reopened_tree_id_rejected(tmp_path):
    import json
    from compiler.tests.shared.absorb import iter_trees
    (tmp_path / "tables").mkdir()
    rows = [{"tree_id": "A"}, {"tree_id": "B"}, {"tree_id": "A"}]
    (tmp_path / "tables" / "node.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    try:
        list(iter_trees(str(tmp_path)))
    except ValueError:
        return
    raise AssertionError("reopened tree_id accepted")


def test_flag40247_continuation_and_opening_formula_low():
    t = "1. Scope.\nThis Order applies.\nPart I\nof the Foreign Judgments (Reciprocal Enforcement) Act, 1933, shall extend to it.\n"
    rows, blob = tree(t, [("provision", "1.", "1. Scope.", None, None)])
    assert not any(c == "division" for c, _ in high(rows, blob))
    t2 = "Wstęp.\nPrezydent Rzeczypospolitej Polskiej\npodaje do wiadomości:\nArt. 1. Tekst.\n"
    rows2, blob2 = tree(t2, [("preamble", "", "Wstęp.", None, None)])
    assert not any(c == "signature" for c, _ in high(rows2, blob2))
    # control: a real Part heading inside a provision stays high
    t3 = "1. Scope.\nThis Order applies.\nPART 2\nGENERAL\n"
    rows3, blob3 = tree(t3, [("provision", "1.", "1. Scope.", None, None)])
    assert any(c == "division" for c, _ in high(rows3, blob3))


def test_thai_numerals_do_not_crash():
    t = "มาตรา ๑ ข้อความ\nมาตรา ๒ ข้อความ\n"
    rows, blob = tree(t, [("provision", "๑", "มาตรา ๑", None, None)])
    list(scan_tree(rows, blob))


def test_negative_sr_amended_text_after_glasi():
    t = "Члан 1.\nУ Закону о порезу, члан 27. мења се и гласи:\nЧлан 27.\nНови текст.\nЧлан 2.\nТекст.\n"
    rows, blob = tree(t, [("provision", "Члан 1.", "Члан 1.", "Члан 2.", None),
                          ("provision", "Члан 2.", "Члан 2.", None, None)])
    assert high(rows, blob) == []


def test_negative_sr_latn_amended_text_after_glasi():
    t = "Član 1.\nU Zakonu o porezu, član 27. menja se i glasi:\nČlan 27.\nNovi tekst.\nČlan 2.\nTekst.\n"
    rows, blob = tree(t, [("provision", "Član 1.", "Član 1.", "Član 2.", None),
                          ("provision", "Član 2.", "Član 2.", None, None)])
    assert high(rows, blob) == []


def test_sr_unsplit_article_still_hit():
    t = "Члан 1.\nТекст први.\nЧлан 2.\nТекст други.\nЧлан 3.\nТекст трећи.\n"
    rows, blob = tree(t, [("provision", "Члан 1.", "Члан 1.", "Члан 3.", None),
                          ("provision", "Члан 3.", "Члан 3.", None, None)])
    assert ("provision", "Члан 2.") in high(rows, blob)
