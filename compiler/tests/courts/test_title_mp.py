"""FLAG-20242 (nl act title clipped after the first word) and FLAG-20238 (br Medida Provisória reissue number)."""
import pytest
from compiler.frontends.courts.families import family, jx


def raws(court, s):
    return [r["raw"] for r in jx.extract(s, family(court))["citations"]]


@pytest.mark.parametrize("court", ["nl-rvs", "nl-crvb"])
@pytest.mark.parametrize("label", [
    "artikel 8:51d van de Algemene wet bestuursrecht",
    "artikel 8:54, eerste lid, van de Algemene wet bestuursrecht",
    "artikel 3:2 van het Burgerlijk Wetboek",
    "artikel 67 van de Algemene wet inzake rijksbelastingen",
    "artikel 4:1 van de Wet maatschappelijke ondersteuning 2015",
    "artikel 8:75 van de Awb",
])
def test_nl_full_title(court, label):
    assert raws(court, label + " is van toepassing.") == [label]


def test_nl_title_word_boundary():
    # a longer word is not the title: fall back to the single capital token
    assert raws("nl-rvs", "artikel 2 van de Algemene wetbestuursrechtelijk x") == ["artikel 2 van de Algemene"]


@pytest.mark.parametrize("label", [
    "Medida Provisória nº 2.164-41",
    "Medida Provisória n.º 2.076-32/2000",
    "MEDIDA PROVISÓRIA 2.200-2/2001",
    "Medida Provisória 123/2001",
    "medida provisória n. 1.570-5/97",
])
def test_br_medida_provisoria(label):
    for court in ["br-stj", "br-stf", "br-tst"]:
        assert raws(court, label + "; texto") == [label]


def test_br_medida_provisoria_no_runon():
    # a hyphen with a word, or a slash word, is not part of the number
    assert raws("br-stj", "Medida Provisória 123-texto") == ["Medida Provisória 123"]
