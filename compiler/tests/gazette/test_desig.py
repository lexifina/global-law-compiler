import pytest
from compiler.frontends.gazette import desig


@pytest.mark.parametrize("s", ["1 § i lagen", "3. cikk szerint", "regulation 2 of the principal regulations",
                               "2 luku, jossa", "Article 5 ......... 12"])
def test_wrapped_reference_rejected(s):
    c = desig.classify_line(s)
    assert not c or not desig.starts_provision(s, c)


@pytest.mark.parametrize("s,unit,num", [("1 §", "par", "1"), ("2 luku Yleiset säännökset", "chap", "2"),
                                        ("3. cikk", "art", "3"), ("1. § (1) A törvény", "par", "1"),
                                        ("Art. 1er. - Le présent arrêté", "art", "1"), ("Article 5", "art", "5"),
                                        ("§ 1      Hessen  45 727 000 DM", "par", "1"), ("Sec. 20.1 Purpose.", "sec", "20.1")])
def test_real_headings(s, unit, num):
    c = desig.classify_line(s)
    assert c and c[:2] == (unit, num) and desig.starts_provision(s, c)


def test_engine_grammar_unchanged():
    s = "regulation 2 of the principal regulations"
    assert desig._engine_starts_provision(s, desig.classify_line(s)) is False
