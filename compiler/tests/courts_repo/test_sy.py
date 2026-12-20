"""Acceptance tests for the courts_repo front end on Syrian decisions (syria-law, folder الأحكام/), synthetic texts
in the held layout. Tree checks are the glcv verifier's own (run_all). Run with pytest or as a script."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import run as R  # noqa: E402
from courts_repo import b1 as B, b1_sy as S  # noqa: E402
from courts2 import run as CR  # noqa: E402
from glcv.checks import run_all  # noqa: E402

R.install()

SRC = "https://www.mohamah.net/law/?p=61579"
FM = ('---\ncourt: "%s"\ndecision_number: "82"\ncase_number: "59"\ndecision_date: "1989-03-20"\n'
      'citation: ["إدارية عليا قرار 82 أساس 59 تاريخ 20/3/1989"]\nsource_copy: ["' + SRC + '"]\n'
      'source_copy_status: "secondary copy; verification against the official text pending"\n---\n\n')
ONE = FM % "المحكمة الإدارية العليا" + """# المحكمة الإدارية العليا: قرار 82 أساس 59 تاريخ 1989-03-20

إن العقارات الواقعة في مركز المدينة تخرج بداهة عن مفهوم التوسع العمراني.

(إدارية عليا قرار 82 أساس 59 تاريخ 20/3/1989 مجلة المحامون ص663 لعام 1989)
"""
TWO = FM % "محكمة النقض السورية" + """# محكمة النقض السورية: قرار 16 أساس 15 تاريخ 1950-01-07

اجتهاد النقض :

192 إن صدور القرار ببراءة المتهم لا يمنحه حقاً مكتسباً بالبراءة.

(نقض سوري جناية 15 قرار 16 تاريخ 7 / 1 / 1950)


---

238 البراءة من الوصف الجرمي لا تحول دون الملاحقة بالوصف الحقيقي للفعل.

(جناية أساس 15 قرار 16 تاريخ 7 / 1 / 1950)
"""
TEXTS = {"ONE": ("sy-repo-supreme-administrative", ONE), "TWO": ("sy-repo-cassation", TWO)}


def build(name, run="run-courts-repo-test"):
    court, text = TEXTS[name]
    r = dict(B.front_matter(text.encode("utf-8")))
    key = "1989/03/20/" + name.lower()
    r.update(decision_id=key, court_id=court, _path=R.COURTS[court]["folder"] + "/" + key + ".md", _text=text)
    return CR.build_shard(court, [r], run)


def failed(res):
    return [x["check"] for x in res if not x["ok"]]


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


def _sec_kinds(b):
    rows = list(b.rows("node"))
    kind = {n["node_key"]: n["kind"] for n in rows}
    return [(kind.get(n["parent_key"]), n["kind"]) for n in rows if n["kind"] in ("heading", "note", "paragraph")]


def test_labels():
    ks = _sec_kinds(build("ONE")[0])
    assert ks == [("header", "note"), ("header", "heading"), ("reasoning", "paragraph"), ("reasoning", "note")], ks
    ks = _sec_kinds(build("TWO")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["paragraph", "paragraph", "note", "note", "paragraph", "note"], ks


def test_no_parties_no_references_type_other():
    for name in TEXTS:
        b, st = build(name)
        assert list(b.rows("party")) == [], name
        assert st[0]["references"] == 0 and st[0]["dockets"] == 0, (name, st[0])
        assert R.rules_sy.decision_type(TEXTS[name][1].encode()) == "other"


def test_record_licence_date_and_retrieval():
    for name in TEXTS:
        b, _ = build(name)
        acq = list(b.rows("acquisition"))
        assert acq and all(a.get("retrieved_from") == SRC for a in acq), (name, acq[:1])
        assert all("mohamah.net" in (a.get("licence") or "") for a in acq), name
        assert all(a.get("commit") == R.SY_COMMIT for a in acq), name
    rec = R.record("sy-repo-cassation", dict(decision_id="x", decision_date="1950-01-07", source_copy='["' + SRC + '"]',
                                              _path="x.md", _text="x"))
    assert rec["date"] == "1950-01-07", rec


def test_b1_sy_ids():
    S.configure("/nonexistent.git")
    try:
        assert B.COMMIT == R.SY_COMMIT and B.SCRIPT == "b1_sy.py"
        assert B.decision_id("الأحكام/محكمة-النقض/الهيئة-العامة/1953/02/05/قرار-186.md") == (
            "sy-repo-cassation", "الهيئة-العامة/1953/02/05/قرار-186")
        assert B.decision_id("الأحكام/المحكمة-الإدارية-العليا/1989/03/20/قرار-82.md") == (
            "sy-repo-supreme-administrative", "1989/03/20/قرار-82")
        assert B.decision_id("الدستور-2012/art-001.md") is None
        assert B.decision_id("الأحكام/غير-معروف/1.md") is None
    finally:
        import importlib
        importlib.reload(B)
    assert B.COMMIT == R.IN_COMMIT and B.SCRIPT == "b1.py"


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok", k)
            except Exception as e:  # noqa: BLE001
                bad += 1; print("FAIL", k, repr(e)[:400])
    sys.exit(1 if bad else 0)


def test_sy_reference_context():
    for text, target, state, path in [
        ('المادة 110 من نظام العاملين في مؤسسة الطيران', 'نظام العاملين في مؤسسة الطيران', 'ambiguous', None),
        ('بينات المرسوم رقم 359 لعام 1947 /الباب الرابع: القرائن/الفصل الأول: القرائن القانونية/مادة 91/',
         'المرسوم رقم 359 لعام 1947', 'not_held', None),
        ('المادة 5 من القانون المدني.', 'القانون المدني', 'ambiguous', '1949/مرسوم-تشريعي-84.md'),
        ('المادة 5 من قانون العمل.', 'قانون العمل', 'ambiguous', None),
        ('المادة 22 أصول جزائية', 'أصول جزائية', 'ambiguous', '1950/قانون-112.md'),
        ('قانون العمل ـ رقم 91 لعام 1959 /باب/مادة 12/', 'قانون العمل ـ رقم 91 لعام 1959',
         'ambiguous', '1959/قانون-91.md'),
        ('المادة 14 من هذا القانون', None, 'ambiguous', None),
        ('المادة 3 من القانون المدني المصري', None, 'ambiguous', None),
    ]:
        src = ONE.replace('إن العقارات', text + '\n\nإن العقارات')
        TEXTS['CTX'] = ('sy-repo-cassation', src)
        try:
            b, st = build('CTX')
        finally:
            del TEXTS['CTX']
        assert st[0]['valid'] and st[0]['references'] == 1
        assert not failed(run_all(b)[0])
        r, = b.rows('reference')
        assert r['resolution'] == state and not r.get('cited_as')
        if target:
            t, a, z = r['ext']['act_span']
            assert t == r['span'][0] and src.encode()[a:z].decode() == target
            assert r['ext'].get('held_candidate', {}).get('path') == ('التشريعات/' + path if path else None)
        else:
            assert not r['ext'].get('act_span')
