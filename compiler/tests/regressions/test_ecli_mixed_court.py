"""FLAG-40158: an ECLI court code is printed in mixed case by some courts (ECLI:DE:BVerwG:...). The common
ECLI scan keeps the printed token whole for both spellings; the raw text is kept as printed (no case change)."""
from compiler.frontends.courts import adapter
from compiler.frontends.courts.families import jx, fam_cz, fam_de


def raws(text, fam):
    return [c["raw"] for c in jx.citations(text, fam.leg, fam.case)]


def test_mixed_and_upper_court_code():
    for court in ("BVERWG", "BVerwG", "BVerfG", "BGH"):
        raw = "ECLI:DE:%s:2024:01" % court
        for fam in (fam_cz, fam_de):
            assert raw in raws("§ 1 " + raw + ";", fam)
            assert raw in raws("siehe " + raw + ".", fam)      # sentence stop outside


def test_country_code_stays_upper():
    assert not list(jx.ECLI.finditer("ECLI:de:BGH:2024:01"))


def test_whole_guard_mixed_case():
    data = b"x ECLI:DE:BVerwG:2024:010224U1C1.23.0 y"
    s = data.index(b"ECLI")
    assert adapter._ecli_whole(data, s, data.index(b" y"))
    assert not adapter._ecli_whole(data, s, s + len(b"ECLI:DE:BVerwG:2024:01"))
