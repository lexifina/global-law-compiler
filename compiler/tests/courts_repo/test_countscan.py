"""countscan: the full-draw stated-count classification (B1.4 evidence)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [os.path.join(ROOT, "frontends")]
from courts_repo import countscan as CS  # noqa: E402

PLAIN = "---\ncourt: x\ncase: \"1\"\n---\n\n# حكم\n\nالمحكمة\n\nحيث إن الطعن استوفى أوضاعه الشكلية.\n".encode()
KEYED = "---\ncourt: x\nparagraph_count: 12\n---\n\nbody\n".encode()
SELFL = "---\ncourt: x\n---\n\nصدر الحكم من 14 صفحة.\n".encode()
KASH = "---\ncourt: x\n---\n\nعـــدد مـــواد هـــذا الحـكـم\n".encode()
LOOSEL = "---\ncourt: x\n---\n\nتتكون اللجنة من 3 أعضاء.\n".encode()
EN = b"---\ncourt: x\n---\n\nThis judgment contains 40 paragraphs.\n"


def test_classes():
    assert CS.classify(PLAIN)["cls"] == "proven_none"
    assert CS.classify(KEYED)["cls"] == "declared"
    assert CS.classify(KEYED)["count_keys"] == ["paragraph_count"]
    assert CS.classify(SELFL)["cls"] == "declared"
    assert CS.classify(KASH)["cls"] == "declared", "tatweel must not hide a declaration"
    assert CS.classify(LOOSEL)["cls"] == "unknown", "a loose hit is never read as none"
    assert CS.classify(EN)["cls"] == "declared"


def test_scan_summary_stable():
    items = [("c/1", PLAIN), ("c/2", KEYED), ("c/3", LOOSEL)]
    a, b = CS.scan(iter(items)), CS.scan(iter(items))
    assert a == b
    assert (a["scanned"], a["applicable"], a["proven_no_declaration"], a["unknown"]) == (3, 1, 1, 1)
    assert a["matched"] is None, "a declared file must not be reported as matched without a comparison"
    assert [d["id"] for d in a["declared_ids"]] == ["c/2"] and [d["id"] for d in a["unknown_ids"]] == ["c/3"]
    z = CS.scan(iter([("c/1", PLAIN)]))
    assert (z["applicable"], z["matched"], z["proven_no_declaration"]) == (0, 0, 1)


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok", k)
            except Exception as e:  # noqa: BLE001
                bad += 1; print("FAIL", k, repr(e))
    sys.exit(1 if bad else 0)
