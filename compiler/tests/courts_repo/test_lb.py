"""Acceptance tests for the courts_repo front end on Lebanese decisions (lebanon-law, folder الأحكام/), synthetic texts
in the held layout. Tree checks are the glcv verifier's own (run_all, c04_determinism). Run with pytest or as a script."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import run as R  # noqa: E402
from courts2 import run as CR  # noqa: E402
from glcv.checks import run_all, c04_determinism  # noqa: E402

R.install()

SRC = "https://legallaw.ul.edu.lb/ViewRulePage.aspx?ID=63422&language=ar"
FM = ('---\ncourt: "%s"\nnumber: "103"\nyear: 1952\ndecided: "1952-11-12"\npresident: "x"\nmembers: ["a", "b"]\n'
      'source: "' + SRC + '"\nsource_copy: "https://huggingface.co/datasets/taktekhq/lebanese-legislation (revision 34d081bf4cc2)"\n---\n\n')
HEADNOTE = FM % "تمييز مدني" + """# تمييز مدني حكم رقم : 103 /1952

- المحكمة المختصة تفسير الاحكام وطرق طعن الاحكام التفسيرية

-

وبما ان القرار المطعون فيه ) عدا ما يتعلق

منه بتفسير قرار اول آب سنة 950 هو صادر عن

محكمة الاستئناف لذلك تقرر المحكمة رد الطلب.
"""
PLAIN = FM % "شورى" + """# شورى حكم رقم : 65 /1925

وحيث انه لم يذكر في جدول الخدمة الذي نظمته الادارة ان الموظف قد عزل من وظيفته.

لذلك يقرر المجلس قبول المراجعة.
"""
CC = ('---\ncourt: "المجلس الدستوري"\nnumber: "4"\nyear: 2001\ndecided: "2001-05-29"\n'
      'parties: "المستدعي: س؛ المستدعى ضده: ص"\nsource: "cc.gov.lb PDF text layer"\n'
      'url: "https://www.cc.gov.lb/sites/default/files/4-2001.pdf"\n---\n\n'
      '# المجلس الدستوري قرار رقم : 4 /2001\n\nقرار 4/2001\nتاريخ 29/5/2001\nنتيجة القرار رد الطعن\n\n'
      'الأفكار الرئيسية\n\nإن المجلس الدستوري،\nبعد الاطلاع على ملف المراجعة، يقرر رد الطعن.\n')
CCFM = CC.split("# ")[0]
CCOP = CCFM + ('# المجلس الدستوري قرار رقم : 1 /1995\n\nإن المجلس الدستوري،\nبعد الاطلاع على القانون المنشور '
               'في العدد ٤ من الجريدة الرسمية، الصادر في ١٩٩٥/١/٢٦.\nلهذه الأسباب\nيقرر المجلس بالاجماع:\n'
               'أولاً: قبول المراجعة شكلاً.\nثانياً: رد الطعن.\n')
CCTH = CCFM + ('# المجلس الدستوري قرار رقم : 2 /1997\n\nوحيث ان النص المطعون فيه لا يكون اذا مخالفا للدستور.\n'
               'لذلك\nيقرر المجلس:\nرد المراجعة.\n')
CCNEG = CCFM + ('# المجلس الدستوري قرار رقم : 3 /2025\n\nوفي 2025/6/2 تقرر وقف مفعول القانون.\nبناء عليه\n'
                'أولاً: في الشكل:\nحيث ان المراجعة مقدمة ضمن المهلة.\n\nوحيث انه لم يعد من موجب لذلك.\n'
                'لذلك.\nوحيث يتحصل ان الطعن مردود.\n')
# The heading closes a multi-line block and the order opens the next block (FLAG-20324).
CCBL = CCFM + ('# المجلس الدستوري قرار رقم : 4 /1997\n\nوحيث ان النص المطعون فيه لا يكون اذا مخالفا للدستور.\n'
               'لذلك\n\nيقرر المجلس:\nرد المراجعة.\n')
CCBLNEG = CCFM + ('# المجلس الدستوري قرار رقم : 5 /1997\n\nوحيث ان النص المطعون فيه لا يكون اذا مخالفا للدستور.\n'
                  'بناء عليه\n\nوحيث يتحصل ان الطعن مردود.\n')
TEXTS = {"HEADNOTE": ("lb-repo-civil-cassation", HEADNOTE, SRC), "PLAIN": ("lb-repo-state-council", PLAIN, SRC),
         "CC": ("lb-repo-constitutional-council", CC, "https://www.cc.gov.lb/sites/default/files/4-2001.pdf"),
         **{k: ("lb-repo-constitutional-council", v, "https://www.cc.gov.lb/sites/default/files/4-2001.pdf")
            for k, v in (("CCOP", CCOP), ("CCTH", CCTH), ("CCNEG", CCNEG), ("CCBL", CCBL), ("CCBLNEG", CCBLNEG))}}


def build(name, run="run-courts-repo-test"):
    court, text, _ = TEXTS[name]
    fm = {}
    for line in text.split("\n---", 1)[0].splitlines()[1:]:
        k, _, v = line.partition(": ")
        fm[k] = v.strip('"')
    key = "1952/" + name.lower()
    r = dict(decision_id=key, court_id=court, decided=fm.get("decided"), source=fm.get("source"), url=fm.get("url"),
             _path=R.COURTS[court]["folder"] + "/" + key + ".md", _text=text)
    return CR.build_shard(court, [r], run)


def failed(res):
    return [x["check"] for x in res if not x["ok"]]


def kinds(b):
    blob = next(iter(b.tables["_blobs"].values())) if "_blobs" in b.tables else None
    return [(n.get("section"), n["kind"]) for n in b.rows("node")]


def test_every_fixture_passes_all_checks():
    for name in TEXTS:
        b, st = build(name)
        res, _ = run_all(b)
        assert not failed(res), (name, failed(res))
        assert st[0]["valid"] and st[0]["replay"], (name, st[0])


def test_rerun_same_keys():
    for name in TEXTS:
        a, _ = build(name); b, _ = build(name)
        ka = sorted(n["node_key"] for n in a.rows("node")); kb = sorted(n["node_key"] for n in b.rows("node"))
        assert ka == kb, name


def test_no_party_rows_and_parties_field_kept_as_published():
    for name in TEXTS:
        b, _ = build(name)
        assert list(b.rows("party")) == [], name
    assert "المستدعي: س؛ المستدعى ضده: ص".encode("utf-8") in CC.encode("utf-8")


def test_header_is_front_matter_and_heading():
    for name in TEXTS:
        b, _ = build(name)
        ks = [n["kind"] for n in b.rows("node")]
        assert "heading" in ks and "note" in ks and "paragraph" in ks, (name, ks)


def test_decision_type():
    assert R.rules_lb.decision_type(HEADNOTE.encode()) == "judgment"
    assert R.rules_lb.decision_type(CC.encode()) == "other"


def test_record_licence_and_retrieval():
    for name, (court, text, url) in TEXTS.items():
        b, _ = build(name)
        acq = list(b.rows("acquisition"))
        assert acq and all(a.get("retrieved_from") == url for a in acq), (name, acq[:1])
        assert all("Lebanese University" in (a.get("licence") or "") for a in acq), name
        assert all(a.get("commit") == R.LB_COMMIT for a in acq), name


def test_no_docket_and_no_references():
    for name in TEXTS:
        b, st = build(name)
        assert st[0]["references"] == 0 and st[0]["dockets"] == 0, (name, st[0])


def _sec_text(name):
    b, _ = build(name)
    rows = list(b.rows("node"))
    kind = {n["node_key"]: n["kind"] for n in rows}
    blobs = b.blobs
    out = []
    for n in rows:
        if n["kind"] in ("heading", "note", "paragraph", "signature") and n["segments"]:
            sha, a, z = n["segments"][0][:3]
            out.append((kind.get(n["parent_key"]), n["kind"], blobs[sha][a:z].decode()))
    return out


def test_own_line_operative_heading_starts_operative_part():
    """The blank-line block holds reasoning, the heading لهذه الأسباب and the order: the heading is its own node."""
    for name, head in (("CCOP", "لهذه الأسباب"), ("CCTH", "لذلك"), ("CCBL", "لذلك")):
        st = _sec_text(name)
        hs = [(s, t) for s, k, t in st if k == "heading" and t == head]
        assert hs and hs[0][0] == "operative_part", (name, st)
        assert not [1 for s, k, t in st if k == "paragraph" and head + "\n" in t], (name, st)
        op = [t for s, k, t in st if s == "operative_part" and k == "paragraph"]
        assert op and op[0].startswith("يقرر المجلس"), (name, op)
        rs = [t for s, k, t in st if s == "reasoning" and k == "paragraph"]
        assert rs and not any("يقرر" in t for t in rs), (name, rs)


def test_therefore_without_order_is_not_a_heading():
    st = _sec_text("CCNEG")
    assert not [1 for s, k, t in st if s == "operative_part"], st
    assert not [1 for s, k, t in st if k == "heading" and t in ("بناء عليه", "لذلك.")], st


def test_heading_closing_block_without_order_next_is_not_a_heading():
    st = _sec_text("CCBLNEG")
    assert not [1 for s, k, t in st if s == "operative_part"], st
    assert not [1 for s, k, t in st if k == "heading" and t == "بناء عليه"], st


# Line-fragment layout (review ruling 18 Dec 02:41Z): one printed line per block, joined into paragraphs.
FRAG = FM % "تمييز مدني" + """# تمييز مدني حكم رقم : 7 /1960

- مفعول الاستئناف

-

وحيث ان المستأنف يدلي بان الحكم

البدائي قد خالف القانون لعدم

مراعاته اصول التبليغ.

في الاساس

وحيث انه يتبين من الاوراق ان

التبليغ جرى وفقا للاصول

المنصوص عنها في القانون.

لذلك

يقرر رد الاستئناف.
"""
# Control: one-line blocks that each end a sentence stay separate paragraphs.
WHOLE = FM % "تمييز مدني" + """# تمييز مدني حكم رقم : 8 /1960

وحيث ان المستأنف يدلي بان الحكم خالف القانون.

وحيث ان التبليغ جرى وفقا للاصول.

وحيث ان الاستئناف مردود.
"""
TEXTS.update({"FRAG": ("lb-repo-civil-cassation", FRAG, SRC), "WHOLE": ("lb-repo-civil-cassation", WHOLE, SRC)})


def test_line_fragments_join_into_paragraphs():
    """A paragraph printed one line per block is one paragraph node; it ends at a sentence end, and a recital opener
    (وحيث), a section caption (في الاساس) or an operative heading starts the next node."""
    st = _sec_text("FRAG")
    rs = [t for s, k, t in st if s == "reasoning" and k == "paragraph"]
    assert len(rs) == 3, rs
    assert rs[0].startswith("وحيث ان المستأنف") and rs[0].endswith("اصول التبليغ.") and "\n\n" in rs[0], rs
    assert rs[1] == "في الاساس", rs
    assert rs[2].startswith("وحيث انه يتبين") and rs[2].endswith("في القانون."), rs
    op = [t for s, k, t in st if s == "operative_part" and k == "paragraph"]
    assert op == ["يقرر رد الاستئناف."], st
    hd = st_heads = [t for s, k, t in st if k == "heading"]
    assert "لذلك" in hd, st_heads


def test_headnote_fixture_fragments_are_one_paragraph():
    rs = [t for s, k, t in _sec_text("HEADNOTE") if s == "reasoning" and k == "paragraph"]
    assert len(rs) == 1 and rs[0].startswith("وبما ان القرار") and rs[0].endswith("رد الطلب."), rs


def test_sentence_blocks_stay_separate():
    rs = [t for s, k, t in _sec_text("WHOLE") if s == "reasoning" and k == "paragraph"]
    assert len(rs) == 3 and all(t.endswith(".") and "\n" not in t for t in rs), rs


if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("ok", k)
            except Exception as e:  # noqa: BLE001
                bad += 1; print("FAIL", k, repr(e)[:400])
    sys.exit(1 if bad else 0)
