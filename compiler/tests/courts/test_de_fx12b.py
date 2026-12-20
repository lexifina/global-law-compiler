"""FX12b courts DE: a sentence goes on after a blank line run and OCR quote specks; Von Rechts wegen, judges' name rows
and page folio lines never run on."""
from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


def _paras(data):
    out = {}
    adapter.emit(out, "de-bgh", dict(decision_id="doc", source="snapshot commit " + "b" * 40), "de-bgh/doc.md", data,
                 Minter(), "test")
    return [b"".join(data[a:b] for _, a, b, *_ in n["segments"]) for n in out["node"] if n["kind"] == "paragraph"]


def test_speck_before_hyphenated_continuation_glued():
    data = ("Gründe:\n\nDie Revision ist begründet. Für einen solchen Ge-\n\n' samtvorsatz genügt es nicht, wie das "
            "Landgericht meint.\n").encode()
    assert any(p.startswith("Die Revision".encode()) and p.rstrip().endswith("meint.".encode()) for p in _paras(data))


def test_motion_after_blank_line_run_glued():
    data = ("Gründe:\n\n1         Der Kläger hat beantragt,\n\n\n          den Beklagten zu verurteilen, es zu "
            "unterlassen.\n").encode()
    assert any("beantragt,".encode() in p and p.rstrip().endswith("unterlassen.".encode()) for p in _paras(data))


def test_von_rechts_wegen_and_name_rows_stand_alone():
    assert adapter._DE_STOP_LINE.search("Von Rechts wegen")
    assert adapter._DE_STOP_LINE.search("Mosbacher                                Köhler")
    assert not adapter._DE_STOP_LINE.search("5         Der Kläger hat beantragt,")
    assert not adapter._de_goes_on("x von den Rechten\n\nunterbrochen.", "- 4--", 0, 0)
