"""Acceptance tests for the courts2 front end (br-tst, tr-danistay, hr-vsrh) on synthetic texts.

Run with pytest, or as a script: python3.12 compiler/tests/courts2/test_courts2.py (exit 1 on a failure).
Each check is the glcv verifier's own (run_all, c04_determinism, K01..K03), never a self-comparison."""
import copy, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(ROOT, "compiler", "frontends", "courts2"))
sys.path.insert(0, os.path.join(ROOT, "compiler", "frontends"))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
import run as R  # noqa: E402
from glcv.checks import run_all, c04_determinism, Index  # noqa: E402
from glcv.bundle import Bundle  # noqa: E402

BR = """A C Ó R D Ã O
2ª Turma
GMXX/abc

RECURSO DE REVISTA. HORAS EXTRAS. Ementa da decisão em texto corrido.

Vistos, relatados e discutidos estes autos de Recurso de Revista n° TST-RR-1-00.2020.5.01.0001, em que é Recorrente EMPRESA X e Recorrido FULANO.

O Tribunal Regional deu provimento ao recurso ordinário. É o relatório.

V O T O

1 - CONHECIMENTO. Satisfeitos os pressupostos de admissibilidade, conheço do recurso.

ISTO POSTO

ACORDAM os Ministros da Segunda Turma do Tribunal Superior do Trabalho, por unanimidade, conhecer do recurso e negar-lhe provimento.

Brasília, 1 de março de 2023.

Firmado por assinatura digital (MP 2.200-2/2001)

NOME DO MINISTRO
Ministro Relator
"""

TR = """Danıştay 5. Daire Başkanlığı 2024/1 E. , 2024/2 K.
"İçtihat Metni"
T.C.
D A N I Ş T A Y
BEŞİNCİ DAİRE
Esas No : 2024/1
Karar No : 2024/2
TEMYİZ EDEN (DAVACI) : ...
KARŞI TARAF (DAVALI) : ... Bakanlığı
İstemin Özeti : ... İdare Mahkemesince verilen kararın temyizen incelenerek bozulması istenilmektedir.
Danıştay Tetkik Hakimi Düşüncesi : Temyiz isteminin reddi gerektiği düşünülmektedir.
TÜRK MİLLETİ ADINA
Karar veren Danıştay Beşinci Dairesince, Tetkik Hakiminin açıklamaları dinlendikten sonra gereği görüşüldü:
Temyize konu karar usul ve hukuka uygun olup, temyiz isteminin reddine, 1/1/2024 tarihinde oybirliğiyle karar verildi.
"""

HR = """REPUBLIKA HRVATSKA

VRHOVNI SUD REPUBLIKE HRVATSKE

Broj: Rev 1/2020-2

Vrhovni sud Republike Hrvatske u vijeću sastavljenom od sudaca A, B i C, u pravnoj stvari tužitelja D. protiv tuženika E., odlučujući o reviziji tužitelja,

p r e s u d i o  j e:

Revizija tužitelja odbija se kao neosnovana.

Obrazloženje

Prvostupanjskom presudom odbijen je tužbeni zahtjev. Revizija nije osnovana.

Predsjednik vijeća:

Ime Prezime, v.r.
"""

TEXTS = {"br-tst": BR, "tr-danistay": TR, "hr-vsrh": HR}


def rec(court, did, text, date="2024-01-01", case="R-1/2024"):
    return dict(decision_id=did, court_id=court, date=date, case_number=case, official_identifier=None,
                decision_type="Acórdão" if court == "br-tst" else ("Presuda" if court == "hr-vsrh" else None),
                language=None, official_url="https://example.invalid/" + did, source="", release="synthetic-fixture",
                _path="synthetic/%s.txt" % did, _text=text)


def build(court, recs, run="run-courts2-test"):
    return R.build_shard(court, recs, run)


def kinds(b):
    ix = Index(b)
    root = {t["tree_id"]: t["root_key"] for t in b.rows("tree")}
    return ix, {tid: [c["kind"] for c in ix.children.get(rk, [])] for tid, rk in root.items()}


def failed(res):
    return [x["check"] for x in res if not x["ok"]]


def test_each_court_passes_all_checks():
    for court, text in TEXTS.items():
        b, stats = build(court, [rec(court, court + "-syn-1", text)])
        res, _ = run_all(b)
        assert not failed(res), (court, failed(res))
        assert stats[0]["valid"] and stats[0]["replay"], (court, stats[0])


def test_sections_in_order():
    want = {"br-tst": ["header", "facts", "reasoning", "operative_part"],
            "tr-danistay": ["header", "facts", "reasoning", "operative_part"],
            "hr-vsrh": ["header", "facts", "operative_part", "reasoning"]}
    for court, text in TEXTS.items():
        b, _ = build(court, [rec(court, court + "-syn-1", text)])
        _, ks = kinds(b)
        got = [k for k in list(ks.values())[0] if k != "signature"]
        assert got[:4] == want[court], (court, got)


def test_br_spaced_title_is_in_the_header_not_operative():
    b, _ = build("br-tst", [rec("br-tst", "br-tst-syn-1", BR)])
    ix = Index(b)
    leaves = [n for n in ix.nodes if n["kind"] in ("heading", "note") and n["segments"]]
    first = min(leaves, key=lambda n: n["segments"][0][1])
    assert first["segments"][0][1] == 0  # the block opening with the spaced title is a header leaf
    assert ix.by_key[first["parent_key"]]["kind"] == "header"
    ops = [n for n in ix.nodes if n["kind"] == "operative_part"]
    # the operative part starts at "ISTO POSTO" (the line before the final ACORDAM), never at the title
    assert len(ops) == 1 and ops[0]["segments"][0][1] == BR.encode().index(b"ISTO POSTO")


def test_determinism_two_builds():
    for court, text in TEXTS.items():
        b1, _ = build(court, [rec(court, court + "-syn-1", text)], run="run-a")
        b2, _ = build(court, [rec(court, court + "-syn-1", text)], run="run-b")
        r = c04_determinism(b1, b2)
        assert r["ok"], (court, r["examples"][:3])


def test_same_docket_and_date_distinct_ids_pass_k01():
    for court, text in TEXTS.items():
        recs = [rec(court, court + "-syn-1", text), rec(court, court + "-syn-2", text + "\n")]
        b, _ = build(court, recs)
        res, _ = run_all(b)
        assert len(b.rows("decision")) == 2
        assert len({t["tree_id"] for t in b.rows("tree")}) == 2
        assert not failed(res), (court, failed(res))


def test_one_top_level_operative_part_k02():
    for court, text in TEXTS.items():
        b, _ = build(court, [rec(court, court + "-syn-1", text)])
        _, ks = kinds(b)
        assert list(ks.values())[0].count("operative_part") == 1, court
        res, _ = run_all(b)
        assert [x for x in res if x["check"] == "K02_operative"][0]["ok"]


def test_swapped_party_row_owner_fails_k03():
    b, _ = build("tr-danistay", [rec("tr-danistay", "tr-danistay-syn-1", TR)])
    rows = b.rows("party")
    assert len(rows) == 2, rows
    assert sorted(r["role"] for r in rows) == ["claimant", "defendant"], [r["role"] for r in rows]
    res, _ = run_all(b)
    assert [x for x in res if x["check"] == "K03_parties"][0]["ok"]
    bad = copy.deepcopy(b.tables)
    p = bad["party"]
    p[0]["node"], p[1]["node"] = p[1]["node"], p[0]["node"]
    b2 = Bundle(manifest=copy.deepcopy(b.manifest), tables=bad, blobs=b.blobs)
    res2, _ = run_all(b2)
    assert not [x for x in res2 if x["check"] == "K03_parties"][0]["ok"]


def test_tr_no_heading_short_form_gets_operative():
    text = ("Danıştay 2. Daire Başkanlığı 2024/3 E. , 2024/4 K.\nT.C.\nD A N I Ş T A Y\nİKİNCİ DAİRE\n"
            "Esas No : 2024/3\nKarar No : 2024/4\nYETKİLİ YARGI YERİNİN BELİRLENMESİ KARARI\n"
            "Davacı ... tarafından açılan davada yetkili yargı yeri belirlenmiştir.\n"
            "Bu nedenle davanın ... İdare Mahkemesinde görülmesine, 2/2/2024 tarihinde oybirliğiyle karar verildi.\n")
    b, st = build("tr-danistay", [rec("tr-danistay", "tr-danistay-syn-3", text)])
    _, ks = kinds(b)
    assert list(ks.values())[0][-1] == "operative_part", ks
    assert st[0]["valid"] and st[0]["replay"]


def test_unknown_is_not_a_pass():
    v = R.verdict([{"check": "C01_replay_source", "ok": True, "examples": []}])
    assert "C03_replay" in v[0] and "C03_replay" in v[1]


def test_bulk_paths_match_the_held_layout():
    import bulk as B
    assert B.rel_path("br-tst", {"decision_id": "tst-doc-ab"}) == "br-tst/texts/tst-doc-ab.txt"
    assert B.rel_path("br-tst", {"decision_id": "tst-dj-1-x"}) == "br-tst/texts/tst-dj-1-x.txt"
    assert B.rel_path("br-tst", {"decision_id": "br-tst-1006"}) == "br-tst/br-tst-1006.txt"
    assert B.rel_path("tr-danistay", {"decision_id": "tr-danistay-1"}) == "tr-danistay/tr-danistay-1.txt"
    assert B.rel_path("hr-vsrh", {"decision_id": "ab"}) == "hr-vsrh/text/ab.txt"
    try:
        B.rel_path("coe-ecthr", {"decision_id": "x"}); assert False
    except SystemExit:
        pass


def test_file_bytes_are_replayed_unchanged():
    import tempfile
    raw = TEXTS["hr-vsrh"].replace("\n", "\r\n").encode("utf-8")
    with tempfile.NamedTemporaryFile(delete=False, dir=os.path.dirname(__file__), suffix=".txt") as f:
        f.write(raw)
    try:
        r = dict(decision_id="hrfile1", court_id="hr-vsrh", _path="hr-vsrh/text/hrfile1.txt", _file=f.name,
                 date="2020-01-01", decision_type="Presuda")
        b, stats = R.build_shard("hr-vsrh", [r], "run-t")
        assert stats[0]["valid"] and stats[0]["replay"], stats[0]
        assert raw in b.blobs.values()
    finally:
        os.unlink(f.name)


def test_tr_dissent_is_found_before_the_fallback():
    # FLAG-20152: the dissent's own "Açıklanan nedenlerle" line must not become the operative part
    sys.path.insert(0, ROOT)
    from compiler.frontends.courts2 import rules_tr
    lines = ['T.C.', 'TÜRK MİLLETİ ADINA', 'Dosya incelendi.',
             'İstemin reddine oyçokluğuyla karar verildi.',
             'KARŞI OY', 'Açıklanan nedenlerle çoğunluk kararına katılmıyorum.']
    pos, units = 0, []
    for line in lines:
        end = pos + len(line.encode()); units.append((pos, end, line)); pos = end + 1
    res = rules_tr.classify(units, "\n".join(lines).encode(), {})
    assert [sec for sec, _ in res["labels"]][-3:] == ["operative_part", "opinion", "opinion"], res["labels"]
    # with a heading: KARAR SONUCU inside the dissent is not the majority's
    lines2 = ['T.C.', 'TÜRK MİLLETİ ADINA', 'Dosya incelendi.', 'Açıklanan nedenlerle reddine karar verildi.',
              'KARŞI OY', 'KARAR SONUCU', 'Kabul edilmelidir.']
    pos, units = 0, []
    for line in lines2:
        end = pos + len(line.encode()); units.append((pos, end, line)); pos = end + 1
    res = rules_tr.classify(units, "\n".join(lines2).encode(), {})
    assert [sec for sec, _ in res["labels"]][3:] == ["operative_part", "opinion", "opinion", "opinion"], res["labels"]


def test_hr_docket_glued_to_label_is_not_an_official_id():
    t = TEXTS["hr-vsrh"].replace("Broj: Rev 1/2020-2", "Broj:I Kž-374/1990-3")
    b, st = build("hr-vsrh", [rec("hr-vsrh", "hr-syn-glued", t)])
    assert st[0]["valid"] and st[0]["replay"], st[0]
    assert all(not d.get("official_ids") for d in b.rows("decision")) or \
        all("Kž-374/1990-3" not in str(d.get("official_ids")) for d in b.rows("decision"))
    b2, st2 = build("hr-vsrh", [rec("hr-vsrh", "hr-syn-spaced", TEXTS["hr-vsrh"])])
    # no id count held: the docket is a candidate only, never an official id (FLAG-70164)
    assert not any(d.get("official_ids") for d in b2.rows("decision"))
    assert "Rev 1/2020-2" in str([d.get("ext") for d in b2.rows("decision")])


def test_official_id_only_when_count_is_one():
    from courts2 import common as C
    key = C.id_key("hr-vsrh", "docket", "Rev 1/2020-2")
    try:
        C.ID_COUNTS = {key: 1}
        b, st = build("hr-vsrh", [rec("hr-vsrh", "hr-syn-one", TEXTS["hr-vsrh"])])
        assert st[0]["valid"], st[0]
        assert "Rev 1/2020-2" in str([d.get("official_ids") for d in b.rows("decision")])
        C.ID_COUNTS = {key: 2}
        b, st = build("hr-vsrh", [rec("hr-vsrh", "hr-syn-two", TEXTS["hr-vsrh"])])
        assert not any(d.get("official_ids") for d in b.rows("decision"))
        assert "Rev 1/2020-2" in str([d.get("ext") for d in b.rows("decision")])
    finally:
        C.ID_COUNTS = None


def _tr_units(lines):
    pos, units = 0, []
    for line in lines:
        end = pos + len(line.encode()); units.append((pos, end, line)); pos = end + 1
    return units


def _tr_opinions(*captions, extra=()):
    lines = ['T.C.', 'TÜRK MİLLETİ ADINA', 'Dosya incelendi.', *extra,
             'KARAR SONUCU', 'İstemin reddine oyçokluğuyla karar verildi.']
    for i, c in enumerate(captions):
        lines.extend([c, f'{i+1}. nedenle karara katılmıyorum.'])
    b, st = build("tr-danistay", [rec("tr-danistay", "tr-syn-op", "\n".join(lines) + "\n")])
    assert st[0]["valid"] and st[0]["replay"], st[0]
    res, _ = run_all(b)
    assert not failed(res), failed(res)
    return [o["opinion_type"] for o in b.rows("opinion")], kinds(b)[1]


def test_tr_each_caption_is_its_own_opinion():
    # FLAG-20153 (tester test_opinions_tr_b): two captions are two opinion containers
    assert len(_tr_opinions('KARŞI OY:')[0]) == 1
    t, k = _tr_opinions('KARŞI OY:', 'KARŞI OY:')
    assert len(t) == 2 and list(k.values())[0].count("opinion") == 2, (t, k)
    t, _ = _tr_opinions('AZLIK OYU', 'GEREKÇEDE KARŞI OY:', 'A Z L I K O Y U')
    assert t == ["dissent", "concurrence", "dissent"], t


def test_tr_marked_and_inline_captions():
    # FLAG-20154: "(X)-KARŞI OY-" and "Karşı Oy : text" on one line are captions
    for c in ['(X)-KARŞI OY-', 'XX- KARŞI OY:', 'Karşı Oy : Çoğunluk görüşüne katılmıyorum.', 'AYRIŞIK OY',
              'KARŞI OY YAZISI']:
        t, k = _tr_opinions(c)
        assert len(t) == 1, (c, t, k)


def test_tr_prose_mentions_are_not_captions():
    from compiler.frontends.courts2 import rules_tr as RT
    for line in ['Karşı oy kullanmıştır.', 'karşı oy kullanan üye ile', 'Karşı oy yazısı aşağıdadır.',
                 'KARŞI OYUN gerekçesi', 'Azlık oyu ile karar verildi.']:
        assert not RT.OPCAP.match(RT.up(line).strip()), line
    t, _ = _tr_opinions(extra=['Üye A. karşı oy kullanmıştır.', 'Karşı oy kullanan üyenin görüşü dosyadadır.'])
    assert t == [], t



if __name__ == "__main__":
    bad = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            try:
                f(); print("PASS", k)
            except Exception as e:
                bad += 1; print("FAIL", k, repr(e)[:300])
    sys.exit(1 if bad else 0)


def test_tr_old_form_dissent_is_not_facts():
    # old published form: no TÜRK MİLLETİ ADINA and no headings; the dissent's own "Dava konusu ..."
    # must not open the facts section after the caption (s00 17799800, s01 17585100 / 17727000)
    text = ("6. Daire 1986/772 E. , 1987/110 K.\n\"İçtihat Metni\"Daire : ALTINCI DAİRE\nKarar Yılı : 1987\n"
            "Karar No : 110\nEsas Yılı : 1986\nEsas No : 772\nKarar Tarihi : 09/02/987\n"
            "İMAR PLANI İLE İLGİLİ ÖZET\n"
            "Dava, plan değişikliğinin iptali istemiyle açılmıştır.\n"
            "Dosyanın incelenmesinden; taşınmazın plan kapsamında kaldığı anlaşılmaktadır.\n"
            "Açıklanan nedenlerle, mahkeme kararının onanmasına oyçokluğu ile karar verildi.\n"
            "KARŞI OY:\n"
            "Dava konusu taşınmazın planda iskan alanı olduğu görülmektedir.\n"
            "Açıklanan nedenlerle karara karşıyım.\n")
    b, st = build("tr-danistay", [rec("tr-danistay", "tr-danistay-syn-old", text)])
    _, ks = kinds(b)
    seq = list(ks.values())[0]
    assert "opinion" in seq and "facts" not in seq[seq.index("opinion"):], seq
    assert "operative_part" in seq and seq.index("operative_part") < seq.index("opinion"), seq
    assert st[0]["opinions"] == 1 and st[0]["operative"] == 1, st[0]
    assert st[0]["valid"] and st[0]["replay"]
