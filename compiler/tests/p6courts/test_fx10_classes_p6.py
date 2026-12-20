"""FX10 (18 Dec 2026): p6courts defect classes found by V12 (FR A/B, PL P1/P2/P4/P6) and the German signing block.
Texts follow the held layouts of fr-cass/JURITEXT000007017725 and JURITEXT000006952830, pl-nsa/422FF0D4E0 and
24A4B49CCE, and the BVerwG decisions with an order on the value in dispute after the signatures."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "compiler" / "frontends"))
from p6courts import adapter  # noqa: E402


def lay(text, court):
    addresses = {}
    data, method, basis, units, groups, s = adapter.layout(court, text.encode(), "text/plain", addresses)
    rows = [(sec, k, units[i][2], addresses.get(i, (None,))[0]) for sec, lst in groups for i, k in lst]
    return rows


def test_fr_ground_caption_opens_reasons_not_header():
    t = ("Sur la recevabilité du pourvoi incident :\n\nAttendu que, pour s'opposer à la recevabilité, les consorts "
         "soutiennent que le pourvoi est tardif ;\n\nD'où il suit que le pourvoi incident est recevable ;\n\n"
         "PAR CES MOTIFS :\n\nREJETTE le pourvoi ;\n")
    rows = lay(t, "fr-cass")
    assert rows[0][:2] == ("reasoning", "heading") and rows[0][2].startswith("Sur la recevabilité")
    assert not any(sec == "header" for sec, *_ in rows)


def test_fr_visa_after_caption_stays_in_reasons():
    t = ("Sur le moyen unique : Vu l'article 4 de la loi du 11 février 1950 ;\n\nAttendu, selon ce texte, que le "
         "droit de grève s'exerce dans le cadre des lois ;\n\nQu'en statuant ainsi, l'arrêt a violé le texte susvisé ;"
         "\n\nPAR CES MOTIFS : CASSE.\n")
    rows = lay(t, "fr-cass")
    assert [sec for sec, *_ in rows if sec != "operative_part"] == ["reasoning"] * 3
    assert not any(sec == "facts" for sec, *_ in rows)


def test_fr_recital_before_later_caption_keeps_reasons_start():
    t = ("Attendu que, par décision du 3 avril 2006, le premier président a alloué une indemnité ;\n\n"
         "Sur le préjudice matériel :\n\nAttendu que la demande est fondée ;\n\nPAR CES MOTIFS :\n\nINFIRME la décision ;\n")
    rows = lay(t, "fr-cass")
    assert rows[0][0] == "reasoning" and rows[0][2].startswith("Attendu que, par décision")


def test_fr_header_report_line_is_not_a_ground():
    t = ("LA COUR,\n\nSur le rapport de M. le conseiller X, les observations de la société Y :\n\n"
         "Attendu que le pourvoi est recevable ;\n\nPAR CES MOTIFS :\n\nREJETTE le pourvoi ;\n")
    rows = lay(t, "fr-cass")
    assert [r[0] for r in rows[:2]] == ["header", "header"]


DE = ("BUNDESVERWALTUNGSGERICHT\n\nURTEIL\n\nIm Namen des Volkes\n\nfür Recht erkannt:\n\n"
      "Die Revision wird zurückgewiesen.\n\nG r ü n d e :\n\nI\n\n1   Der Kläger begehrt eine Genehmigung.\n\n"
      "II\n\n2   Die Revision ist unbegründet.\n\n3   Die Kostenentscheidung folgt aus § 154 Abs. 2 VwGO.\n\n"
      "Dr. Nolte                  Krauß                    Guttenberger\n\n"
      "Schipper                   Brandt\n\nBeschluss\n\nDer Wert des Streitgegenstandes wird auf 15 000 € festgesetzt.\n\n"
      "Dr. Nolte                  Krauß                    Guttenberger\n\n"
      "Sachgebiet:                         BVerwGE:     nein\n\nRechtsquellen:\n\nVwGO § 154 Abs. 2\n")


def test_de_judges_names_are_a_signature_and_what_follows_stands_beside_the_reasons():
    rows = lay(DE, "de-bverwg")
    sig = [r for r in rows if r[1] == "signature"]
    assert len(sig) == 3 and sig[0][0] == "reasoning" and all(r[0] == "body" for r in sig[1:])
    after = rows[rows.index(sig[0]) + 1:]
    assert after and all(sec == "body" for sec, *_ in after)
    assert ("body", "heading", "Beschluss", None) in after


def test_de_name_columns_need_two_names_and_no_digits():
    assert adapter._de_signers("Dr. Bier            Prof. Dr. Korbmacher            Dr. Martini")
    assert adapter._de_signers("Prof. Dr. Dr. h.c. Rennert    Dr. von Heimburg    Dr. Deiseroth")
    assert not adapter._de_signers("Kläger zu 1     :     15 000 €")
    assert not adapter._de_signers("Baurecht                 Fachpresse: ja")
    assert not adapter._de_signers("Beamtenrecht              Besoldungsrecht")
    assert adapter._de_signers("Albrecht                  Dr. Ruprecht")
    assert not adapter._de_signers("Dr. Bier")


PL = ("SENTENCJA\n\nNaczelny Sąd Administracyjny postanawia: oddala skargę kasacyjną.\n\nUZASADNIENIE\n\n"
      "1. Wyrok Sądu pierwszej instancji.\n\n1.1. Wyrokiem z dnia 4 lutego 2019 r. Sąd oddalił skargę.\n\n"
      "1.2 Stan sprawy Sąd ustalił następująco.\n\n"
      "2. Wnioskiem z dnia 29 grudnia 2015 r. skarżący wskazał, że projekt rozpatrywany był indywidualnie\n\n"
      "i wykazywał cechy utworu.\n\n3. Naczelny Sąd Administracyjny zważył, co następuje:\n\n"
      "3.1. Skarga kasacyjna nie ma usprawiedliwionych podstaw.\n\n4. Istotę sporu stanowi wysokość kosztów.\n")


def test_pl_numbered_paragraphs_points_rubrics_and_broken_sentences():
    rows = lay(PL, "pl-nsa")
    by = {r[2][:6]: r for r in rows}
    assert by["1. Wyr"][1] == "heading" and by["1. Wyr"][3] == "1."
    assert by["1.1. W"][3] == "1.1." and by["1.2 St"][3] == "1.2"
    assert by["2. Wni"][1] == "paragraph" and by["2. Wni"][3] == "2."
    assert by["2. Wni"][2].endswith("i wykazywał cechy utworu.") and not any(r[2].startswith("i wykazywał") for r in rows)
    assert by["3. Nac"][1] == "heading" and by["3.1. S"][3] == "3.1."
    assert by["4. Ist"][3] == "4."


def test_pl_list_items_are_not_joined():
    t = ("UZASADNIENIE\n\nSkarżący zarzucił naruszenie\n\na) art. 22 ust. 9 pkt 3 ustawy,\n\nb) art. 120 Ordynacji podatkowej\n\n"
         "- przez błędną wykładnię\n\n- przez niewłaściwe zastosowanie\n")
    rows = lay(t, "pl-nsa")
    assert any(r[2].startswith("a) art. 22") for r in rows) and any(r[2].startswith("- przez niewłaściwe") for r in rows)


def test_de_roman_mark_after_an_opening_paragraph_opens_divisions():
    t = ("BUNDESVERWALTUNGSGERICHT\n\nBESCHLUSS\n\nbeschlossen:\n\nDie Beschwerde wird zurückgewiesen.\n\n"
         "Gründe:\n\n1   Die Beschwerde hat keinen Erfolg.\n\nI\n\n2   Der Kläger begehrt eine Genehmigung.\n\n"
         "3   Das Gericht hat die Klage abgewiesen.\nII\n\n4   Die Revision ist nicht zuzulassen.\n")
    rows = lay(t, "de-bverwg")
    assert ("reasoning", "heading", "I", None) in rows and ("reasoning", "heading", "II", None) in rows
    assert not any(r[2].endswith("II") and r[1] == "paragraph" for r in rows)


def test_de_caption_sharing_a_block_is_its_own_heading():
    t = ("BUNDESVERWALTUNGSGERICHT\n\nBESCHLUSS\n\nbeschlossen:\n\nDie Beschwerde wird verworfen.\n\n"
         "Gründe:\nDie Beschwerde ist unzulässig, weil sie verspätet ist.\n")
    rows = lay(t, "de-bverwg")
    assert ("reasoning", "heading", "Gründe:", None) in rows
    assert any(r[2].startswith("Die Beschwerde ist unzulässig") and r[1] == "paragraph" for r in rows)


def test_fr_recital_before_the_first_caption_opens_the_reasons():
    t = ("LA COUR,\n\nAttendu, selon l'arrêt attaqué, que M. X... a été licencié ;\n\nSur le premier moyen :\n\n"
         "Attendu que la société fait grief à l'arrêt de statuer ainsi ;\n\nPAR CES MOTIFS :\n\nREJETTE le pourvoi ;\n")
    rows = lay(t, "fr-cass")
    assert rows[0][0] == "header" and rows[1][0] == "reasoning" and rows[1][2].startswith("Attendu, selon")


def test_pl_parenthesis_and_list_item_continuations_join():
    t = ("UZASADNIENIE\n\nSąd rozpoznał sprawę zgodnie z jej wnioskami\n\n(na zasadzie art. 188 p.p.s.a.).\n\n"
         "Skarżący zarzucił:\n\n- nie rozważenie instytucji udziałów nadobowiązkowych\n\npodczas gdy ocena była inna.\n\n"
         "(iii) art. 2 ust. 3 dyrektywy.\n")
    rows = lay(t, "pl-nsa")
    assert any(r[2].startswith("Sąd rozpoznał") and r[2].endswith("p.p.s.a.).") for r in rows)
    assert any(r[2].startswith("- nie rozważenie") and r[2].endswith("była inna.") for r in rows)
    assert any(r[2].startswith("(iii)") for r in rows)
