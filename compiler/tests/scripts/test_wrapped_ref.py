"""A multi-level number with no closing stop that starts a line inside a sentence is a wrapped
cross-reference, not an item: "... в пункте 2.9 и" / "2.13 настоящего Порядка" (printed form of held file
l:ru-abinsk-district acts/postanovlenie/2016/38_16.md)."""
from compiler.frontends.scripts import b1

TID, TH = "t:" + "1" * 64, "2" * 64

RU = ("ПОСТАНОВЛЕНИЕ\n\n"
      "2.12. Заявитель подает документы, указанные в пункте 2.9 и\n"
      "2.13 настоящего Порядка, в администрацию.\n\n"
      "2.14. Срок рассмотрения составляет 10 дней.\n\n"
      "2.15 Решение принимается главой.\n")


def build(text):
    A = text.encode("utf-8")
    m = b1.read_marks("ru-Cyrl/1", A, None, "x.md")
    out = {"tree": []}
    b1.nodes(out, TID, A, TH, m, dict(unit="n:xx", act="A", file="x.md", gid="ru-Cyrl/1"), "w:a")
    return [(n["kind"], n.get("label_raw"), A[n["segments"][0][1]:n["segments"][0][2]].decode())
            for n in out["node"][1:]]


def test_wrapped_reference_is_not_an_item():
    rows = build(RU)
    labs = [r[1] for r in rows if r[0] == "paragraph"]
    assert labs == ["2.12.", "2.14.", "2.15"]
    p = [r for r in rows if r[1] == "2.12."][0]
    assert "2.13 настоящего" in p[2]


def test_label_without_stop_before_capital_word_kept():
    assert b1._item_label("5.10 Текст") == "5.10"
    assert b1._item_label("2.13 настоящего Порядка") is None
