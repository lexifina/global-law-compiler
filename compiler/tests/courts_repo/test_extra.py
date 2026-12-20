"""Tests for courts_repo/extra.py: citation rows, docket rows and paragraph labels (pytest or script)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import run as R, extra as X  # noqa: E402
from courts2 import run as CR  # noqa: E402
from glcv.checks import run_all  # noqa: E402
from glcv import court as GC  # noqa: E402

R.install()

SRC = ('---\ncourt: "High Court of Sikkim"\nbench: "principal"\ncnr: "SKHC010001182018"\n'
       'case_no: "WP(PIL)/12/2018"\ndecided: "2018-12-04"\n'
       'source: "eCourts judgments portal (judgments.ecourts.gov.in)"\npages: 1\n---\n\n'
       '# High Court of Sikkim, WP(PIL)/12/2018, 2018-12-04\n\n'
       'IN THE HIGH COURT OF SIKKIM : GANGTOK\nW.P. (PIL) No. 12 of 2018\n'
       'Ram Bahadur ..... Petitioner\nversus\nState of Sikkim ..... Respondent\nJUDGMENT\n'
       '1. The petitioner relies on (2004) 3 SCC 214 and AIR 1973 SC 1461 under Article 226 of the Constitution.\n'
       '2. Section 438(1) of the Code of Criminal Procedure Act was read with 2019 SCC OnLine Sikk 12.\n'
       '3. The petition is dismissed.\n')


def build(text=SRC):
    r = dict(decision_id="principal/2018/12/04/x-1", court_id="in-hc-sikkim", decided="2018-12-04",
             _path="courts/high-courts/sikkim/principal/2018/12/04/x-1.md", _text=text)
    return CR.build_shard("in-hc-sikkim", [r], "run-courts-repo-test")


def test_patterns_and_cited_as():
    t = "see (2004) 3 SCC 214, AIR 1973 SC 1461, 2019 SCC OnLine Sikk 12, 2023:DHC:1234 and 2024 INSC 55"
    got = [m.group(0) for m in X.IN_CASE.finditer(t)]
    assert got == ["(2004) 3 SCC 214", "AIR 1973 SC 1461", "2019 SCC OnLine Sikk 12", "2023:DHC:1234",
                   "2024 INSC 55"], got
    assert [X.cited_as(g) for g in got] == ["reporter", "reporter", "reporter", "neutral", "neutral"]


def test_docket_span_reads_heading_line():
    data = SRC.encode()
    s, e = X.docket_span(data)
    assert data[s:e] == b"WP(PIL)/12/2018"
    assert data.rfind(b"\n# ", 0, s) > data.find(b"\n---", 10)
    assert X.docket_span(b"---\ncourt: x\n---\n\nbody\n") is None


def test_rows_and_checks():
    b, st = build()
    res, _ = run_all(b)
    bad = [x["check"] for x in res if not x["ok"]]
    assert not bad, bad
    assert st[0]["valid"] and st[0]["replay"], st[0]
    refs = b.rows("reference")
    case = sorted(r["cited_as"] for r in refs if r.get("cited_as"))
    assert case == ["reporter", "reporter", "reporter"], case
    assert sum(1 for r in refs if r["ext"]["type"] == "leg") == 2, [r["ext"] for r in refs]
    d = b.rows("docket")
    assert len(d) == 1 and d[0]["role"] == "lead"
    k = GC.k07_dockets(b_ix(b))
    assert k["ok"] and k["den"] == 1, k
    labs = sorted(n["label_raw"] for n in b.rows("node") if n.get("label_raw") and n["kind"] == "paragraph")
    assert labs == ["1.", "2.", "3."], labs


def b_ix(b):
    from glcv.checks import Index
    return Index(b)


def test_no_case_no_no_docket():
    b, _ = build(SRC.replace('case_no: "WP(PIL)/12/2018"\n', ""))
    assert b.rows("docket") == []


def test_own_number_is_not_a_citation():
    t = SRC.replace("3. The petition is dismissed.\n",
                    "2018:SHC:7\n3. The petition is dismissed, following 2016:SHC:2 in that case.\n")
    b, st = build(t)
    neu = [r for r in b.rows("reference") if r.get("cited_as") == "neutral"]
    assert len(neu) == 1, neu
    assert st[0]["own_numbers"] == 1, st[0]
    assert X.own_number(b"Neutral Citation No. - 2024:AHC:1\\n", 23, 33)


def test_note_rows_stay_citations():
    """Numbered note lists (same line or number on the line before) keep this court's and other
    courts' neutral numbers as citations; the decision's own stamp repeated per page is dropped."""
    own = "2026:SHC:99"
    body = ("# High Court of Sikkim, MAC App./26/2024, 2026-08-10\n\n" + own + "\n\n"
            + "x " * 1600 + "\nthe Claimants\n\n14 2026:SHC:13.\n16 2026:KER:3645.\n\n"
            + "further\n\n3\n 2024:DHC:1676\n4\n 2023:BHC-AS:21586\n\nmore text\n" + own + "\n\nend\n")
    data = ("---\ncase_no: \"MAC App./26/2024\"\n---\n\n" + body).encode()
    got = X.own_numbers(data)
    assert got == {own.encode()}, got
    for v in ("2026:SHC:13", "2026:KER:3645", "2024:DHC:1676", "2023:BHC-AS:21586"):
        assert v.encode() not in got
    assert X.own_numbers(b"Neutral Citation: 2024:MLHC:770\n") == {b"2024:MLHC:770"}


# the 20 forms of the common-law citation grammar (literature test, FLAG-30126)
CANON = [
    ("410 U.S. 113", "reporter"), ("[2019] UKSC 41", "neutral"), ("[2003] EWCA Civ 1406", "neutral"),
    ("2019 SCC 65", "neutral"), ("(1992) 175 CLR 1", "reporter"), ("[1972] HCA 11", "neutral"),
    ("AIR 1973 SC 1461", "reporter"), ("[2005] ZACC 1", "neutral"), ("[1999] ZACC 3", "neutral"),
    ("1999 (3) SA 1 (CC)", "reporter"), ("[1964] 6 S.C.R. 238", "reporter"), ("(2004) 3 SCC 214", "reporter"),
    ("2024 INSC 645", "neutral"), ("2023:DHC:1234", "neutral"), ("[2007] SGCA 36", "neutral"),
    ("[2008] 2 SLR(R) 491", "reporter"), ("(1987) 2 NWLR (Pt. 54) 20", "reporter"), ("[1932] AC 562", "reporter"),
    ("ECLI:NL:HR:2019:1234", "ecli"), ("Civil Appeal No. 1483 of 1968", "docket"),
]


def test_cited_as_common_law_grammar():
    bad = [(s, f, X.cited_as(s)) for s, f in CANON if X.cited_as(s) != f]
    assert not bad, bad
    assert X.cited_as("2019 SCC OnLine Sikk 12") == "reporter"
    assert X.cited_as("(2202) 4 SCC 566") == "reporter"  # misprinted year, form as printed
    assert X.cited_as("AIR 1010 SC 2927") == "reporter"
    assert X.cited_as("2019:MLHC:567") == "neutral"
    for s in ("Writ Petition (Civil) No. 135 of 1970", "Criminal Appeal Nos. 12-14 of 2001"):
        assert X.cited_as(s) == "docket"
    assert X.cited_as("State of Sikkim v. Ram") == "name_only"
    assert set(X.cited_as(s) for s, _ in CANON) <= {"ecli", "neutral", "docket", "reporter", "name_only", "official_id"}


def test_lb_article_locators():
    """FLAG-20240: Lebanese article locators (Western, Arabic-Indic, slashed, ordinal); law numbers n/yyyy not taken."""
    cases = {"وفقاً للمادة 215 من قانون الموجبات": ["للمادة 215"],
             "بالمادة ٢١٥ مكرر من القانون": ["المادة ٢١٥ مكرر"],
             "المسندة الى المادتين /123/ و/127/ من قانون": ["المادتين /123/ و/127/"],
             "المادة الأولى من القانون": ["المادة الأولى"],
             "المادة 12 فقرة 2": ["المادة 12 فقرة 2"],
             "المواد 1، 2، و3": ["المواد 1، 2، و3"],
             "القانون رقم 659/2005 تاريخ": [],
             "المادة 443/440 عقوبات": [],
             "الضرر المادي والمادة المذكورة": []}
    for t, want in cases.items():
        got = [m.group(0) for m in X.LB_LEG.finditer(t)]
        assert got == want, (t, got)


def test_lb_references_in_tree():
    src = ('---\ncourt: "محكمة التمييز المدنية"\nnumber: "33"\ndecided: "1952-05-06"\n'
           'source: "https://legallaw.ul.edu.lb/ViewRulePage.aspx?ID=1&language=ar"\n---\n\n'
           '# محكمة التمييز المدنية، القرار 33\n\nوبما ان المادة /39/ من القرار /89/ ل.ر.\n'
           'وحيث ان المادتين 245 و248 من الاصول الجزائية لا تطبق.\n')
    r = dict(decision_id="1952/33", court_id="lb-repo-civil-cassation", decided="1952-05-06",
             _path=R.COURTS["lb-repo-civil-cassation"]["folder"] + "/1952/33.md", _text=src)
    b, st = CR.build_shard("lb-repo-civil-cassation", [r], "run-courts-repo-test")
    res, _ = run_all(b)
    assert not [x["check"] for x in res if not x["ok"]]
    assert st[0]["valid"] and st[0]["replay"] and st[0]["references"] == 2, st[0]
    data = src.encode()
    spans = sorted(data[x["span"][1]:x["span"][2]].decode() for x in b.rows("reference")
                   if x.get("span"))
    assert spans == ["المادة /39/", "المادتين 245 و248"], spans


if __name__ == "__main__":
    bad = 0
    for n, f in sorted(globals().items()):
        if n.startswith("test_"):
            try:
                f(); print("ok", n)
            except Exception as e:  # noqa: BLE001
                bad += 1; print("FAIL", n, repr(e)[:600])
    sys.exit(1 if bad else 0)


def test_visual_sequences():
    def labels(court, kind, lines):
        data = b''
        nodes = []
        for line in lines:
            start = len(data)
            data += line.encode() + b'\n'
            nodes.append(dict(kind=kind, segments=[('t', start, len(data)-1, 'own')]))
        X.amend(dict(decision=[dict(court_id=court, decision_id='id')], node=nodes,
                     text=[dict(text_sha256='t')], _blobs={'t': data}), {})
        return [n.get('label_raw') for n in nodes]

    for kind in ('note', 'paragraph'):
        assert labels('ae-repo-federal-supreme', kind, [
            '1- نص', 'تكملة', '2- نص', '3-1-2020', '7- نص']) == ['1-', None, '2-', None, None]
    assert labels('qa-repo-qicdrc', 'paragraph', [
        '.٣نص', '.٤نص', '.٥٠', '.٦نص']) == ['.٣', '.٤', None, None]
    assert labels('other', 'paragraph', ['1- نص', '2- نص']) == [None, None]
    # Court of Cassation principles (V3 1201 #12, #21): "1-"/"2-" and "( 1 )"/"( 2 )" runs, dates excluded
    assert labels('qa-repo-cassation', 'note', [
        '( 1 ) إثبات', 'تكملة', '( 2 ) جريمة', '1- من المقرر', '2- لما كان', '3- من المقرر',
        '3-1-2020 تاريخ']) == ['( 1 )', None, '( 2 )', '1-', '2-', '3-', None]
    assert labels('qa-repo-cassation', 'note', ['(1) أشخاص', '(2) صلح', '(3) دفاع']) == ['(1)', '(2)', '(3)']
    assert labels('qa-repo-cassation', 'note', ['2- وحده']) == [None]
    # QICDRC order title with inline item 1 (V3 1201 #13): the next .2 is labelled, the title line is not
    assert labels('qa-repo-qicdrc', 'paragraph', [
        'الأمر القضائي  .1تدفع', 'تكملة', '.2لن يصدر']) == [None, None, '.2']
    assert labels('qa-repo-qicdrc', 'paragraph', ['.2وحده']) == [None]


def test_leg_code_year_and_penal_pairs():
    s = 'Section 482 of the Code of Criminal Procedure, 1973'
    b, stats = build(SRC.replace('Section 438(1) of the Code of Criminal Procedure Act', s))
    assert stats[0]['valid'] and stats[0]['references'] == 5
    assert any(e-a == len(s) for _, a, e in [r['span'] for r in b.rows('reference')])
    from courts2.citepat import find
    for t, hits in [('المادة 440/443 عقوبات', 1), ('المادة 659/2005 عقوبات', 0),
                    ('المادة 440/443', 0), ('المادة 440/443/2005 عقوبات', 0)]:
        r = find('lb-repo-criminal-court', t)
        assert r == ([('leg', 0, len(t))] if hits else [])


def test_gulf_balanced_locations_and_number_boundaries():
    for x in ['(114 )', '( ٢٥ )', '(25) و(26)', '3, 5', '/25/']:
        assert X.LB_LEG.fullmatch('المادة ' + x)
    for x in ['( ٢٥', '145 /7', '145 / 7', '3,500 42A دولار أمريكي.', '659/2005']:
        assert not X.LB_LEG.search('المادة ' + x)


def test_reasoning_wrap_extent():
    court = 'lb-repo-civil-cassation'
    for sep in ['\n\n', '\n\n# عنوان\n\n']:
        src = ('---\nnumber: "33"\ndecided: "1952-05-06"\n---\n\n'
               '# قرار\n\nوحيث ان المادة' + sep + '403 من القانون تطبق.\n')
        rec = dict(decision_id='1952/33', court_id=court, decided='1952-05-06',
                   _path=R.COURTS[court]['folder'] + '/1952/33.md', _text=src)
        b, st = CR.build_shard(court, [rec], 'test')
        assert st[0]['valid'] and len(list(b.rows('reference'))) == st[0]['references'] == int('#' not in sep)
        assert all(x['ok'] for x in run_all(b)[0])
        for row in b.rows('reference'):
            n, = (x for x in b.rows('node') if x['node_key'] == row['from_key'])
            assert n['kind'] == 'reasoning'
            _, a, z = row['span']
            assert src.encode()[a:z].decode() == 'المادة\n\n403'
