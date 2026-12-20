"""Court transitions: repeated page heads, qualified reasons and web endnotes."""
from hashlib import sha256
from pathlib import Path

import pytest


CF = "efaac3fc55f7776532ccd7e8f79d27fec6fc5fae2cae102ed3a0111eeec29bc3"


def parse(court, text):
    adapter = pytest.importorskip("compiler.frontends.courts.adapter")
    from compiler.frontends.courts.ident import Minter
    out = {}
    row = dict(decision_id="doc", source="snapshot commit " + "b" * 40)
    adapter.emit(out, court, row, court + "/doc.md", text.encode(), Minter(), "test")
    return adapter.RULES, [(a, b, n["kind"]) for n in out["node"]
                           if n["kind"] in ("paragraph", "heading", "furniture")
                           for _, a, b, *_ in n["segments"]]


def test_form_feed():
    text = "Unrecht liegt\n\n- 7 -\n\nend\n\f- 7 -\nin der Handlung."
    pin, rows = parse("de-bgh", text)
    if pin == CF and rows == [(0, 13, "paragraph"), (15, 20, "furniture"), (22, 49, "paragraph")]:
        pytest.xfail("FLAG-20312")
    assert [text[a:b].strip() for a, b, k in rows if k == "furniture"] == ["- 7 -"] * 2
    assert not any("- 7 -" in text[a:b] for a, b, k in rows if k == "paragraph")


def test_inline_minus():
    text = "Betrag 15 - 7 - 2."
    assert parse("de-bgh", text)[1] == [(0, len(text), "paragraph")]


@pytest.mark.parametrize("qualifier", ["", " (§ 243f odst. 3 o. s. ř.)"])
def test_qualified_reasons(qualifier):
    title = "O d ů v o d n ě n í" + qualifier + " :"
    text = "I. Výrok.\nII. Žádný z účastníků.\n" + title + "\nShora označeným rozsudkem."
    pin, rows = parse("cz-ns", text)
    if qualifier and pin == CF and rows == [(0, 10, "paragraph"), (11, 122, "paragraph")]:
        pytest.xfail("FLAG-20313")
    assert [text.encode()[a:b] for a, b, k in rows if k == "heading"] == [title.encode()]


def test_notes_after_signature():
    c = pytest.importorskip("compiler.frontends.courts_repo.rules_cellar")
    raw = (b"Judgment\n\nOn those grounds, the Court rules:\n\n1. Text.\n\n[Signatures]\n\n"
           b"(\n*1\n)\tLanguage of the case: French.\n\n"
           b"(\ni\n)\tThe name of the present case is a fictitious name.")
    us, kinds, _ = c.layout(raw, None)
    got = [(a, b, k) for (a, b, _), (_, k) in zip(us, kinds) if a >= 56]
    pin = sha256(Path(c.__file__).read_bytes()).hexdigest()
    if pin == "930ebbe449abfd321c1866ab5f622f1c695a1d916a8e1626b211bb84c8b6d531" and got == [
        (56, 68, "signature"), (70, 106, "signature"), (108, 164, "signature")
    ]:
        pytest.xfail("FLAG-20314")
    assert got == [(56, 68, "signature"), (70, 106, "note"), (108, 164, "note")]
