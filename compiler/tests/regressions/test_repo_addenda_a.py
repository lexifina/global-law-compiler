"""FLAG-10259: consecutive municipal addenda with no numbered article."""
import pytest


@pytest.mark.parametrize("reading", [None, "ko", "ko_addenda"])
def test_tail_rules_have_distinct_owners(reading):
    pytest.importorskip("lawlint.adapters.core")
    adapter = pytest.importorskip("compiler.frontends.repoact.adapter")
    lines = ["# 조례", "", "## 제1조(목적)", "", "제1조(목적) 목적이다.", ""]
    rules = []
    for serial in range(1, 4):
        marker = f"부 칙 <제{serial}호>"
        lines.extend(["## " + marker, "", marker])
        rules.append(len(lines))
        lines.extend(["이 조례는 공포한 날부터 시행한다.", ""])
    parsed, _, _, _, chunks, _ = adapter.layout("\n".join(lines), reading)
    # A division is fine too: demand body chunks, not one particular path.
    owners = [[i for i, c in enumerate(chunks) if c["a"] <= j < c["b"]
               and adapter._kind(c["path"]) not in ("heading", "furniture")]
              for j in rules]
    assert all(len(v) == 1 for v in owners), owners
    assert len({v[0] for v in owners}) == len(rules)
    assert [parsed[j] for j in rules] == [lines[j] for j in rules]
