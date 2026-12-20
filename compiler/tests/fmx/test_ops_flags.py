"""Operational review flags 30112, 30113, 30114, 30116, 30117 (fmx frontend): CELEX addresses, publication bundles,
NFC across text pieces, namespace-bound names."""
from types import SimpleNamespace

import pytest

from compiler.frontends.fmx import adapter
from compiler.ids import keys

BASE = "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX"
ACT = "31964L0432"
HELD = {ACT, "12016E/TXT", "12016M/TXT"}


def link(uri, own="-", held=HELD):
    return adapter.resolve(SimpleNamespace(name="LINK", attrs={"URI": uri}), held, own)


# ---- 30112 CELEX addresses -------------------------------------------------------------------------
@pytest.mark.parametrize("sep", [":", "%3A", "="])
def test_celex_original(sep):
    r = link(BASE.replace("CELEX", "CELEX") + sep + ACT)
    assert r["resolution"] == "resolved" and r["target_instrument"] == adapter.work_of(ACT)


def test_consolidation_names_basic_act():
    r = link(BASE + ":01964L0432-20150101")
    assert r["resolution"] == "resolved"
    assert r["target_instrument"] == adapter.work_of(ACT)
    assert r["consolidation_date"] == "20150101"


@pytest.mark.parametrize("t", ["12016E/TXT", "12016M/TXT"])
def test_treaty_exact(t):
    r = link(BASE + ":" + t)
    assert r["resolution"] == "resolved" and r["target_instrument"] == adapter.work_of(t)


def test_treaty_bundle_not_a_treaty():
    assert not link(BASE + ":12016ME/TXT").get("target_instrument")


@pytest.mark.parametrize("own", ["-", ACT])
def test_other_host_is_out_of_scope(own):
    r = link("https://example.org/?uri=CELEX:" + ACT, own)
    assert r["resolution"] == "out_of_scope" and not r.get("target_instrument")


def test_eli_upper_case_type():
    assert adapter.celex_of_uri("https://data.europa.eu/eli/DIR/1964/432/oj")[:2] == ("eli", ACT)
    link("https://data.europa.eu/eli/DIR/1964/432/oj")


def test_eu_host_without_act():
    assert adapter.celex_of_uri("https://eur-lex.europa.eu/oj/direct-access.html") == ("eu", None, None)


# ---- 30113 publication bundles -----------------------------------------------------------------------
def test_own_celex():
    assert adapter.own_celex(dict(celex="01964L0432-20150101", record_celex=ACT)) == (ACT, None)
    assert adapter.own_celex(dict(celex=ACT)) == (ACT, None)
    assert adapter.own_celex(dict(celex="12016ME/TXT", record_celex="12016E/TXT")) == ("12016ME/TXT", "12016E/TXT")
    assert adapter.own_celex(dict(celex="12010M/TXT", record_celex="12016M/TXT")) == ("12010M/TXT", "12016M/TXT")


def test_bundle_member_not_credited_to_listing_act():
    rec = dict(record_celex="12016E/TXT", celex="12016ME/TXT", source_url="https://eur-lex.europa.eu/",
               path="bundle.zip", sha256="1" * 64, retrieved_utc="2026-01-01T00:00:00Z")
    out = {}
    for page, title in [("13", "Treaty on European Union"), ("47", "Treaty on the Functioning of the EU")]:
        xml = ("<ACT><TITLE><TI><P>Consolidated version of the " + title + "</P></TI></TITLE><ARTICLE>"
               "<TI.ART>Article 1</TI.ART><PARAG><ALINEA>Text.</ALINEA></PARAG></ARTICLE></ACT>")
        adapter.emit(out, rec, xml.encode(), {"12016E/TXT", "12016M/TXT"}, keys, "test",
                     f"C_2016202EN.0100{page}01.xml", multi=True)
    assert {t["work"] for t in out["tree"]} == {"w:eu/12016ME/TXT"}
    assert all(t["ext"]["listed_under"] == "12016E/TXT" for t in out["tree"])


# ---- 30114 NFC across pieces -------------------------------------------------------------------------
def sample(word):
    return ("<ACT> <ARTICLE><P>" + word + "</P></ARTICLE><ARTICLE><P>Next</P></ARTICLE> </ACT>").encode()


@pytest.mark.parametrize("src,exp", [("a<!--x-->\u0302", "\u00e2"), ("\u1100<![CDATA[\u1161]]>\u11a8", "\uac01"),
                                     ("a <!--x-->\u0302", "a \u0302"), ("a\u0302", "\u00e2"),
                                     ("e<!--x-->\u0301<!--y-->\u0323", "\u1eb9\u0301")])
def test_nfc_joined(src, exp):
    stream, root, els, ext, *_ = adapter.parse(sample(src))
    arts = [ext[e.i] for e in els if e.name == "ARTICLE"]
    assert [stream[a:b] for a, b in arts] == [exp.encode(), b"Next"]
    assert stream == adapter.parse(sample(exp))[0]
    assert (root.s, root.e) == (0, len(stream))


# ---- 30116 namespace-bound names ---------------------------------------------------------------------
def test_articles_by_binding():
    blob, _, els, *_ = adapter.parse(b'<ACT><ARTICLE>A</ARTICLE><ARTICLE xmlns="urn:other">B</ARTICLE>'
                                     b'<ARTICLE>C</ARTICLE></ACT>')
    assert b"B" in blob and adapter.count_articles(els) == 2


def test_links_by_binding():
    blob, _, els, ext, *_ = adapter.parse(b'<ACT xmlns:z="urn:other"><LINK>A</LINK><z:LINK>B</z:LINK>'
                                          b'<REF.DOC xmlns="urn:other">C</REF.DOC><REF.DOC.OJ>D</REF.DOC.OJ></ACT>')
    assert [blob[slice(*ext[e.i])] for e in adapter.references(els, ext)] == [b"A", b"D"]


def test_default_undeclared_is_formex():
    blob, _, els, *_ = adapter.parse(b'<ACT><X xmlns="urn:o"><Y xmlns=""><ARTICLE>A</ARTICLE></Y></X></ACT>')
    assert adapter.count_articles(els) == 1


# ---- 30117 marked addresses without words ---------------------------------------------------------
def test_addresses_without_words_listed_not_referenced():
    link_ = b'<LINK URI="urn:x"><NOTE NOTE.REF="n"/></LINK>'
    data = (b'<ACT><ARTICLE><TI.ART>Article 1</TI.ART><PARAG><ALINEA><LINK URI="urn:x">A</LINK>' + link_ + link_
            + b'<LINK/><LINK xmlns="urn:other" URI="urn:y"/></ALINEA></PARAG></ARTICLE></ACT>')
    _, _, els, ext, *_ = adapter.parse(data)
    assert len(list(adapter.references(els, ext))) == 1
    aw = list(adapter.addresses_without_words(els, ext))
    assert [data[e.start:e.end] for e in aw] == [link_, link_]
    rec = dict(celex=ACT, source_url="https://eur-lex.europa.eu/", path="a.zip", sha256="2" * 64,
               retrieved_utc="2026-01-01T00:00:00Z")
    out = {}
    _, stat = adapter.emit(out, rec, data, {ACT}, keys, "test", "a.xml")
    rows = out["tree"][0]["ext"]["addresses_without_words"]
    assert stat["references"] == 1 and stat["addresses_without_words"] == 2
    assert {(r["start"], r["end"]) for r in rows} == {(e.start, e.end) for e in aw}
    assert all(r["uri"] == "urn:x" and r["source_sha256"] == out["source"][0]["source_sha256"]
               and r["acquisition"] == out["acquisition"][0]["acquisition_id"] for r in rows)
    assert len(out.get("reference", [])) == 1
