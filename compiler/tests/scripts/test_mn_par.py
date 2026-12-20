"""Mongolian paragraph and point designations (10.1. / 10.1.2.) inside an article."""
import pytest
from scripts import labels as L

G = "mn-Cyrl/1"


@pytest.mark.parametrize("text,kind,step,label,raw", [
    ("10.1. \u0414\u0438\u043f\u043b\u043e\u043c\u0430\u0442", "paragraph", "par", "1", "10.1."),
    ("11.1.\u0413\u0430\u0434\u043d\u044b", "paragraph", "par", "1", "11.1."),
    ("10.1.2. \u0431\u0430\u0442\u0430\u043b\u0441\u0430\u043d", "point", "item", "2", "10.1.2."),
    ("08.2. x", "paragraph", "par", "2", "08.2."),
])
def test_read(text, kind, step, label, raw):
    lab = L.parse(G, text)
    assert (lab.kind, lab.step, lab.label, lab.raw) == (kind, step, label, raw)


@pytest.mark.parametrize("text", ["10.1 x", "2002.01.10 \u043e\u043d\u044b", "10.1.2.3. x", "1.14x"])
def test_abstain(text):
    lab = L.parse(G, text)
    assert lab is None or lab.kind == "provision"


def test_article_rules_unchanged():
    assert L.parse(G, "1.14 \u0434\u04af\u0433\u044d\u044d\u0440 \u0437\u04af\u0439\u043b").label == "1.14"
    assert L.parse(G, "136 \u0434\u0443\u0433\u0430\u0430\u0440 \u0437\u04af\u0439\u043b").label == "136"
