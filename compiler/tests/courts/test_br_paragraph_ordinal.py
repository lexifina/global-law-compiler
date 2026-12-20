"""FLAG-20222: a Brazilian paragraph ordinal keeps its printed form and a bounded hyphen letter."""
from compiler.frontends.courts.families import family, jx


def raws(text):
    return [r["raw"] for r in jx.extract(text, family("br-stj"))["citations"]]


def test_hyphen_letter_kept():
    for label in ("artigo 896, §1º-A", "art. 896, §§ 1.º-A", "arts. 33 e 35, § 2º-B", "art. 896-A, § 1º"):
        assert raws(label + ";") == [label]


def test_letter_is_bounded():
    assert raws("art. 896, § 1º-Adicional;") == ["art. 896, § 1º"]


def test_dotted_ordinal_and_plain_o():
    assert raws("art. 282, § 4.º, do CPP;") == ["art. 282, § 4.º, do CPP"]
    assert raws("art. 282, § 4o, do CPP;") == ["art. 282, § 4o, do CPP"]
    assert raws("arts. 44, 78, §§ 1.º e 2.º;") == ["arts. 44, 78, §§ 1.º e 2.º"]
