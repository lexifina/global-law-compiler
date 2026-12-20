"""FLAG-10227: an annex read inside an unmarked region nests in the division still open, so no division
straddles a sibling annex (C02/C03). Synthetic text in the layout of BGBl I 2023 Nr. 115 (no corpus access)."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass

BGBL = ("# Verordnung zur Neuordnung des Rechts über bestimmte Lebensmittel\n\n"
        "- Fundstelle: BGBl. 2023 I Nr. 115 vom 2023-04-28\n- Typ: Verordnung\n\n"
        "## regelungstext (https://www.recht.bund.de/bgbl/1/2023/115/regelungstext.pdf)\n\n"
        "Text aus der PDF-Datei (Textschicht).\n\nBundesgesetzblatt\n\n2023\n\nTeil I\n"
        "Ausgegeben zu Bonn am 28. April 2023\n\nNr. 115\n\nVerordnung zur Neuordnung\nVom 20. April 2023\n\n"
        "Seite 2 von 13\n\nArtikel 1\nVerordnung über Lebensmittel für bestimmte Verbrauchergruppen\n"
        "Abschnitt 1\nAnwendungsbereich\n§1\nAnwendungsbereich (1) Diese Verordnung regelt die Anforderungen.\n"
        "Abschnitt 2\nAnzeige\n§2\nAnzeige (1) Wer ein Lebensmittel in den Verkehr bringt, zeigt es an.\n"
        "§4\nRückstände (1) Die Gehalte nach Anlage 1 dürfen nicht überschritten werden.\n\n"
        "Seite 9 von 13\n\nAnlage 1 (zu § 4 Absatz 2 Satz 1 Nummer 2)\nSpezifische Rückstandshöchstgehalte\n"
        "Wirkstoff Höchstgehalt\nCadusafos 0,006\n\n"
        "Seite 10 von 13\n\nAnlage 2 (zu § 4 Absatz 2 Satz 2)\nWirkstoffe, die nicht verwendet werden dürfen\n"
        "Disulfoton\n\nSeite 11 von 13\n\nArtikel 2\nÄnderung der Tabakerzeugnisverordnung\n"
        "In Anlage 1 Nummer 1 wird die Angabe gestrichen.\n\nArtikel 3\nInkrafttreten\n"
        "Diese Verordnung tritt am Tag nach der Verkündung in Kraft.\n").encode()


def overlaps(b):
    by = {}
    for n in b.rows("node"):
        s = n["segments"][0]
        if s[2] > s[1]:
            by.setdefault(n["parent_key"], []).append((s[1], s[2], n["kind"]))
    bad = []
    for v in by.values():
        v.sort()
        bad += [(x, y) for x, y in zip(v, v[1:]) if y[0] < x[1]]
    return bad


def test_unmarked_annex_does_not_straddle_division():
    b, [(tid, st)] = bundle([(rec("0115", unit="2:de-bgbl", path="teil-1/2023/0115.md"), BGBL)])
    assert overlaps(b) == []
    ann = [n for n in b.rows("node") if n["kind"] == "annex"]
    assert len(ann) == 2 and st["annexes"] == 2
    for n in ann:                                 # each annex keeps its own words, heading line first
        s0, e0 = n["segments"][0][1], n["segments"][0][2]
        assert BGBL[s0:e0].decode().startswith("Anlage ")
    all_pass(b)
