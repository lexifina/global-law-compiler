"""A Latvian municipal regulation held as one file per point, where the publisher's page printed points 3 to 6
in the file of point 3, each under a counter line (a line holding only the number), and the files of points
4 to 6 hold only their contents entry ("4. punkts"). Every point is one provision with its own text; a
contents entry is a note, never a second body; the closing sentence with no number is a provision without a
point address; the signature, the annex, the explanatory note and the page record are in no provision."""
from _lp_util import build, text, kind

REPEAL = "Ar šo noteikumu spēkā stāšanās dienu spēku zaudē domes 2020. gada saistošie noteikumi Nr. 5/2020."
SIGN = "Novada pašvaldības domes priekšsēdētājs A. Bērziņš"
BODY = ["3. Stipendijas apmērs:", "3.1. 100 euro mēnesī;", "3.2. 150 euro mēnesī.",
        "4", "4. 2.1. apakšpunktā minēto stipendiju izmaksā reizi mēnesī.",
        "5", "5. Stipendiju piešķir uz vienu gadu.",
        "6", "6. Darba devējam ir pienākums informēt pašvaldību, ja:", "6.1. darba līgums ir izbeigts.",
        "7", REPEAL, "8", SIGN,
        "1. pielikums", "Iesniegums stipendijas saņemšanai", "(iesniedzēja paraksts, datums)",
        'Novada pašvaldības saistošo noteikumu "Par atbalstu"', "paskaidrojuma raksts",
        "1. Mērķis un nepieciešamības pamatojums. Noteikumi nosaka atbalsta kārtību.",
        "2. Fiskālā ietekme uz pašvaldības budžetu. Nav.", "1. 3.1. apakšpunkta stipendiāts saņem atbalstu.", SIGN,
        "Tiesību akta pase", "Nosaukums: Par atbalstu Statuss: Spēkā esošs",
        "Satura rādītājs", "1. punkts", "2. punkts", "3. punkts"]
FILES = {"README.md": b"# Par atbalstu\n",
         "pt-001.md": "1. Noteikumi nosaka atbalsta kārtību.\n".encode(),
         "pt-002.md": "2. Atbalstu piešķir pašvaldība.\n".encode(),
         "pt-003.md": ("\n".join(BODY) + "\n").encode(),
         "pt-004.md": "4. punkts\n".encode(), "pt-005.md": "5. punkts\n".encode(),
         "pt-006.md": '6. punkts\n1. pielikums\nPaskaidrojuma raksts\n<div class="\n'.encode()}
OUT_OF_PROVISIONS = ("pielikums", "paskaidrojuma raksts", "Mērķis", "stipendiāts", "Tiesību akta pase",
                     "priekšsēdētājs", "Satura rādītājs", "punkts")


def _out():
    return build(dict(FILES), 6, unit="l:test-lv")


def test_each_point_is_one_provision_with_its_own_text():
    out = _out()
    prov = [p for p in kind(out, "provision") if not p["ext"].get("unnumbered")]
    assert [p["ext"]["provision_candidate"] for p in prov] == ["pt:%d" % i for i in range(1, 7)]
    for i, p in enumerate(prov, 1):
        assert text(out, p).startswith("%d. " % i)
    t = [text(out, p) for p in prov]
    assert t[2].endswith("3.2. 150 euro mēnesī.") and t[3] == BODY[4] and t[4] == BODY[6]
    assert t[5] == BODY[8] + "\n" + BODY[9]
    assert not any(p["ext"].get("address_repeated") for p in kind(out, "provision"))


def test_contents_entries_are_notes_not_second_bodies():
    out = _out()
    stubs = [n for n in kind(out, "note", "contents_list") if n["ext"].get("file") in ("pt-004.md", "pt-005.md", "pt-006.md")]
    assert [text(out, n).split("\n")[0] for n in stubs] == ["4. punkts", "5. punkts", "6. punkts"]
    assert not [p for p in kind(out, "provision") if p["ext"]["file"] != "pt-003.md" and p["ext"]["file"] > "pt-003.md"]


def test_closing_sentence_is_a_provision_without_a_point_address():
    out = _out()
    un = [p for p in kind(out, "provision") if p["ext"].get("unnumbered")]
    assert [text(out, p) for p in un] == [REPEAL]
    assert not un[0]["ext"]["provision_candidate"].startswith("pt:") and un[0]["ext"]["follows"] == "pt:6"
    assert out["_stats"]["provisions"] == 7 and out["_stats"]["unnumbered"] == 1


def test_counters_signature_annex_note_and_page_record_are_in_no_provision():
    out = _out()
    for p in kind(out, "provision"):
        assert not any(w in text(out, p) for w in OUT_OF_PROVISIONS), text(out, p)
    assert [text(out, n) for n in kind(out, "note", "printed_counter")] == ["4", "5", "6", "7", "8"]
    assert [text(out, n) for n in kind(out, "signature")] == [SIGN]
    anx = kind(out, "annex")
    assert len(anx) == 1 and text(out, anx[0]) == "\n".join(BODY[14:17])
    note = kind(out, "note", "explanatory_note")
    assert len(note) == 1 and text(out, note[0]) == "\n".join(BODY[17:23])
    assert text(out, kind(out, "note", "source_page_record")[0]).startswith("Tiesību akta pase")


def test_contents_entry_with_no_printed_body_elsewhere_stays_a_provision():
    out = build({"pt-001.md": "1. Noteikumi nosaka atbalsta kārtību.\n".encode(), "pt-002.md": "2. punkts\n".encode()},
                2, unit="l:test-lv")
    assert [text(out, p) for p in kind(out, "provision")] == ["1. Noteikumi nosaka atbalsta kārtību.", "2. punkts"]
