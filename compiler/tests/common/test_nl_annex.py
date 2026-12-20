"""common/nl_annex: Dutch annex captions after a disposition (cases from p6courts 29bdc09f and fam_nl)."""
import pytest

from compiler.frontends.common import nl_annex as NA


@pytest.mark.parametrize("line", ["Bijlage", "Bijlage I", "BIJLAGE", "**Bijlage II**"])
def test_strict_captions(line):
    assert NA.caption(line)


@pytest.mark.parametrize("line", ["Bijlage 3", "Bijlage bij de overeenkomst", "Zie de bijlage.",
                                  "Bijlage: tekst artikel 36.", "Bijlagen"])
def test_strict_rejects(line):
    assert not NA.caption(line)


@pytest.mark.parametrize("line", ["Bijlage 3", "BIJLAGE II - Tarieven", "12-3. Bijlage I",
                                  "Bijlage bij artikel 4:", "Bijlage | Wettelijk kader"])
def test_loose_captions(line):
    assert NA.caption(line, loose=True)


@pytest.mark.parametrize("line", ["Bijlage: tekst artikel 36.", "Zie de bijlage.",
                                  "Bijlage bij de overeenkomst", "De Bijlage I is vervallen."])
def test_loose_rejects(line):
    assert not NA.caption(line, loose=True)


def test_notice():
    assert NA.notice("Bijlage: tekst artikel 36.")
    assert not NA.notice("Bijlage")


def test_quotation_before_disposition_ignored():
    lines = ["Overwegingen", "Bijlage I", "Beslissing", "Het beroep faalt."]
    assert NA.annex_start(lines, after=2) is None
    assert NA.roles(lines, after=2) == ["body"] * 4


@pytest.mark.parametrize("cap", ["Bijlage", "Bijlage I"])
def test_disposition_ends_at_caption(cap):
    lines = ["Beslissing", "Het beroep faalt.", "Dit arrest is gewezen door de voorzitter.", "",
             cap, "Artikel 3", "", "Toelichting"]
    assert NA.roles(lines, after=0) == ["body", "body", "body", "body", "heading", "annex", "annex", "annex"]


def test_notice_before_caption():
    lines = ["Beslissing", "Dit arrest is gewezen door de voorzitter.", "Bijlage: tekst artikel 36.", "",
             "Bijlage", "1. Artikel 36"]
    assert NA.roles(lines, after=0) == ["body", "body", "note", "body", "heading", "annex"]


def test_reference_sentence_is_body():
    lines = ["Beslissing", "Zie de bijlage.", "Bijlage bij de overeenkomst"]
    assert NA.roles(lines, after=0) == ["body"] * 3
    assert NA.roles(lines, after=0, loose=True) == ["body"] * 3


LINES = ["Bijlage", "Bijlage 3", "BIJLAGE II - Tarieven", "12-3. Bijlage I", "Bijlage bij artikel 4:",
         "Bijlage | Wettelijk kader", "Zie de bijlage.", "Bijlage bij de overeenkomst", "Bijlage: tekst artikel 36."]


def test_loose_parity_with_fam_nl():
    """LOOSE reads whole lines as courts/families/fam_nl._APPENDIX does (notices excepted, see caption())."""
    fam = pytest.importorskip("compiler.frontends.courts.families.fam_nl")
    for ln in LINES:
        ours = bool(NA.LOOSE.fullmatch(ln))
        theirs = bool(fam._APPENDIX.fullmatch(ln))
        assert ours == theirs, ln
