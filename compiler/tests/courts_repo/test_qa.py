"""Acceptance tests for the courts_repo front end on Qatari court rulings (qatar-law, folder الأحكام/): Court of
Cassation, Investment and Trade Court, QICDRC. Synthetic texts in the held layout. Tree checks are glcv's own."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import run as R  # noqa: E402
from courts_repo import b1 as B, b1_qa as Q  # noqa: E402
from courts2 import run as CR  # noqa: E402
from glcv.checks import run_all  # noqa: E402

R.install()

SRC = "https://www.almeezan.qa/RulingPage.aspx?id=1"
CAS = ('---\ncourt: "محكمة التمييز"\ncircuit: "المواد المدنية والتجارية"\nappeal_number: "12"\n'
       'ruling_date: "2015-03-10"\nsource: "' + SRC + '"\nid: 1\n---\n\n'
       """# محكمة التمييز: الطعن رقم 12 لسنة 2015
## المبادئ
1- الحكم يجب أن يكون مسببا.
---
## الحكم
المحكمة
حيث إن الطعن استوفى أوضاعه الشكلية.
فلهذه الأسباب
حكمت المحكمة برفض الطعن.
برئاسة السيد القاضي / رئيس المحكمة
""")
PRIN = ('---\ncourt: "محكمة التمييز"\nruling_date: "2016-01-01"\nsource: "' + SRC + '"\n---\n\n'
        "# محكمة التمييز: الطعن رقم 3 لسنة 2016\n## المبادئ\n1- مبدأ أول.\n2- مبدأ ثان.\n")
INV = ('---\ncourt: "محكمة الاستثمار والتجارة"\nruling_date: "2023-05-02"\nsource: "' + SRC + '"\n---\n\n'
       """# محكمة الاستثمار والتجارة: الدعوى رقم 5 لسنة 2023
وحيث إن الدعوى أقيمت صحيحة.
لهذه الأسباب
حكمت المحكمة بإلزام المدعى عليها.
أمين السر / فلان
""")
QIC = ('---\ncourt: "Qatar International Court and Dispute Resolution Centre"\ncitation: "[2018] QIC (F) 3"\n'
       'date: "2018-04-01"\nsource: "https://www.qicdrc.gov.qa/judgment.pdf"\n---\n\n'
       """# [2018] QIC (F) 3
JUDGMENT
1. The claimant applied for summary judgment.
QICDRC 2018
2
2. The application is dismissed.
""")
TEXTS = {"CAS": (CAS, "qa-repo-cassation"), "PRIN": (PRIN, "qa-repo-cassation"),
         "INV": (INV, "qa-repo-investment-trade"), "QIC": (QIC, "qa-repo-qicdrc")}
HUKM = "\u0627\u0644 \u064f\u062d\u0643\u0645"  # "ال ُحكم" as printed in the Arabic PDF text layer
QFM = ('---\ncourt: "Qatar International Court and Dispute Resolution Centre"\ncitation: "[2023] QIC (F) 43"\n'
       'date: "2023-10-01"\nsource: "https://www.qicdrc.gov.qa/judgment-ar.pdf"\n---\n\n# [2023] QIC (F) 43\n')
QICAR = QFM + ("(F) QIC 43 [2023] :الرقم المرجعي\n،باسم حضرة صاحب السمو الشيخ تميم بن حمد آل ثاني أمير دولة قطر\n"
               "المحكمة المدنية والتجارية\nCTFIC0053/2023:الدعوى رقم\nالمدعية\nشركة أ\nضد\nالمدعى عليها\nشركة ب\n"
               + HUKM + "\n:هيئة المحكمة القاضي أ\nQICDRC 2023QICDRC 2023QICDRC 2023\n.1يجب على المدعى عليها أن تسدد المبلغ.\n")
QICPRE = QFM + "باسم صاحب السمو\nالمدعي\nضد\nالمدعى عليها\n" + HUKM + " :هيئة المحكمة القاضي أ\n.1نص الحكم.\n"
QICNUM = QFM + "باسم صاحب السمو\nالمدعي\nضد\nالمدعى عليها\n.1نص الفقرة الأولى.\nCTFIC0059/2026CTFIC0059/2026\n"
CASW = ('---\ncourt: "محكمة التمييز"\nruling_date: "2015-03-10"\nsource: "' + SRC + '"\n---\n\n'
        """# محكمة التمييز (المواد الجنائية): الطعن رقم 26 لسنة 2015
## المبادئ
1- مبدأ أول.
الوقائع
اتهمت النيابة العامة الطاعن.
_____
المحكمة
حيث إن الطعن استوفى الشكل.
""")
TEXTS.update(QICAR=(QICAR, "qa-repo-qicdrc"), QICPRE=(QICPRE, "qa-repo-qicdrc"),
             QICNUM=(QICNUM, "qa-repo-qicdrc"), CASW=(CASW, "qa-repo-cassation"))


def build(name, run="run-courts-repo-test"):
    text, court = TEXTS[name]
    r = dict(B.front_matter(text.encode("utf-8")))
    key = "2015/" + name.lower()
    r.update(decision_id=key, court_id=court, _path=R.COURTS[court]["folder"] + "/" + key + ".md", _text=text)
    return CR.build_shard(court, [r], run)


def failed(res):
    return [x["check"] for x in res if not x["ok"]]


def _sec_kinds(b):
    rows = list(b.rows("node"))
    kind = {n["node_key"]: n["kind"] for n in rows}
    return [(kind.get(n["parent_key"]), n["kind"]) for n in rows
            if n["kind"] in ("heading", "note", "paragraph", "signature")]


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


def test_cassation_sections():
    ks = _sec_kinds(build("CAS")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["heading", "note", "note", "heading", "heading", "paragraph"], ks
    assert [k for s, k in ks if s == "operative_part"] == ["heading", "paragraph", "signature"], ks
    ks = _sec_kinds(build("PRIN")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["heading", "note", "note"], ks
    assert not [1 for s, k in ks if s == "operative_part"], ks


def test_investment_operative_and_signature():
    ks = _sec_kinds(build("INV")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["paragraph"], ks
    assert [k for s, k in ks if s == "operative_part"] == ["heading", "paragraph", "signature"], ks


def test_qicdrc_title_watermark_page():
    ks = _sec_kinds(build("QIC")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["heading", "paragraph", "note", "note", "paragraph"], ks
    assert not [1 for s, k in ks if s == "operative_part"], ks


def test_types_parties_licence():
    want = {"CAS": "judgment", "PRIN": "other", "INV": "judgment", "QIC": "judgment", "QICAR": "judgment", "QICPRE": "judgment",
            "QICNUM": "other", "CASW": "judgment"}
    for name, (text, court) in TEXTS.items():
        assert R.rules_qa.decision_type(text.encode()) == want[name], name
        b, _ = build(name)
        assert list(b.rows("party")) == [], name
        acq = list(b.rows("acquisition"))
        assert acq and all(a.get("commit") == R.QA_COMMIT for a in acq), acq[:1]
        assert all("7 of 2002" in (a.get("licence") or "") for a in acq), (name, acq[:1])
    assert R.rules_qa.decision_type(QIC.replace("\nJUDGMENT\n", "\nORDER\n").encode()) == "order"
    assert R.rules_qa.decision_type(QIC.replace("\nJUDGMENT\n", "\nREASONS\n").encode()) == "other"


def test_b1_qa_ids():
    Q.configure("/nonexistent.git")
    try:
        assert B.COMMIT == R.QA_COMMIT and B.SCRIPT == "b1_qa.py"
        assert B.decision_id("الأحكام/محكمة-قطر-الدولية/2018/qic-f-003.ar.md") == ("qa-repo-qicdrc", "2018/qic-f-003.ar")
        assert B.decision_id("الأحكام/محكمة-التمييز/2015/12.md") == ("qa-repo-cassation", "2015/12")
        assert B.decision_id("الأحكام/README.md") is None
        assert B.decision_id("القوانين/1.md") is None
    finally:
        import importlib
        importlib.reload(B)
    assert B.COMMIT == R.IN_COMMIT and B.SCRIPT == "b1.py"


def test_b1_controls_caption_and_facts():
    """B1 #1 controls: QICDRC Arabic caption (i1436, i1458, i1721) stays in the header up to the title;
    cassation "الوقائع" facts then "المحكمة" reasoning with no "## الحكم" (i310)."""
    ks = _sec_kinds(build("QICAR")[0])
    assert [k for s, k in ks if s == "header"] == ["heading"] + ["note"] * 9 or \
        [k for s, k in ks if s == "header"][-9:] == ["note"] * 9, ks
    assert [k for s, k in ks if s == "reasoning"] == ["heading", "paragraph", "note", "paragraph"], ks
    ks = _sec_kinds(build("QICPRE")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["paragraph", "paragraph"], ks
    assert [k for s, k in ks if s == "header"][-4:] == ["note"] * 4, ks
    ks = _sec_kinds(build("QICNUM")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["paragraph", "note"], ks
    ks = _sec_kinds(build("CASW")[0])
    assert [k for s, k in ks if s == "reasoning"] == ["heading", "note", "heading", "paragraph"], ks
    assert [k for s, k in ks if s == "facts"] == ["heading", "paragraph", "note"], ks
    assert R.rules_qa.decision_type(CASW.encode()) == "judgment"
    assert R.rules_qa.decision_type(QICNUM.encode()) == "other"


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok", k)
            except Exception as e:  # noqa: BLE001
                bad += 1; print("FAIL", k, repr(e)[:400])
    sys.exit(1 if bad else 0)


def test_qic_inner_titles():
    from courts_repo import rules_qa as rules
    body = ['الحكم', 'المحكمة :', 'الإجراءات', 'الوقائع', 'الأسباب', 'الوقائـع:',
            'الأسباب في القضية', '١. الإجراءات']
    raw = ('---\ncourt: Qatar International Court\n---\n# Case\n' + '\n'.join(body)).encode()
    labels = rules.classify(rules.units(raw, 'line'), raw, {})['labels']
    assert [k for _, k in labels[-8:]] == ['heading'] * 6 + ['paragraph'] * 2


def test_qic_inner_titles_census():
    """FLAG-20266 census forms: standalone section labels are headings; names, signatures,
    'ضد' and sentences stay non-headings."""
    from courts_repo import rules_qa as rules
    body = ['التحليل', 'التمثيل القانوني', 'INTRODUCTION', 'BACKGROUND:', 'Costs', 'COSTS.',
            'القاضي علي مالك', 'ضد', '[SIGNED]', 'The Court considers the analysis below.']
    raw = ('---\ncourt: Qatar International Court\n---\n# Case\n' + '\n'.join(body)).encode()
    labels = rules.classify(rules.units(raw, 'line'), raw, {})['labels']
    got = [k for _, k in labels[-10:]]
    assert got[:6] == ['heading'] * 6, got
    assert 'heading' not in got[6:], got


def test_qic_wrapped_sentence_ends_and_list_labels():
    """Negative controls from the b1-qa3 context probe: a wrapped sentence end with a full stop
    and a lone list label stay paragraphs."""
    from courts_repo import rules_qa as rules
    body = ['No further reasons shall be stated in the', 'judgment.',
            'post-judgment work concerning implementation and', 'costs.',
            'الطعن على اختصاص', 'المحكمة.', 'من تاريخ هذا', 'الحكم.', 'i.', '. ii', '.v']
    raw = ('---\ncourt: Qatar International Court\n---\n# Case\n' + '\n'.join(body)).encode()
    labels = rules.classify(rules.units(raw, 'line'), raw, {})['labels']
    got = [k for _, k in labels[-11:]]
    assert 'heading' not in got, got


def test_qic_untitled_headings_and_closing():
    """V3 1155 controls: standalone untitled QICDRC section lines between a sentence end and a numbered
    paragraph are headings (Relief, Legal Framework, The Facts, القرار, الإطار القانوني); the closing
    formula and the judge or registrar lines after it are signatures; table cells, amounts, wrapped
    sentence ends and list items stay paragraphs."""
    from courts_repo import rules_qa as rules
    body = ['JUDGMENT', '1. The claim was issued on 1 May.',
            'Relief', '28. The Court is satisfied.',
            'Legal Framework', '42. Article 41 applies.',
            'العام.', 'القرار', ' 20نظرا إلى عدم تقديم أي دفوع.',
            'التي استدعتها المدعية.', 'الإطار القانوني', ' .6إن المدعى عليها كيان.',
            'AMC for 2022', '$72,000', '4. 2025004 19 February 2025',
            'paid for the shares; and', '7. The purchase price.',
            'but the Court held that the', 'contract was void', '8. Next.',
            'iii. Had Mr Zaman waived his claim?', '9. He had not.',
            'By the Court,', '[signed]', 'Justice Fritz Brand', 'Representation',
            'The Claimant was represented by counsel.']
    raw = ('---\ncourt: Qatar International Court\n---\n# Case\n' + '\n'.join(body)).encode()
    us = rules.units(raw, 'line')
    labels = rules.classify(us, raw, {})['labels']
    got = dict(zip([u[2] for u in us], [k for _, k in labels]))
    for h in ('Relief', 'Legal Framework', 'القرار', 'الإطار القانوني', 'Representation'):
        assert got[h] == 'heading', (h, got[h])
    for p in ('AMC for 2022', '$72,000', 'paid for the shares; and', 'contract was void',
              'iii. Had Mr Zaman waived his claim?', 'The Claimant was represented by counsel.'):
        assert got[p] == 'paragraph', (p, got[p])
    for g in ('By the Court,', '[signed]', 'Justice Fritz Brand'):
        assert got[g] == 'signature', (g, got[g])


def test_qic_panel_heading():
    """V3 1201 #5: the panel title alone on its line is a heading; with names on the same line it is not."""
    from courts_repo import rules_qa as RQ
    assert RQ.qic_section("هيئة المحكمة:") and RQ.qic_section("Before:")
    assert not RQ.qic_section("هيئة المحكمة: القاضي فريتز براند")
    assert not RQ.qic_section("هيئة المحكمة")
    assert not RQ.qic_section("before the Court:")
