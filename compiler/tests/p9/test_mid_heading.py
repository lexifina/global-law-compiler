"""BE: an article heading after a same-line section heading starts its own provision
(FLAG-60128); a cross-reference inside a section heading does not."""
from collections import Counter
from types import SimpleNamespace

from compiler.frontends.multilang import adapter, corpus, labels

DE = ("Abschnitt 2 - Das Verfahren Unterabschnitt 1 - Gemeinsame Bestimmungen "
      "Art. 25 - Jedes Verfahren beginnt mit einem Antrag.")
XREF = "Section 2 - Des modalités visées à l\x27Art. 5 de la loi du 3 mai 1999"
CHAP = ("KAPITEL II - Abänderungen des Konkursgesetzes vom 8. August 1997 "
        "Art. 2 - Artikel 3 des Konkursgesetzes wird aufgehoben.")


def test_mid_heading_german():
    hd = labels.mid_heading(DE)
    assert hd["key"] == "25"
    assert hd["col"] == DE.index("Art. 25")


def test_mid_heading_cross_reference():
    assert labels.mid_heading(XREF) is None
    assert not [r for r in labels.segment(XREF + "\n", "fr") if r["key"] == "5"]


def test_mid_heading_chapter_segment():
    rows = labels.segment(CHAP + "\n\nArt. 3 - Der Minister ist mit der Ausführung beauftragt.\n", "de")
    assert [r["key"] for r in rows] == ["2", "3"]
    assert rows[0]["col"] == CHAP.index("Art. 2")
    assert rows[1]["col"] == 0


def test_adapter_span_starts_at_article():
    text = DE + "\n"
    A = text.encode()
    keys = SimpleNamespace(node_key=lambda tid, path: str(path))
    nodes = adapter._be_text("t", "k", "th", A, text, "de", corpus.JUR["BE"], "w:test",
                             "x:test", {"_seen": {}}, keys, Counter())
    kinds = [n["kind"] for n in nodes]
    assert kinds == ["heading", "provision"]
    b0 = nodes[1]["segments"][0][1]
    assert A[b0:b0 + 7] == b"Art. 25"
    assert nodes[1]["ext"]["label_key"] == "25"
    h0, h1 = nodes[0]["segments"][0][1:3]
    assert A[h0:h1].decode().startswith("Abschnitt 2") and h1 <= b0


SUB = ("Unterabschnitt 2 - Das Verfahren vor einer ordentlichen Disziplinarbehörde "
       "Art. 32 - Die ordentliche Disziplinarbehörde prüft die Taten.")
SENT = ("Art. 5 - Es handelt sich um: 1. die Rüge, 5. die Entfernung aus dem Dienst. "
        "Art. 6 - Der König legt die Modalitäten fest.\n\nArt. 7 - Wenn ...\n")
COLON = ("Die Kammern haben das Folgende angenommen, und Wir sanktionieren es: KAPITEL I - "
         "Allgemeine Bestimmung Artikel 1 - Vorliegendes Gesetz regelt eine Angelegenheit.")


def test_mid_heading_subsection():
    hd = labels.mid_heading(SUB)
    assert hd["key"] == "32" and hd["col"] == SUB.index("Art. 32")
    up = "SOUS-SECTION 1re - Dispositions communes Art. 4 - Le Roi fixe les modalités."
    assert labels.mid_heading(up)["key"] == "4"


def test_inline_after_sentence_end():
    rows = labels.segment(SENT, "de")
    assert [r["key"] for r in rows] == ["5", "6", "7"]
    assert rows[0]["text"].endswith("aus dem Dienst.")
    assert rows[1]["text"] == "Art. 6 - Der König legt die Modalitäten fest."


def test_inline_after_enacting_colon_and_chapter():
    rows = labels.segment("Art. 2. Notre Ministre est chargé de l\x27exécution.\n\n" + COLON + "\n", "fr")
    assert [r["key"] for r in rows] == ["2", "1"]
    assert rows[1]["text"].startswith("Artikel 1 - Vorliegendes")
    assert rows[1]["scope"] == []  # no key collision, so no restart scope
    assert rows[1]["hcol"] is not None and rows[1]["hcol"] < rows[1]["col"]
    assert rows[0]["text"].endswith("sanktionieren es:")


def test_inline_controls_do_not_split():
    t = ("Art. 7 - Die Strafe gilt gemäss Art. 8 - siehe oben. Er handelt nach Art. 9 - Nein.\n"
         "Art. 8 - Abschnitt IIbis von Buch III Titel VIII Kapitel II des Zivilgesetzbuches gilt. "
         "Art. 12 - Ausser der Reihe.\n"
         "Art. 9 - Artikel 3 wird wie folgt ersetzt: « Er tritt zurück. Art. 10 - Der Rat entscheidet. »\n")
    rows = labels.segment(t, "de")
    assert [r["key"] for r in rows] == ["7", "8", "9"]


def test_adapter_inline_spans():
    A = SENT.encode()
    keys = SimpleNamespace(node_key=lambda tid, path: str(path))
    nodes = adapter._be_text("t", "k", "th", A, SENT, "de", corpus.JUR["BE"], "w:test",
                             "x:test", {"_seen": {}}, keys, Counter())
    prov = [n for n in nodes if n["kind"] == "provision"]
    assert [n["ext"]["label_key"] for n in prov] == ["5", "6", "7"]
    s0, s1 = prov[0]["segments"][0][1:3], prov[1]["segments"][0][1:3]
    assert A[s0[0]:s0[1]].decode().endswith("aus dem Dienst.")
    assert A[s1[0]:s1[1]].decode() == "Art. 6 - Der König legt die Modalitäten fest."
    assert s0[1] <= s1[0]


def test_inline_after_ellipsis():
    rows = labels.segment("Art. 3 - Er handelt. (...) Art. 4 - Weiteres gilt.\n", "de")
    assert [r["key"] for r in rows] == ["3", "4"]
    assert rows[1]["text"].startswith("Art. 4 - Weiteres")


def test_inline_after_enacting_erlassen():
    t = ("Art. 2. Unser Minister ist mit der Ausführung beauftragt.\n\n"
         "Die Regierung hat Folgendes Erlassen: Art. 1 - Erster Satz.\nArt. 2 - Zweiter.\n")
    rows = labels.segment(t, "de")
    assert [r["key"] for r in rows] == ["2", "1", "2"]
    assert rows[1]["text"].startswith("Art. 1 - Erster Satz")


def test_inline_jump_kept_or_dropped():
    big = "Art. 1 - Er handelt.\nArt. 2 - Es gilt. Art. 9 - Sprung weit.\n"
    assert [r["key"] for r in labels.segment(big, "de")] == ["1", "2"]
    fwd = "Art. 1 - Er handelt.\nArt. 2 - Es gilt. Art. 5 - Kleiner Sprung.\nArt. 6 - Weiter.\n"
    assert [r["key"] for r in labels.segment(fwd, "de")] == ["1", "2", "5", "6"]
    back = "Art. 1 - Er handelt.\nArt. 2 - Es gilt. Art. 5 - Kleiner Sprung.\nArt. 3 - Zurück.\n"
    rows = labels.segment(back, "de")
    assert [r["key"] for r in rows] == ["1", "2", "3"]
    assert "Art. 5 - Kleiner Sprung." in rows[1]["text"]  # text kept in the preceding article
