"""FLAG-20198: an NL publisher footnote (a lone ECLI) is a note leaf, never the signature; the signature
stays on the unit that opens it ("Dit arrest is gewezen ...")."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "compiler" / "frontends"))
from p6courts import adapter  # noqa: E402

XML = ('<?xml version="1.0" encoding="utf-8"?><open-rechtspraak>'
       '<uitspraak id="ECLI:NL:HR:2099:1:DOC" xmlns="http://www.rechtspraak.nl/schema/rechtspraak-1.0">'
       '<uitspraak.info><para>HOGE RAAD DER NEDERLANDEN</para></uitspraak.info>'
       '<section role="procesverloop"><title>1 Geding in cassatie</title><para>Het beroep is gericht tegen de '
       'uitspraak van het Hof<footnote-ref linkend="f1"/>.</para></section>'
       '<section role="overwegingen"><title>2 Beoordeling van de klachten</title><para>De klachten falen.</para></section>'
       '<section role="beslissing"><title>3 Beslissing</title><para>De Hoge Raad verklaart het beroep in cassatie '
       'ongegrond.</para><para>Dit arrest is gewezen door de raadsheer A als voorzitter, en uitgesproken in het '
       'openbaar.</para></section>'
       '<footnote id="f1" label="1"><para>ECLI:NL:GHSHE:2099:12.</para></footnote>'
       '</uitspraak></open-rechtspraak>').encode("utf-8")


def _units():
    data, _, _, units, groups, _ = adapter.layout("nl-hr", XML, "application/xml")
    return [(sec, k, data[units[i][0]:units[i][1]].decode()) for sec, m in groups for i, k in m]


def test_footnote_is_note_not_signature():
    u = _units()
    sig = [t for _, k, t in u if k == "signature"]
    notes = [t for _, k, t in u if k == "note"]
    assert any(t.startswith("ECLI:NL:GHSHE:2099:12") for t in notes), u
    assert not any("ECLI:" in t for t in sig), u
    assert any(t.startswith("Dit arrest is gewezen") for t in sig), u


def test_operative_kept():
    u = _units()
    assert any(s == "operative_part" and "verklaart het beroep" in t for s, _, t in u), u
