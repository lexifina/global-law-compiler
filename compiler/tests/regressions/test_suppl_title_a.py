"""A local supplementary heading can print a title before the amendment id."""
import pytest


@pytest.mark.parametrize("title", ["", "(명칭 및 용어 정비를 위한 일부개정에 관한 규칙) "])
def test_korean_amending_title(title):
    pytest.importorskip("compiler.frontends.scripts")
    from compiler.frontends.scripts.labels import parse

    gid = "ko-Kore/1"
    heading = f"부 칙 {title}<제1478호, 2024. 6. 28.>"
    assert parse(gid, "이 규칙은 " + heading) is None
    label = parse(gid, heading)
    assert label is not None and label.kind == "carried"
    assert label.label == "1478"
