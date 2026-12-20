"""Bundesgesetzblatt issue mastheads as the text layer reads them (gazette adapter: bgbl_word, issue_sheet,
issue_contents, printed_lines; FX4, 18 Dec 2026).

Real text: 2:de-bgbl teil-2/1962/003-04 (OCR of page images: masthead column with blank lines, the issue's
contents list, then the first text) and teil-1/1979/024-06 (text layer: 'Bundesgesetzhla tt'). Before the
repair the masthead lines ('Teil II', year, issue date, contents header) and the contents list were the first
words of the text's provision, and the OCR extraction note was a provision of its own.
"""
from compiler.frontends.gazette.adapter import layout, issue_sheet, bgbl_word

OCR = """# Bekanntmachung über den Geltungsbereich des Abkommens über die Internationale Finanz-Corporation

- Fundstelle: BGBl. II 1962 Nr. 3 (Nr. 3, ausgegeben am 1962-02-08)
- Datum des Gesetzes/der Verordnung: 1962-01-04
- PDF: https://media.offenegesetze.de/bgbl2/1962/bgbl2_1962_3.pdf#page=2

## Text

Text: OCR (Tesseract, deu) der Seitenbilder der PDF-Ausgabe, ungeprüft (die PDF-Ausgabe hat keine Textschicht); zweispaltige Seiten können verschränkt erscheinen.

<!-- Seite 1 -->
Bundesgesetzblatt |

Teil II

1962

Ausgegeben zu Bonn am 8. Februar 1962

Nr. 3

Tag Inhalt . Seite
20. 1.62 Verordnung zur Aufhebung der Verordnung über Verbilligung von Gasöl für die Hochsee-,
Küsten- und Binnenschiffahrt ....000e RR RR KR RR 21
12.12.61 Bekanntmachung über den Geltungsbereich des Übereinkommens Nr. 97 der Internationalen
Arbeitsorganisation über Wanderarbeiter .....0.000000000 nr RKREKKRKRRR HELn 22


Dieser Nummer liegen die zeitliche Übersicht für Teil II des Bundesgesetzblattes, Jahrgang 1961, und je ein Titel-
blatt für die zwei Bände des Jahrgangs bei.

Verordnung zur Aufhebung der Verordnung
über Verbilligung von Gasöl für die Hochsee-, Küsten- und Binnenschiffahrt

Vom 20. Januar 1962

Auf Grund des $ 2 Abs. 2 des Gesetzes zur Auf-
hebung und Ergänzung von Vorschriften auf dem
"""

TEXT_LAYER = """<!-- Seite 1 -->
Nr. 24 -    Tag der Ausgabe: Bonn, den 18. Mai 1979                                                543
Bundesgesetzhla tt
Teil II
Nr. 21, ausgegeben am 17. Mai 1979
Tag                                                          Inhalt                                                            Seite
"""


def _text(lines, c):
    return " ".join(t.strip() for t in lines[c["a"]:c["b"]] if t.strip())


def test_ocr_masthead_contents_and_note_leave_the_provision():
    lines, _, front, chunks, whole = layout(OCR)
    assert not whole
    assert any(f[3].get("role") == "extraction_note" and lines[f[1]].startswith("Text: OCR") for f in front)
    cont = [c for c in chunks if c["path"] == ["cont"]]
    assert len(cont) == 1
    assert _text(lines, cont[0]).startswith("<!-- Seite 1 --> Bundesgesetzblatt | Teil II 1962 Ausgegeben")
    assert _text(lines, cont[0]).endswith("Nr. 3 Tag Inhalt . Seite")
    toc = [c for c in chunks if c.get("note_role") == "issue_contents"]
    assert len(toc) == 1
    assert _text(lines, toc[0]).startswith("20. 1.62 Verordnung zur Aufhebung")
    assert _text(lines, toc[0]).endswith("des Jahrgangs bei.")
    body = [c for c in chunks if c["path"] not in (["cont"],) and not c.get("note_role")]
    assert _text(lines, body[0]).startswith("Verordnung zur Aufhebung der Verordnung über Verbilligung")
    assert all("Teil II" not in _text(lines, c) for c in body)
    assert all("Text: OCR" not in _text(lines, c) for c in chunks)


def test_text_layer_masthead_with_damaged_word():
    lines = TEXT_LAYER.split("\n")
    assert bgbl_word(lines[2])
    assert issue_sheet(lines, 2, len(lines)) == 6     # through the contents header 'Tag Inhalt Seite'


def test_masthead_word_alone_is_required():
    assert bgbl_word("B n nclesgesetzbla tt") and bgbl_word("Bundesgesetzblatt '") and bgbl_word("B t111d esgesetzblatt")
    assert not bgbl_word("Bundesgesetzblatt Teil II S. 1234")          # a citation, not the masthead word
    assert not bgbl_word("Bundesgesetzblattes")
    cited = ["Bundesgesetzblatt", "Teil II", "der Vertrag wird nachstehend veröffentlicht."]
    assert issue_sheet(cited, 0, len(cited)) is None                  # the part alone is no masthead
