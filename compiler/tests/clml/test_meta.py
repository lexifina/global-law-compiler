"""Dates (publisher metadata) and stated extent (enacted words) of one CLML file: tests written before meta.py."""
from clml.test_regress_uk import _uk_emit, _ix

M = (b'<Legislation xmlns:ukm="http://www.legislation.gov.uk/namespaces/metadata" NumberOfProvisions="1">'
     b'<ukm:Metadata><ukm:SecondaryMetadata>%s</ukm:SecondaryMetadata>%s</ukm:Metadata>'
     b'<Secondary><Body><P1group><P1><Pnumber>1</Pnumber><P1para><Text>%s</Text></P1para></P1></P1group>%s</Body>'
     b'%s</Secondary></Legislation>')


def doc(meta=b'', text=b'Words.', body_extra=b'', after=b'', unapplied=b''):
    return M % (meta, unapplied, text, body_extra, after)


# Required fields (marked R) and closed lists of tables 6, 18 and 20, copied from schema/core/04_time.txt
# and schema/core/09_added.txt; kept here because the shared harness does not yet carry these tables.
REQUIRED = {
    "version": ["subject", "assertion", "observed_on", "date_basis", "basis"],
    "event": ["subject", "kind", "precision", "evidence", "basis"],
    "extent": ["subject", "territory", "basis"],
}
ENUMS = {
    ("version", "assertion"): {"in_force", "repealed", "not_yet_in_force", "awaiting_appointed_day", "applies"},
    ("version", "date_basis"): {"publisher_metadata", "enacted_words", "amending_act", "commit_time",
                                "release_difference", "none"},
    ("version", "basis"): {"publisher_markup", "rule", "reader_confirmed"},
    ("event", "kind"): {"enacted", "signed", "published", "delivered", "filed", "heard", "registered", "other"},
    ("event", "precision"): {"day", "month", "year", "unknown"},
    ("event", "basis"): {"text", "publisher_metadata", "file_name", "reader_confirmed"},
    ("extent", "basis"): {"stated", "follows_target", "publisher_metadata"},
}


def schema_ok(out):
    """Required fields and closed lists of the three new tables (node keys are added later by run.finish)."""
    for t in ("event", "version", "extent"):
        for r in out.get(t, []):
            assert all(r.get(f) not in (None, "", [], {}) for f in REQUIRED[t]), (t, r)
            for (tt, f), allowed in ENUMS.items():
                if tt == t and f in r:
                    assert r[f] in allowed, (t, f, r[f])


def rows(out, t):
    return out.get(t, [])


def test_made_and_laid():
    x = doc(b'<ukm:Made Date="2019-11-04" Time="11:45:00"/>'
            b'<ukm:Laid Date="2019-11-04" Time="15:30:00" Class="UnitedKingdomParliament"/>'
            b'<ukm:Sifted Date="2019-10-01"/>')
    out = _uk_emit(x)
    ev = {r["ext"]["native"]: r for r in rows(out, "event")}
    assert set(ev) == {"Made", "Laid", "Sifted"}
    assert ev["Made"]["kind"] == "enacted" and ev["Made"]["date"] == "2019-11-04"
    assert ev["Laid"]["kind"] == "other" and ev["Laid"]["ext"]["class"] == "UnitedKingdomParliament"
    assert ev["Sifted"]["kind"] == "other"
    for r in ev.values():
        assert r["subject"] == "w:gb/uksi/2000/1" and r["precision"] == "day" and r["basis"] == "publisher_metadata"
        f, (h, s, e) = r["evidence"]["field"], r["evidence"]["span"]
        assert x[s:e].startswith(b"<" + f.encode())
    schema_ok(out)


def test_enactment_date():
    out = _uk_emit(doc(b'<ukm:EnactmentDate Date="1916-10-31"/>'))
    (r,) = rows(out, "event")
    assert r["kind"] == "enacted" and r["date"] == "1916-10-31" and r["ext"]["native"] == "EnactmentDate"


def test_bad_date_no_row():
    out = _uk_emit(doc(b'<ukm:Made Date="2019-02-30"/>'))
    assert rows(out, "event") == []


def test_coming_into_force_one_date():
    out = _uk_emit(doc(b'<ukm:ComingIntoForce><ukm:DateTime Date="2023-10-26"/></ukm:ComingIntoForce>'))
    (v,) = rows(out, "version")
    assert v["assertion"] == "in_force" and v["valid_from"] == "2023-10-26"
    assert v["date_basis"] == "publisher_metadata" and v["basis"] == "publisher_markup"
    assert v["subject"] == "w:gb/uksi/2000/1" and v["observed_on"]
    assert "parts_unstated" not in v.get("ext", {})
    schema_ok(out)


def test_coming_into_force_several_dates():
    out = _uk_emit(doc(b'<ukm:ComingIntoForce><ukm:DateTime Date="2023-10-26"/><ukm:DateTime Date="2024-04-01"/>'
                       b'</ukm:ComingIntoForce>'))
    vs = rows(out, "version")
    assert [v["valid_from"] for v in vs] == ["2023-10-26", "2024-04-01"]
    assert all(v["ext"]["parts_unstated"] for v in vs)


def test_unapplied_inforce_not_emitted():
    out = _uk_emit(doc(unapplied=b'<ukm:UnappliedEffects><ukm:UnappliedEffect><ukm:InForce Date="2030-01-01"/>'
                       b'</ukm:UnappliedEffect></ukm:UnappliedEffects>'))
    assert rows(out, "version") == [] and rows(out, "event") == []


def test_no_metadata_no_rows():
    out = _uk_emit(doc())
    assert rows(out, "version") == [] and rows(out, "event") == [] and rows(out, "extent") == []


def terr(out):
    return sorted(r["territory"] for r in rows(out, "extent"))


def test_extent_england_and_wales():
    out = _uk_emit(doc(text=b'These Regulations extend to England and Wales.'))
    assert terr(out) == ["gb-eng", "gb-wls"]
    r = rows(out, "extent")[0]
    assert r["basis"] == "stated" and r["subject"] == "w:gb/uksi/2000/1"
    th, s, e = r["evidence"]["span"]
    A = out["_blobs"][th]
    assert A[s:e].decode().startswith("These Regulations extend to England and Wales")
    schema_ok(out)


def test_extent_lists():
    cases = {
        b'This Order extends to England and Wales, Scotland and Northern Ireland.': ["gb-eng", "gb-nir", "gb-sct", "gb-wls"],
        b'This Act extends to England and Wales and Scotland.': ["gb-eng", "gb-sct", "gb-wls"],
        b'These Regulations extend to Scotland only.': ["gb-sct"],
        b'These Regulations extend to Northern Ireland.': ["gb-nir"],
        b'These Rules extend to Great Britain.': ["gb-eng", "gb-sct", "gb-wls"],
        b'This instrument extends to the United Kingdom.': ["gb-eng", "gb-nir", "gb-sct", "gb-wls"],
        b'These Regulations extend to England.': ["gb-eng"],
    }
    for t, want in cases.items():
        assert terr(_uk_emit(doc(text=t))) == want, t


def test_extent_not_read():
    for t in (b'These Regulations shall not extend to the Channel Islands.',
              b'These Regulations extend to England and Wales but apply in relation to England only.',
              b'These Regulations extend to Jersey.',
              b'Regulation 3 extends to Scotland.',
              b'The amendments made by these Regulations have the same extent as the provisions amended.'):
        out = _uk_emit(doc(text=t))
        assert terr(out) == [], t


def test_extent_in_quote_or_notes_ignored():
    q = b'<BlockAmendment><P1><Pnumber>9</Pnumber><P1para><Text>This Order extends to Scotland.</Text></P1para></P1></BlockAmendment>'
    out = _uk_emit(doc(body_extra=b'<P1group><P1><Pnumber>2</Pnumber><P1para><Text>Insert</Text>' + q + b'</P1para></P1></P1group>'))
    assert terr(out) == []
    n = b'<ExplanatoryNotes><P><Text>These Regulations extend to Scotland.</Text></P></ExplanatoryNotes>'
    assert terr(_uk_emit(doc(after=n))) == []


def test_extent_two_statements_no_row():
    out = _uk_emit(doc(text=b'These Regulations extend to Scotland.',
                       body_extra=b'<P1group><P1><Pnumber>2</Pnumber><P1para><Text>These Regulations extend to England.'
                                  b'</Text></P1para></P1></P1group>'))
    assert terr(out) == []
