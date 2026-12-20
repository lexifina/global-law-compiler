"""Acceptance tests for the courts_repo front end on UAE Federal Supreme Court judgments (united-arab-emirates-law,
folder الأحكام/), synthetic texts in the held layout. Tree checks are the glcv verifier's own (run_all)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import run as R  # noqa: E402
from courts_repo import b1 as B, b1_ae as A  # noqa: E402
from courts2 import run as CR  # noqa: E402
from glcv.checks import run_all  # noqa: E402

R.install()

SRC = "https://www.moj.gov.ae/assets/volume-2020.pdf"
FM = ('---\ncourt: "المحكمة الاتحادية العليا"\ncase: "الطعن رقم 402 لسنة 2020 جزائي"\nsession_day: "2020-08-10"\n'
      'section: "الطعون الجزائية"\nvolume: "v-2020"\nvolume_serial: 27\nvolume_page: 198\nsource: "' + SRC + '"\n'
      'archive_capture: "https://web.archive.org/web/2026/' + SRC + '"\n---\n\n')
FULL = FM + """# المحكمة الاتحادية العليا: الطعن رقم 402 لسنة 2020 جزائي
جلسة الاثنين الموافق 10 من أغسطس سنة 2020
برئاسة السيد القاضي / رئيس الدائرة
(27)
(1) إثبات. حكم. تسبيبه.
المحكمة
حيث إن الوقائع تتحصل في أن النيابة العامة أحالت المتهم.
وحيث إن الطعن صالح للحكم فيه.
فلهذه الأسباب
حكمت المحكمة بتأييد الحكم المستأنف.
"""
SPACED = FM + """# المحكمة الاتحادية العليا: الطعن رقم 1 لسنة 2021 مدني
جلسة 2021
وحيث إن الطعن أقيم في الميعاد.
ف لهذه الأسباب
حكمت المحكمة برفض الطعن.
"""
BARE = FM + """# المحكمة الاتحادية العليا: الطعن رقم 2 لسنة 2021 إداري
تقرر معه المحكمة عدم قبول الطعن في غرفة المشورة.
"""
TEXTS = {"FULL": FULL, "SPACED": SPACED, "BARE": BARE}
KASH = FM + """# المحكمة الاتحادية العليا: الطعن رقم 1072 لسنة 2021 جزائي
جلسة 2021
(1) إثبات. حكم.
المحكمة نوعان من المسائل في هذا الطعن.
ا لمحكمــــة
حيث إن الطعن أقيم في الميعاد.
فلهذه الأسباب
حكمت المحكمة برفض الطعن.
"""
PROC = FM + """# المحكمة الاتحادية العليا: الدعوى رقم 2 لسنة 2019 دستوري
جلسة 2019
الإجـراءات
بتاريخ 2019 أودع المدعي صحيفة الدعوى.
الـمحـكـمـة
بعد الاطلاع على الأوراق.
لهذه الأسباب
حكمت المحكمة بعدم قبول الدعوى.
"""
SPLIT = PROC.replace("الإجـراءات", "الإجراءات").replace("الـمحـكـمـة", "المحكـ مة")
TEXTS.update(KASH=KASH, PROC=PROC, SPLIT=SPLIT)
COURT = "ae-repo-federal-supreme"


def build(name, run="run-courts-repo-test"):
    text = TEXTS[name]
    r = dict(B.front_matter(text.encode("utf-8")))
    key = "الدائرة-الجزائية/2020/08/10/" + name.lower()
    r.update(decision_id=key, court_id=COURT, _path=R.COURTS[COURT]["folder"] + "/" + key + ".md", _text=text)
    return CR.build_shard(COURT, [r], run)


def failed(res):
    return [x["check"] for x in res if not x["ok"]]


def _sec_kinds(b):
    rows = list(b.rows("node"))
    kind = {n["node_key"]: n["kind"] for n in rows}
    return [(kind.get(n["parent_key"]), n["kind"]) for n in rows if n["kind"] in ("heading", "note", "paragraph")]


def test_every_fixture_passes_all_checks():
    for name in TEXTS:
        b, st = build(name)
        res, _ = run_all(b)
        assert not failed(res), (name, failed(res))
        assert st[0]["valid"] and st[0]["replay"], (name, st[0])


def test_rerun_same_keys():
    for name in TEXTS:
        a, _ = build(name); b, _ = build(name)
        assert sorted(n["node_key"] for n in a.rows("node")) == sorted(n["node_key"] for n in b.rows("node")), name


def test_sections():
    ks = _sec_kinds(build("FULL")[0])
    head = [k for s, k in ks if s == "header"]
    assert head[-5:] == ["heading", "note", "note", "note", "note"] and head.count("heading") == 1, ks
    assert [k for s, k in ks if s == "reasoning"] == ["heading", "paragraph", "paragraph"], ks
    assert [k for s, k in ks if s == "operative_part"] == ["heading", "paragraph"], ks
    ks = _sec_kinds(build("SPACED")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["paragraph"], ks
    assert [k for s, k in ks if s == "operative_part"] == ["heading", "paragraph"], ks
    ks = _sec_kinds(build("BARE")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["paragraph"] and not [1 for s, k in ks if s == "operative_part"], ks


def test_no_parties_type_judgment_record():
    for name in TEXTS:
        b, _ = build(name)
        assert list(b.rows("party")) == [], name
        assert R.rules_ae.decision_type(TEXTS[name].encode()) == "judgment"
        acq = list(b.rows("acquisition"))
        assert acq and all(a.get("retrieved_from") == SRC and a.get("commit") == R.AE_COMMIT for a in acq), acq[:1]
        assert all("38/2021" in (a.get("licence") or "") for a in acq), name
    rec = R.record(COURT, dict(decision_id="x", session_day="2020-08-10", source=SRC, _path="x.md", _text="x"))
    assert rec["date"] == "2020-08-10" and rec["terms_ref"]["sha256"] == R.AE_LICENSE_SHA, rec


def test_b1_ae_ids():
    A.configure("/nonexistent.git")
    try:
        assert B.COMMIT == R.AE_COMMIT and B.SCRIPT == "b1_ae.py"
        assert B.decision_id("الأحكام/المحكمة-الاتحادية-العليا/الدائرة-المدنية/2020/06/29/277-2020.md") == (
            COURT, "الدائرة-المدنية/2020/06/29/277-2020")
        assert B.decision_id("الأحكام/README.md") is None
        assert B.decision_id("القوانين/1.md") is None
    finally:
        import importlib
        importlib.reload(B)
    assert B.COMMIT == R.IN_COMMIT and B.SCRIPT == "b1.py"


def test_spaced_kashida_court_and_procedures():
    """B1 #1 controls: i380 "ا لمحكمة", i385 "المحكمــة" after a text line opening with المحكمة,
    i557 "الإجراءات" then "المحكـ مة", i559 "الإجـراءات" then "الـمحـكـمـة"."""
    ks = _sec_kinds(build("KASH")[0])
    assert [k for s, k in ks if s == "header"][-3:] == ["note", "note", "note"], ks
    assert [k for s, k in ks if s == "reasoning"] == ["heading", "paragraph"], ks
    assert [k for s, k in ks if s == "operative_part"] == ["heading", "paragraph"], ks
    for name in ("PROC", "SPLIT"):
        ks = _sec_kinds(build(name)[0])
        assert [k for s, k in ks if s == "facts"] == ["heading", "paragraph"], (name, ks)
        assert [k for s, k in ks if s == "reasoning"] == ["heading", "paragraph"], (name, ks)
        assert [k for s, k in ks if s == "operative_part"] == ["heading", "paragraph"], (name, ks)
        assert [s for s, k in ks].index("facts") < [s for s, k in ks].index("reasoning"), (name, ks)


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok", k)
            except Exception as e:  # noqa: BLE001
                bad += 1; print("FAIL", k, repr(e)[:400])
    sys.exit(1 if bad else 0)
