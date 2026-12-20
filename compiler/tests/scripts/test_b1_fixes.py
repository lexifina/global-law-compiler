"""Repairs for the verifier cases on 4a07e79 (B1.3, B1.4, B1.7): printed heading forms the grammars
did not read. Each case is a printed line taken from the held sample."""
import pytest

from compiler.frontends.scripts import hook

KO = "ko-Kore/1"


@pytest.mark.parametrize("line,label", [
    ("## 부 칙 <2000. 11. 21.>", "2000-11-21"),
    ("## 부 칙 (2026. 6. 2. 제정 제816호)", "816"),
    ("## 부 칙 <개정 2022. 12. 20.>", "2022-12-20"),
    ("## 부 칙 (2023. 6. 2. 일괄개정조례 제정 제2226호)", "2226"),
    ("## 부 칙 <2000. 10. 16. 조례1867 일괄개정>", "1867"),
    ("## 부 칙 <2021. 8. 17. 조례 2567>", "2567"),
])
def test_ko_suppl_forms(line, label):
    d = hook.designation(KO, line)
    assert d is not None and d.kind == "carried" and d.step == "suppl" and d.label == label


def test_ko_suppl_reference_is_not_a_heading():
    assert hook.designation(KO, "부칙 제2조에 따라 시행한다") is None
