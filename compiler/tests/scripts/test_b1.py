"""B1 builder of the scripts family: synthetic Cyrillic and Japanese files build valid trees."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, ".."))
sys.path.insert(0, os.path.join(ROOT, "tests"))

from compiler.frontends.scripts import b1  # noqa: E402
from glcv import checks  # noqa: E402
from glcv.bundle import Bundle  # noqa: E402

FILES = [("ru-Cyrl/1", "ru/a.md", "# Закон о примере\n\n# Статья 1.\nтекст один\n\n# Статья 2.\nтекст два\n"),
         ("ja-Jpan/1", "ja/b.md", "第一条　目的\nこの法律は、例とする。\n第二条　定義\n用語の意味。\n"),
         ("ru-Cyrl/1", "ru/c.md", "просто текст без статей\n"),
         ("ru-Cyrl/1", "ru/d.md", "")]


def _bundle():
    out = {}
    for gid, f, txt in FILES:
        rec = dict(unit="n:test", file=f, act=f, gid=gid, root="/nonexistent", commit=None,
                   licence="not_recorded", print_derived=False, retrieved_at="2026-12-16T00:00:00Z")
        data = txt.encode("utf-8")
        tid, A, th, work = b1.build_tree(out, rec, data)
        b1.nodes(out, tid, A, th, b1.read_marks(gid, A, rec["unit"]), rec, work)
    blobs = out.pop("_blobs"); out.pop("_texts", None)
    b = Bundle(manifest={"key_spec": b1.KEY_SPEC, "releasable": False, "run": "t", "inventory": sorted(r["source_sha256"] for r in out["source"])}, tables=out, blobs=blobs)
    return b1.finish(b)


def test_checks_pass():
    b = _bundle()
    res = checks.run_all(b)
    res = res[0] if isinstance(res, tuple) else res
    bad = {r["check"]: r["examples"][:2] for r in res if not r["ok"]}
    assert not bad, bad


def test_marks_read():
    b = _bundle()
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    raws = sorted(n.get("label_raw") or "" for n in provs)
    assert "Статья 1" in raws and "Статья 2" in raws
    assert sum(1 for n in provs if n.get("label_source") == "text") >= 4
    assert any(n["kind"] == "heading" for n in b.rows("node"))


def test_deterministic():
    assert _bundle().digest() == _bundle().digest()
    ps = ["u\t%d" % i for i in range(50)]
    assert sorted(ps, key=lambda p: b1.rank(b1.SEED, p)) == sorted(ps, key=lambda p: b1.rank(b1.SEED, p))
    assert b1.rank("a", "x") != b1.rank("b", "x")


def test_maghreb_fasl_is_article():
    """P5: in a Tunisian unit an Arabic "الفصل 4" heading is an article; elsewhere it stays a chapter."""
    A = "# الفصل 4 ـ نص\nنص الفصل.\n".encode("utf-8")
    tn = b1.read_marks("ar-Arab/1", A, "n:tn")
    assert [(lab.kind, lab.step) for _, _, lab in tn] == [("provision", "art")]
    other = b1.read_marks("ar-Arab/1", A, "n:eg")
    assert all(lab.step != "art" for _, _, lab in other)


def test_body_article_under_division_heading():
    """A chapter heading over a one-article file: the article line in the body is read; a
    cross-reference that runs straight on is not."""
    A = "## 第三章　登録\n\n（登録）\n\n第三十二条　本文。\n第三条の規定により、\n".encode("utf-8")
    m = b1.read_marks("ja-Jpan/1", A, "n:jp")
    assert [(lab.kind, lab.label) for _, _, lab in m] == [("division", "3"), ("provision", "32")]


def test_build_spec_closes_sources():
    """FLAG-40143: the rule fingerprint reads every source under a context manager (no ResourceWarning)."""
    import gc, os, warnings
    from compiler.frontends.scripts import ids_bind
    pkg = os.path.dirname(ids_bind.__file__)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        a = ids_bind.build_spec(pkg, "1")
        gc.collect()
    assert [x for x in w if issubclass(x.category, ResourceWarning)] == []
    assert a == ids_bind.build_spec(pkg, "1") and sorted(a) == ["adapter", "labels", "rules", "schema"]


KO = ("## 제1조(목적)\n\n제1조(목적) 이 조례는 정한다.\n\n## 제2조(정의)\n\n제2조(정의) 뜻은 다음과 같다.\n\n"
      "## 부 칙\n\n부 칙\n\n## 제1조(시행일)\n\n제1조(시행일) 공포한 날부터 시행한다.\n\n"
      "## 부 칙 (2011. 5. 16. 조례 제1214호)\n\n이 조례는 공포한 날부터 시행한다.\n\n"
      "## 부 칙 <조례 제1401호, 2014. 11. 14.>\n\n## 제1조(시행일)\n\n제1조(시행일) 시행한다.\n\n"
      "## 제2조(경과조치)\n\n제2조(경과조치) 종전의 예에 따른다.\n")


def _one(gid, unit, txt):
    out = {}
    rec = dict(unit=unit, file="x/a.md", act="x/a.md", gid=gid, root="/nonexistent", commit=None,
               licence="not_recorded", print_derived=False, retrieved_at="2026-12-16T00:00:00Z")
    tid, A, th, work = b1.build_tree(out, rec, txt.encode("utf-8"))
    s = b1.nodes(out, tid, A, th, b1.read_marks(gid, A, unit), rec, work)
    blobs = out.pop("_blobs"); out.pop("_texts", None)
    b = Bundle(manifest={"key_spec": b1.KEY_SPEC, "releasable": False, "run": "t",
                         "inventory": sorted(r["source_sha256"] for r in out["source"])}, tables=out, blobs=blobs)
    return b1.finish(b), s


def test_korean_supplementary_blocks_are_carried():
    b, s = _one("ko-Kore/1", "l:kr-test", KO)
    assert (s["provisions"], s["carried"], s["provisions_all"]) == (2, 3, 5)
    nodes = b.rows("node")
    car = [n for n in nodes if n["kind"] == "carried"]
    assert [n["ext"]["label"] for n in car] == ["", "1214", "1401"]
    keys = {n["node_key"] for n in car}
    inner = [n for n in nodes if n["kind"] == "provision" and n["parent_key"] in keys]
    assert len(inner) == 3 and all(n["ext"]["label_key"].startswith("suppl:") for n in inner)
    # same article number in the host and in a block: distinct provision candidates, no parser key
    prov = [n for n in nodes if n["kind"] == "provision"]
    pc = [n["ext"]["provision_candidate"]["path"] for n in prov]
    assert len(set(pc)) == len(pc)
    assert all(n["ext"]["identity_status"] == "pending" and "provision_key" not in n for n in prov)
    res = checks.run_all(b)
    res = res[0] if isinstance(res, tuple) else res
    bad = {r["check"]: r["examples"][:2] for r in res if not r["ok"]}
    assert not bad, bad


def test_section_sign_under_article_is_a_division():
    txt = "Моддаи 26. Баргардонидан\nматн.\nБОБИ 3. РАСМИЁТ\n§ 1. Оғози расмиёти маъмурӣ\n"
    A = txt.encode("utf-8")
    m = b1.read_marks("tg-Cyrl/1", A, "n:tj")
    assert [(l.kind, l.step) for _, _, l in m if l.kind == "provision"] == [("provision", "art")]
    assert any(l.step == "subchp" for _, _, l in m)


def test_maghreb_sole_article():
    txt = ("فصل وحيد ـ تلغى أحكام الفقرتين الأولى والثالثة من الفصل 28.\n\n"
           "الفصل 28 الفقرة الأولى (جديدة) : نص.\n\nالفصل 28 الفقرة الثالثة (جديدة) : نص.\n")
    b, s = _one("ar-Arab/1", "n:tn", txt)
    assert s["provisions"] == 1
    m = b1.read_marks("ar-Arab/1", txt.encode("utf-8"), "n:tn")
    assert [(l.step, l.label) for _, _, l in m] == [("art", "1")]
    # outside the Maghreb units the words are not read as a sole article
    assert b1._sole_article(txt.encode(), b1._lines(txt.encode())) is not None
    assert all(l.label != "1" or l.step != "art" for _, _, l in b1.read_marks("ar-Arab/1", txt.encode("utf-8"), "n:eg"))


import hashlib  # noqa: E402

import pytest  # noqa: E402

from compiler.frontends.scripts import idkeys  # noqa: E402

needs_ids = pytest.mark.skipif(not idkeys.AVAILABLE, reason="pinned identity core not checked out")


@needs_ids
def test_keys_pin_worked_example():
    """KEYS_PIN.md worked example: the pinned core reproduces the published keys."""
    K = idkeys.K
    h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()  # noqa: E731
    r = K.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = K.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert K.node_key(t, [1]) == "n:57259d8190e30cb35948bd7bf44db410cccf30aeca44de427bd2345d43200d43"


@needs_ids
def test_persisted_keys_equal_core_recompute():
    b = _bundle()
    res = b1.bind_keys(b, idkeys.ids)
    assert "persisted_mismatch" not in res.errors, res.errors
    assert "parser_minted_provision_key" not in res.errors, res.errors
    assert res.counts.get("persisted_equal", 0) > 0, res.counts
    assert res.counts.get("persisted_differs", 0) == 0, res.counts


@needs_ids
def test_tree_keys_unique():
    b = _bundle()
    tids = [t["tree_id"] for t in b.tables["tree"]]
    assert len(tids) == len(set(tids))


def test_korean_supplementary_heading_variants():
    from compiler.frontends.scripts import labels as L
    cases = {"부 칙 (일부개정 2011. 3. 16.조례356)": "356", "부 칙 (조례 2022. 12. 30.)": "2022-12-30",
             "부 칙 <조례 제1401호, 2014. 11. 14.>": "1401", "부칙（조례 제2406호）": "2406",
             "부칙〈조례 제2406호〉": "2406", "부 칙": "", "부 칙 <제1369호, 2014. 4. 24.>": "1369",
             "부칙 (2013. 3. 8., 조례 제13112호)": "13112"}
    for t, want in cases.items():
        lab = L.parse("ko-Kore/1", t)
        assert lab is not None and (lab.kind, lab.step, lab.label) == ("carried", "suppl", want), (t, lab)
    assert L.parse("ko-Kore/1", "부칙예고") is None


def test_claimed_units_are_left_to_their_owner(tmp_path):
    (tmp_path / "claims-repo-act.tsv").write_text("s:kr-41\tglc-f-repo-act\tt\n", encoding="utf-8")
    (tmp_path / "claims-x.tsv").write_text("n:aa\tglc-f-scripts\tt\n", encoding="utf-8")
    (tmp_path / "notes.tsv").write_text("n:bb\tother\tt\n", encoding="utf-8")
    c, shas = b1.claimed(str(tmp_path))
    assert c == {"s:kr-41": "glc-f-repo-act"} and sorted(shas) == ["claims-repo-act.tsv", "claims-x.tsv"]
    us = [("s:kr-41", "ko-Kore/1", "/r", "/i", {}), ("n:aa", "ru-Cyrl/1", "/r", "/i", {})]
    keep, gaps = b1.drop_claimed(us, c)
    assert [u[0] for u in keep] == ["n:aa"] and gaps == [{"unit": "s:kr-41", "reason": "claimed by glc-f-repo-act"}]


def test_standalone_supplementary_file_states_no_carried_block():
    # a buchik-* file is one supplementary block as a whole (index: one buchik row, no art row)
    whole = "부칙(일부개정에 관한 대통령령) <제36728호,2026.9.29>\n제1조(시행일) 이 영은 공포한 날부터 시행한다.\n".encode()
    assert b1.whole_block(whole, 0, 1, 0)
    # a host file with articles and a carried block keeps its carried count
    assert not b1.whole_block(whole, 3, 1, 1)
    assert not b1.whole_block(whole, 0, 1, 1)
    # a file that does not open with 부칙 is not treated as a whole block
    assert not b1.whole_block("제1조(목적) 이 영은 ...\n".encode(), 0, 1, 0)
    assert not b1.whole_block(whole, 0, 2, 0)


def test_source_map_and_index_basis_rows():
    rec = dict(root="/r", file="a/b.md", unit="n:xx")
    sample = [("n:xx\ta/b.md", rec, b"x"), ("n:xx\tc.md", dict(rec, file="c.md"), b"y")]
    stats = [dict(id="n:xx\ta/b.md", tree_id="t:1", stated=2, stated_carried=1, carried=1),
             dict(id="n:xx\tc.md", tree_id="t:2", stated=3, carried=0)]
    held = [dict(id="n:xx\td.md", path="/r/d.md", reason="not held")]
    m = b1.source_map(sample, stats, held)
    assert m[0] == dict(id="n:xx\ta/b.md", tree_id="t:1", shard=b1.SHARD, path="/r/a/b.md", unit="n:xx",
                        file="a/b.md", source_sha256=b1.sha(b"x"), route="emit")
    # a file with carried blocks states no provision count (the index counts the host's articles only)
    assert m[1]["stated_provisions"] == 3 and m[1]["count_kind"] == "provision"
    assert m[2]["tree_id"] is None and m[2]["route"] == "held" and m[2]["shard"] is None
    assert [r["id"] for r in m] == sorted(r["id"] for r in m)
    ib = b1.index_basis(stats)
    assert ib[0]["index_articles"] == 2 and ib[0]["index_carried"] == 1 and "provisions" not in ib[0]


def test_draw_is_the_harness_draw(tmp_path):
    import random
    (tmp_path / "f").mkdir()
    paths = sorted("n:xx\tf/%04d.md" % i for i in range(3000))
    for i in range(3000):
        (tmp_path / "f" / ("%04d.md" % i)).write_bytes(b"\xff" if i % 97 == 0 else ("x%d" % i).encode())
    os.remove(tmp_path / "f" / "0001.md")
    umap = {"n:xx": ("g", str(tmp_path), str(tmp_path), {})}
    b1.unit_meta, old = (lambda idx, rec: dict(commit="c", licence="l", print_derived=False)), b1.unit_meta
    try:
        keep, held, drawn = b1.draw(paths, umap, {b1.sha(b"x2")}, n=2000)
    finally:
        b1.unit_meta = old
    assert isinstance(b1.SEED, int)
    assert sorted(drawn) == sorted(random.Random(b1.SEED).sample(paths, 2000))
    assert len(keep) + len(held) == 2000
    assert sorted([k[0] for k in keep] + [h["id"] for h in held]) == sorted(drawn)
    assert {h["reason"].split(" ")[0] for h in held} <= {"not", "tax"}


def test_korean_supplementary_heading_date_before_number():
    from compiler.frontends.scripts import labels
    G = "ko-Kore/1"
    for line, lab in [("부 칙 <2025. 12. 17. 제2231호 남원시 법령등 불부합 자치법규 일괄개정조례>", "2231"),
                      ("부 칙 <개정 2016. 8. 11.조례 제1099호>", "1099"),
                      ("부 칙 <개정 2019. 1. 1. 조례 제1246호> (문경시 행정기구 설치 조례)", "1246"),
                      ("부 칙 <조례 제1424호, 2021. 7. 1.> (직위명칭 정비)", "1424")]:
        r = labels.parse(G, line)
        assert r is not None and r.kind == "carried" and r.label == lab, line
    # an article reference without 호 inside the brackets is not a block number
    assert labels.parse(G, "부 칙 <2025. 12. 17. 제3조 개정>") is None
