"""A translated title is not part of a Swiss article number."""
import pytest


@pytest.mark.parametrize("language,title", [("de", "Anwendungsbereich"), ("fr", "Champ"),
                                             ("it", "Campo"), ("en", "Scope")])
@pytest.mark.parametrize("number", ["3", pytest.param("III", marks=pytest.mark.xfail(reason="FLAG-10240", raises=AssertionError, strict=False)), pytest.param("9.9", marks=pytest.mark.xfail(reason="FLAG-10240", raises=AssertionError, strict=False))])
def test_heading_address(language, title, number):
    labels = pytest.importorskip("compiler.frontends.multilang.ch_labels")
    path = f"{language}/art-{number.lower()}.md"
    for heading in (title, "Revision"):
        first = f"# Art. {number} {heading}"
        row, = labels.act_keys("test", [path], first_lines={path: first})
        assert row["label"] == f"Art. {number}"
        assert row["key"] == "art:" + number.lower()
