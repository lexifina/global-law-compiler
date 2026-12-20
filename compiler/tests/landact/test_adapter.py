"""Acceptance tests of the landing-per-act adapter on synthetic files (no corpus access)."""
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from glcv import keys, checks                     # noqa: E402
from glcv.bundle import Bundle                     # noqa: E402
from compiler.frontends.landact import adapter     # noqa: E402
from compiler.frontends.landact.run import finish, index_row   # noqa: E402

KEYLIST = ("# Arrêté du 3 mars 1999 relatif aux essais\n\n- Nature : Arrêté\n- Date : 1999-03-03\n"
           "- Source : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000000001\n\n"
           "Le ministre,\n\nVu le code ;\n\nArrête :\n\n## Article 1\n\nArt. 1. - Le présent arrêté s'applique.\n\n"
           "## Article 2\n\nArt. 2. - Il entre en vigueur le lendemain.\n").encode()
YAML = ("---\ntitle: Verordening parkeren 2008\nidentifier: CVDR1\n---\n\n# Verordening parkeren 2008\n\n"
        "## Hoofdstuk 1 Algemeen\n\n### Artikel 1 Begrippen\n\nIn deze verordening wordt verstaan onder...\n\n"
        "### Artikel 2 Toepassing\n\nDeze verordening is van toepassing.\n\n## Hoofdstuk 2 Slot\n\n"
        "### Artikel 3 Inwerkingtreding\n\nDeze verordening treedt in werking.\n\n## Bijlage 1\n\nKaart.\n").encode()
WHOLE = "# Aviso\n\nTorna público o resultado do certame realizado em 2001.\n".encode()


def rec(name, unit="2:test", path=None, **kw):
    r = dict(unit=unit, act=name, path=path or name + ".md", work="w:%s/%s" % (unit, name), expression="current",
             holding=unit, retrieved_from="file:/fixture/" + (path or name))
    if not kw.get("commit") and not kw.get("release"):
        r["retrieved_at"] = "2026-12-14T00:00:00Z"       # table 31: a fixture held from no commit carries a time
    r.update(kw)
    return r


def bundle(items):
    out = {}
    stats = []
    for r, data in items:
        tid, st = adapter.emit(out, r, data, keys, "test")
        stats.append((tid, st))
    blobs = out.pop("_blobs")
    out.pop("_seen", None)
    b = finish(Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False, "run": "test"},
                      tables=out, blobs=blobs))
    return b, stats


def all_pass(b):
    res, _ = checks.run_all(b)
    bad = [(r["check"], r["num"], r["den"], r["examples"][:1]) for r in res if not r["ok"]]
    assert not bad, bad
    return res


def test_key_list_front_and_articles():
    b, [(tid, st)] = bundle([(rec("a1"), KEYLIST)])
    assert st["provisions"] == 2 and st["preamble"] == 1 and not st["whole_text"]
    roles = [n.get("ext", {}).get("role") for n in b.rows("node") if n["kind"] == "note"]
    assert "publisher_key_list" in roles
    all_pass(b)


def test_yaml_frontmatter_divisions_annex():
    b, [(tid, st)] = bundle([(rec("cvdr1"), YAML)])
    assert st["front_matter"] and st["provisions"] == 3 and st["divisions"] == 2 and st["annexes"] == 1
    all_pass(b)


def test_whole_body_is_one_provision():
    b, [(tid, st)] = bundle([(rec("aviso"), WHOLE)])
    assert st["whole_text"] and st["provisions"] == 1
    all_pass(b)


def test_print_derived_quality():
    b, _ = bundle([(rec("p1", print_derived=True), KEYLIST)])
    assert any(n.get("quality") == "print_derived" for n in b.rows("node"))
    all_pass(b)


def test_deterministic_and_reverse_order_two_paths():
    """Same bytes at two paths: two acquisitions, two trees; keys independent of processing order."""
    r1, r2 = rec("x", path="a/x.md"), rec("x2", path="b/x.md")
    b1, s1 = bundle([(r1, KEYLIST), (r2, KEYLIST)])
    b2, s2 = bundle([(r2, KEYLIST), (r1, KEYLIST)])
    acq1 = {a["acquisition_id"] for a in b1.rows("acquisition")}
    assert len(acq1) == 2 and acq1 == {a["acquisition_id"] for a in b2.rows("acquisition")}
    assert len(b1.rows("source")) == 1
    assert {t for t, _ in s1} == {t for t, _ in s2} and len({t for t, _ in s1}) == 2
    k1 = sorted((n["node_key"], n["content_key"], n["subtree_key"]) for n in b1.rows("node"))
    k2 = sorted((n["node_key"], n["content_key"], n["subtree_key"]) for n in b2.rows("node"))
    assert k1 == k2
    pk = lambda b: {(n["tree_id"], "/".join(n["ext"]["path"])) for n in b.rows("node") if n["kind"] == "provision"}
    assert pk(b1) == pk(b2) and len(pk(b1)) == 4
    all_pass(b1)


def test_unknown_licence_not_releasable():
    b, _ = bundle([(rec("a1"), KEYLIST)])
    assert all(a["licence"] == "not_recorded" for a in b.rows("acquisition"))
    assert b.manifest["releasable"] is False


def test_index_row_explains_preamble_only():
    st = dict(provisions=2, preamble=1)
    assert "explanation" in index_row("2:t", "a", "w:2:t/a", 3, st)
    assert "explanation" not in index_row("2:t", "a", "w:2:t/a", 4, st)   # real shortfall stays unexplained
    assert "explanation" not in index_row("2:t", "a", "w:2:t/a", 2, st)


def test_crlf_and_nfc_offsets_reread():
    data = KEYLIST.replace(b"\n", b"\r\n")
    b, [(tid, st)] = bundle([(rec("crlf"), data)])
    assert st["provisions"] == 2
    all_pass(b)


def test_astral_decomposed_and_trailing_empty_lines():
    # astral code points (4 UTF-8 bytes), a decomposed accent that NFC composes, and trailing blank lines
    s = ("# Lei n.\u00ba 1 \U0001F4DC\n\n## Artigo 1.\u00ba\n\nA cobran\u0063\u0327a \U00020000 \u00e9 devida.\n\n"
         "## Artigo 2.\u00ba\n\nRevoga-se o disposto em contr\u00e1rio.\n\n\n\n")
    b, [(tid, st)] = bundle([(rec("astral"), s.encode())])
    assert st["provisions"] == 2
    A = b.blobs[b.rows("text")[0]["text_sha256"]]
    for n in b.rows("node"):
        for seg in n["segments"]:
            A[seg[1]:seg[2]].decode("utf-8")      # every span cuts on code point boundaries
    all_pass(b)


def test_acquisition_binds_revision():
    out = {}
    adapter.emit(out, rec("x", commit="aaa"), WHOLE, keys, "t")
    adapter.emit(out, rec("x", commit="bbb"), WHOLE, keys, "t")
    ids = [r["acquisition_id"] for r in out["acquisition"]]
    assert len(set(ids)) == 2


def test_build_shard_store_layout(tmp_path, monkeypatch):
    import gzip
    import json as _j
    from compiler.frontends.landact import run as R
    root = tmp_path / "corpus"
    (root / "a").mkdir(parents=True)
    (root / "a" / "k.md").write_bytes(KEYLIST)
    (root / "a" / "y.md").write_bytes(YAML)
    (root / "a" / "y2.md").write_bytes(YAML)          # same bytes at a second path: two trees, one source row
    scope = tmp_path / "gen1"
    scope.mkdir()
    (scope / "UNITS.json").write_text(_j.dumps({"units": [dict(unit="2:test", root=str(root), licence="CC-BY-4.0",
                                                                corpus_commit="c1", print_derived=False)]}))
    rows = ["0\t2:test\tk\ta/k.md\t2\t", "0\t2:test\ty\ta/y.md\t3\t", "0\t2:test\ty2\ta/y2.md\t\t",
            "0\t2:test\tgone\ta/gone.md\t1\t", "0\t2:test\td\ta/d\t2\t", "0\t2:test\te\ta/e\t1\t"]
    (root / "a" / "d").mkdir()
    (root / "a" / "d" / "p1.md").write_bytes(YAML)
    (root / "a" / "d" / "p2.md").write_bytes(KEYLIST)
    (root / "a" / "e").mkdir()                        # a directory with no .md file: a loss, never a pass
    with gzip.open(scope / "FILES.tsv.gz", "wt") as f:
        f.write("\n".join(rows) + "\n")
    monkeypatch.setattr(R, "TAX", str(tmp_path / "none.tsv"))
    sh, msg = R.build_shard(str(scope), 0, "t")
    d = scope / "s00"
    assert (d / "manifest.json").exists() and (d / "tables").is_dir() and (d / "blobs").is_dir()
    st = [_j.loads(l) for l in open(d / "stats.jsonl")]
    by = {s["id"].split("/", 1)[1]: s for s in st}
    assert {k: v["route"] for k, v in by.items()} == {"k": "emit", "y": "emit", "y2": "emit", "gone": "gap",
                                                      "d/p1": "emit", "d/p2": "emit", "e": "error"}
    assert by["d/p1"]["stated"] is None and "coverage gap" in by["gone"]["errors"][0]
    assert all(s["stated"] is None and s["stated_basis"] == "legacy_index_incl_preamble_annex"
               for s in st)
    assert {k: v["stated_legacy"] for k, v in by.items()} == {
        "k": 2, "y": 3, "y2": None, "gone": 1, "d/p1": None, "d/p2": None, "e": 1}
    for s in [v for v in st if v["route"] == "emit"]:
        assert s["sha_ok"] is True and s["replay"] == "pass" and s["validator"] == "pass", s
        assert s["tree_id"].startswith("t:") and s["provisions"] == (2 if s["id"].endswith(("/k", "/p2")) else 3)
    man = _j.load(open(d / "manifest.json"))
    bad = [r for r in man["validator_shard"] if not r["ok"]]
    assert man["verdicts"]["validator_shard_ok"] is False      # the unreadable file is a loss, never a pass
    assert [r["check"] for r in bad] == ["C08_index"] and len(bad[0]["examples"]) == 1
    assert "2:test/e" in bad[0]["examples"][0]               # the explained gap and directory are not losses
    assert man["verdicts"]["routes"] == {"emit": 5, "profile": 0, "gap": 1, "error": 1}
    b = Bundle.load(str(d))
    assert len(b.rows("source")) == 2 and len(b.rows("acquisition")) == 5 and len(b.rows("tree")) == 5
    assert R.build_shard(str(scope), 0, "t")[1] == "skipped"
    from compiler.frontends.landact.summary import summarise
    sm = summarise(str(scope))
    assert sm["total"]["trees"] == 5 and sm["total"]["provisions"] == 13 and sm["shares"]["basic_pass"] == 1.0
    assert sm["total"]["route_error"] == 1 and sm["total"]["route_gap"] == 1 and sm["shard_validator"] == {"false": 1}
    assert sm["by_language"]["und"]["counts"]["trees"] == 5


def test_index_row_explains_preamble_and_annexes():
    from compiler.frontends.landact.run import index_row
    st = dict(provisions=2, preamble=1, annexes=36)
    assert "annexes" in index_row("u", "a", "w:u/a", 39, st)["explanation"]       # 2 + 1 + 36
    assert "preamble" in index_row("u", "a", "w:u/a", 3, st)["explanation"]
    assert "explanation" not in index_row("u", "a", "w:u/a", 40, st)                 # a real loss stays a loss
    assert "explanation" not in index_row("u", "a", "w:u/a", 2, st)


def test_claims_of_other_lanes_excluded_fail_closed(tmp_path):
    from compiler.frontends.landact import scope
    (tmp_path / "claims-x.tsv").write_text("2:a-unit\tglc-f-gazette\tT\n2:b-unit\tglc-f-land-act\tT\n")
    (tmp_path / "other.tsv").write_text("2:c-unit\tglc-f-gazette\tT\n")
    got, used = scope.read_claims(str(tmp_path))
    assert set(got) == {"2:a-unit"} and "glc-f-gazette" in got["2:a-unit"]
    assert [u[0] for u in used] == ["claims-x.tsv"] and used[0][2] == 2
    r = {"u": "2:a-unit", "root": ""}
    assert scope.exclusion(r, got).startswith("claimed by glc-f-gazette")
    assert scope.exclusion({"u": "2:b-unit", "root": ""}, got) is None
    (tmp_path / "claims-bad.tsv").write_text("2:d-unit\n")
    import pytest
    with pytest.raises(ValueError):
        scope.read_claims(str(tmp_path))


def test_rescope_drops_claimed_units_and_reshards(tmp_path, monkeypatch):
    import gzip as gz
    import json as js
    from compiler.frontends.landact import scope
    src, out = tmp_path / "a", tmp_path / "b"
    src.mkdir()
    units = [dict(unit="2:x", root="", files=3), dict(unit="2:y", root="", files=2),
             dict(unit="2:z", root="", excluded="sealed")]
    js.dump(dict(units=units, files_sha256="0", shards=2), open(src / "UNITS.json", "w"))
    with gz.open(src / "FILES.tsv.gz", "wt") as f:
        for i, u in enumerate(["2:x"] * 3 + ["2:y"] * 2):
            f.write("%d\t%s\tact%d\tp%d\t\t\n" % (i // 2, u, i, i))
    monkeypatch.setattr(scope, "SHARD", 2)
    doc = scope.rescope(str(src), str(out), {"2:x": "claimed by glc-f-gazette"})
    raw = (out / "FILES.tsv.gz").read_bytes()
    assert raw[4:8] == bytes(4)
    again = tmp_path / "different"
    copy = scope.rescope(str(src), str(again), {"2:x": "claimed by glc-f-gazette"})
    assert raw == (again / "FILES.tsv.gz").read_bytes()
    assert doc["files_sha256"] == copy["files_sha256"]
    rows = [l.split("\t") for l in gz.open(out / "FILES.tsv.gz", "rt")]
    assert [(r[0], r[1], r[2]) for r in rows] == [("0", "2:y", "act3"), ("0", "2:y", "act4")]
    by = {e["unit"]: e for e in doc["units"]}
    assert by["2:x"]["excluded"].startswith("claimed") and by["2:z"]["excluded"] == "sealed"
    assert by["2:y"]["first_shard"] == 0 and doc["shards"] == 1


def test_staged_run_reads_stage_records_corpus_path(tmp_path, monkeypatch):
    import gzip
    import json as _j
    from compiler.frontends.landact import run as R
    stage = tmp_path / "stage"
    srv = "/data/lint/nat2/corpora/x-unit"                 # recorded path; never read in this test
    (stage / srv.lstrip("/") / "a").mkdir(parents=True)
    (stage / srv.lstrip("/") / "a" / "k.md").write_bytes(KEYLIST)
    scope = tmp_path / "gen1"
    scope.mkdir()
    (scope / "UNITS.json").write_text(_j.dumps({"units": [dict(unit="2:x", root=srv, licence="CC0",
                                                                corpus_commit="c", print_derived=False)]}))
    with gzip.open(scope / "FILES.tsv.gz", "wt") as f:
        f.write("0\t2:x\tk\ta/k.md\t2\t\n")
    monkeypatch.setattr(R, "TAX", str(tmp_path / "none.tsv"))
    monkeypatch.setattr(R, "STAGE", str(stage))
    R.build_shard(str(scope), 0, "t")
    st = [_j.loads(l) for l in open(scope / "s00" / "stats.jsonl")]
    assert st[0]["route"] == "emit" and st[0]["sha_ok"] is True and st[0]["replay"] == "pass"
    acq = [_j.loads(l) for l in open(scope / "s00" / "tables" / "acquisition.jsonl")]
    blob = _j.dumps(acq)
    assert srv + "/a/k.md" in blob and str(stage) not in blob
    man = _j.load(open(scope / "s00" / "manifest.json"))
    assert man["build"]["staged"] is True and str(stage) not in _j.dumps(man)


def test_verdicts_missing_and_zero_denominators_are_not_pass():
    from compiler.frontends.landact.run import verdicts
    ok = lambda c, n, d: dict(check=c, num=n, den=d, ok=(n == d))
    good = [ok("C01_replay_source", 1, 1), ok("C03_replay", 1, 1), ok("C02_required", 5, 5)]
    assert verdicts(good, 1, 1)["replay"] == "pass" and verdicts(good, 1, 1)["replay_den"]["C03_replay"] == [1, 1]
    no_c01 = [r for r in good if r["check"] != "C01_replay_source"]
    assert verdicts(no_c01, 1, 1)["replay"] == "missing"
    zero = [ok("C01_replay_source", 0, 0), ok("C03_replay", 1, 1), ok("C02_required", 5, 5)]
    assert verdicts(zero, 1, 1)["replay"] == "missing"
    red = [ok("C01_replay_source", 0, 1), ok("C03_replay", 0, 0)]
    assert verdicts(red, 1, 1)["replay"] == "fail"                 # red prevails over missing
    assert verdicts([], 1, 1)["validator"] == "missing" and verdicts([], 1, 1)["replay"] == "missing"


SECTIONS = ("# Verordening leerlingenvervoer\n\nHoofdstuk 5 Rechtmatigheid\n\n## Section 26\n\n"
            "Artikel 26 Doorgeven van wijzigingen\n\nDe ouders zijn verplicht wijzigingen door te geven.\n\n"
            "## Section 27\n\nArtikel 27 Be\u00ebindiging, opschorting, herziening, intrekking en terugvordering van de "
            "vervoersvoorziening\n\n1. Het college kan een besluit beëindigen.\n\na.\n\nniet meer is voldaan;\n\n"
            "2. De kosten kunnen worden teruggevorderd.\n\nHoofdstuk 6. Slotbepalingen\n\n## Section 28\n\n"
            "Artikel 28. Beslissing in gevallen waarin de regeling niet voorziet\n\nHet college beslist.\n\n"
            "## Section 29\n\nArtikel 29. Hardheidsclausule\n\nHet college kan afwijken.\n").encode()


def test_unmarked_article_in_gap_is_a_provision_not_a_heading():
    b, [(tid, st)] = bundle([(rec("cvdr2"), SECTIONS)])
    A = b.blobs[next(iter(b.blobs))] if isinstance(b.blobs, dict) else None
    nodes = b.rows("node")
    def text(n):
        s0, e0 = n["segments"][0][1], n["segments"][0][2]
        return SECTIONS[s0:e0].decode()
    heads = [text(n) for n in nodes if n["kind"] == "heading" and n.get("ext", {}).get("role") != "title"]
    assert all("Artikel" not in h and len(h) < 120 for h in heads), heads
    provs = [n for n in nodes if n["kind"] == "provision"]
    assert st["provisions"] == 4 and st["unmarked_provisions"] == 1
    art27 = [n for n in provs if n["ext"].get("boundary") == "unmarked"]
    assert len(art27) == 1 and text(art27[0]).startswith("Artikel 27") and "teruggevorderd" in text(art27[0])
    assert art27[0]["ext"]["path"] == ["art:27"]
    steps = {n["node_key"]: n["ext"].get("step") for n in nodes if n["kind"] == "division"}
    assert steps[art27[0]["parent_key"]] == "sect-group:27"
    assert "Hoofdstuk 6" in " ".join(heads)
    all_pass(b)


def test_unit_separator_kept_in_content_keys():
    """U+001F is not Unicode White_Space: it stays in the words a content key hashes (FLAG-10165)."""
    a = "# T\n\n## Artikel 1\n\nde\u001fkosten worden betaald.\n\n## Artikel 2\n\nSlot.\n"
    bx, _ = bundle([(rec("us1"), a.encode())])
    by, _ = bundle([(rec("us1"), a.replace("\u001f", " ").encode())])
    kx = [n["content_key"] for n in bx.rows("node") if n["kind"] == "provision"]
    ky = [n["content_key"] for n in by.rows("node") if n["kind"] == "provision"]
    assert kx[0] != ky[0] and kx[1] == ky[1]
    assert keys.norm_words("a\u001fb") == "a\u001fb"
    all_pass(bx)


def test_verdicts_duplicate_check_rows_any_red_wins():
    from compiler.frontends.landact.run import verdicts
    g = lambda c, ok: dict(check=c, ok=ok, num=1 if ok else 0, den=1)
    v = verdicts([g("C01_replay_source", True), g("C03_replay", False), g("C03_replay", True), g("C04_keys", True)], 1, 1)
    assert v["replay"] == "fail" and "C03_replay" in v["failed_checks"]
    v = verdicts([g("C01_replay_source", True), g("C03_replay", True), g("C03_replay", True), g("C04_keys", True)], 1, 1)
    assert v["replay"] == "fail"
    v = verdicts([g("C01_replay_source", True), g("C03_replay", True), g("C04_keys", False), g("C04_keys", True)], 1, 1)
    assert v["validator"] == "fail" and v["replay"] == "pass"


ARNHEM = """---
title: "Verordening vergoeding test"
language: "nl"
---

Intitul\u00e9

Verordening vergoeding test 2014

Hoofdstuk I Algemene bepalingen

## Section 1

Artikel 1 begripsomschrijvingen

In deze verordening wordt verstaan onder:

bijlage: de bij deze verordening behorende bijlage;

Hoofdstuk II Vergoedingen

## Section 2

Artikel 2 presentiegeld en reiskosten

De leden ontvangen presentiegeld volgens de bijlage.

## Section 3

Artikel 3 citeertitel

Deze verordening wordt aangehaald als de testverordening.

Bijlage behorende bij de verordening

Tabel met bedragen voor vergaderingen.

Toelichting

Artikel 1

Dit artikel geeft de begrippen.

Artikel 2

Uitgangspunt is de regeling van het rijk.
""".encode()


def test_lower_case_article_titles_chapters_annex_and_explanation():
    """Articles with lower-case titles ('Artikel 2 presentiegeld en reiskosten') are provisions; chapter lines open
    divisions; a defined term 'bijlage:' is not an annex head; the explanation keeps its own paths (FLAG-10169)."""
    b, [(tid, st)] = bundle([(rec("arn1"), ARNHEM)])
    nodes = b.rows("node")
    text = lambda n: ARNHEM[n["segments"][0][1]:n["segments"][0][2]].decode()
    provs = [n for n in nodes if n["kind"] == "provision"]
    paths = [n["ext"]["path"] for n in provs]
    assert paths == [["art:1"], ["art:2"], ["art:3"]], paths
    notes = [n["ext"]["path"] for n in nodes if n["kind"] == "note" and n["ext"].get("role") == "explanatory"]
    assert notes == [["expl", "art:1"], ["expl", "art:2"]], notes     # explained articles: notes, own paths
    assert "bijlage: de bij" in text(provs[0]) and text(provs[1]).startswith("Artikel 2 presentiegeld")
    assert not any("provision_key" in n for n in nodes)
    ann = [n for n in nodes if n["kind"] == "annex"]
    assert len(ann) == 1 and text(ann[0]).startswith("Bijlage behorende") and "Toelichting" not in text(ann[0])
    steps = {n["node_key"]: n["ext"].get("step") for n in nodes if n["kind"] == "division"}
    assert steps[provs[1]["parent_key"]] == "sect-group:2"
    par = {n["node_key"]: n["parent_key"] for n in nodes}
    assert steps[par[provs[1]["parent_key"]]] == "hoofdstuk:II"
    assert any(v == "expl" for v in steps.values())
    all_pass(b)


BRES = ("---\ntitle: DECRETO Nº 1-R\n---\n\nGOVERNO DO ESTADO\n\nDECRETO Nº 1-R, DE 1 DE JANEIRO DE 2026.\n\n"
        "O GOVERNADOR DO ESTADO, no exercício das atribuições previstas no Art. 91,\n\nDECRETA:\n\n"
        "## Art. 1º\n\nArt. 1º Ficam transformados os cargos constantes do Anexo Único.\n\n"
        "## Art. 2º\n\nArt. 2º Este Decreto entra em vigor na data de sua publicação, observado o Art. 1º.\n\n"
        "ANEXO ÚNICO\n\nCargo A | 1\n\nCargo B | 2\n").encode()
SAADD = ("# Example Regulations 2026\n\n1—Short title\n\nThese regulations may be cited as the Example Regulations.\n\n"
         "2—Commencement\n\nThese regulations come into operation on 1 July 2026.\n\n"
         "12A—Fees\n\nThe fees are set out in Schedule 1.\n").encode()


def test_unit_line_reading_from_index_meta():
    """Units whose index was built with a line reading (META.json line_shim) are split the same way: pt_md reads
    '## Art. 1º' headings over 'Art. 1º ...' bodies as one article each; en_dash reads '12A—Fees' as a section."""
    from compiler.frontends.landact import shims
    from lawlint.adapters import core as C
    orig = C.classify_line
    b0, [(_, st0)] = bundle([(rec("bres0"), BRES)])
    assert [n["ext"]["path"] for n in b0.rows("node") if n["kind"] == "provision"] == [["art:1"], ["art:2"]]
    # without the reading the engine opens nothing; marker_layout reads the numbered lines (repeat = body)
    b, [(tid, st)] = bundle([(rec("bres", line_shim="pt_md"), BRES)])
    assert C.classify_line is orig and adapter.classify_line is orig      # restored after the file
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [n["ext"]["path"] for n in provs] == [["art:1"], ["art:2"]]
    assert st["annexes"] == 1 and st["preamble"] == 1
    assert index_row("2:test", "bres", "w:2:test/bres", 4, st).get("explanation")
    all_pass(b)
    b2, [(_, st2)] = bundle([(rec("sa", line_shim="en_dash"), SAADD)])
    p2 = [n["ext"]["path"] for n in b2.rows("node") if n["kind"] == "provision"]
    assert p2 == [["art:1"], ["art:2"], ["art:12A"]], p2
    all_pass(b2)
    with pytest.raises(ValueError):
        shims.make("other", orig)


@pytest.mark.parametrize('prefix', ['', '### '])
def test_compound_artikel(prefix):
    data = (f'# Test\n\n{prefix}Artikel 2:1 Definities\n\nBody.\n\n'
            'Artikel 2:1 tweede lid (het vragen van een machtiging);\n\n'
            'Artikel 2:59 en 2:59a jo. 6:1 Algemene plaatselijke verordening\n\n'
            f'{prefix}Artikel 2:59a Verbod\n\nSlot.\n').encode()
    b, _ = bundle([(rec('compound'), data)])
    pp = [n for n in b.rows('node') if n['kind'] == 'provision']
    assert [n.get('label_raw') for n in pp] == ['Artikel 2:1', 'Artikel 2:59a']
    assert [n['ext']['path'] for n in pp] == [['art:2:1'], ['art:2:59a']]
    assert len({'/'.join(n['ext']['path']) for n in pp}) == 2
    _, x, y, *_ = pp[0]['segments'][0]
    assert b'jo. 6:1' in data[x:y]
    all_pass(b)


def test_compound_gap():
    data = b'Artikel 2:59a Verbod\n\nArtikel 2:1 tweede lid\n'
    parts = adapter.orphan_pieces(data, (0, len(data)))
    assert [p[3][1] for p in parts if p[0] == 'art'] == ['2:59a']
    assert adapter.gap_path(data, (0, len(data)), 1)[0] == ['art:2:59a']


CVDR_EXPL = """---
title: "Regeling test"
language: "nl"
---

Regeling test 2021

## Section 1:

Artikel 1: begripsbepalingen

In deze regeling wordt verstaan onder college: het college van burgemeester en wethouders.

## Section 2:

Artikel 2: inwerkingtreding

Deze regeling treedt in werking op de dag na bekendmaking.

Aldus vastgesteld in de vergadering van 7 december 2021.

Toelichting

Algemeen

De regeling vult de wet aan.

Artikelsgewijs

Artikel 1: begripsbepalingen

Dit artikel spreekt voor zich.

Artikel 2: inwerkingtreding

De regeling treedt direct in werking.
"""


def test_explanation_head_inside_a_marked_chunk_ends_the_body():
    """A 'Toelichting' line inside the last body chunk ends the body: the commentary's 'Artikel 1', 'Artikel 2' are
    explanation under one explanatory division (paths 'expl/...'), not body provisions of the last section."""
    b, [(tid, st)] = bundle([(rec("cvdrx"), CVDR_EXPL.encode())])
    nodes = b.rows("node")
    text = lambda n: CVDR_EXPL.encode()[n["segments"][0][1]:n["segments"][0][2]].decode()
    provs = [n for n in nodes if n["kind"] == "provision"]
    body = [n for n in provs if n["ext"]["path"][0] != "expl"]
    assert [n["ext"]["path"] for n in body] == [["art:1"], ["art:2"]], [n["ext"]["path"] for n in provs]
    assert "Toelichting" not in text(body[1]) and "Dit artikel" not in text(body[1])
    assert not [n for n in provs if n["ext"]["path"][0] == "expl"]
    notes = [n for n in nodes if n["kind"] == "note" and n["ext"].get("role") == "explanatory"]
    ex = [n["ext"]["path"] for n in notes]
    assert ["expl", "art:1"] in ex and ["expl", "art:2"] in ex
    div = [n for n in nodes if n["kind"] == "division" and n["ext"].get("step") == "expl"]
    assert len(div) == 1 and div[0]["ext"]["role"] == "explanatory"
    under = {n["node_key"] for n in nodes if n["parent_key"] == div[0]["node_key"]}
    assert all(n["node_key"] in under for n in notes)
    assert st["explanatory_notes"] == len(notes) and index_row("2:t", "c", "w", st["provisions"] + len(notes),
                                                                  st).get("explanation")
    heads = [text(n) for n in nodes if n["kind"] == "heading" and n["parent_key"] == div[0]["node_key"]]
    assert heads == ["Toelichting"]
    assert not any(n.get("ext", {}).get("identity_pending") for n in provs)
    all_pass(b)


PL_ISSUE = """---
title: "Uchwała nr 1 Rady Gminy Test"
language: "pl"
---

                                UCHWAŁA NR I/1/09 RADY GMINY TEST
                                    z dnia 1 lipca 2009 r.

    Na podstawie art. 18 ustawy o samorządzie gminnym uchwala się, co następuje:

## § 1.

Przyjmuje się program opieki nad zwierzętami.

## § 2.

Uchwała wchodzi w życie po upływie 14 dni od dnia ogłoszenia.

                                      UZASADNIENIE

        Aktem prawnym regulującym postępowanie ze zwierzętami jest ustawa o ochronie zwierząt.

## § 1.

Paragraf pierwszy wprowadza program.

                               UCHWAŁA NR II/2/09 RADY GMINY TEST
                                    z dnia 2 lipca 2009 r.

    Na podstawie art. 18 ustawy o samorządzie gminnym uchwala się, co następuje:

## § 1.

Ustala się nazwę ulicy Klonowa.

## § 2.

Uchwała wchodzi w życie po upływie 14 dni od dnia ogłoszenia.
"""


def test_explanation_ends_at_the_next_instrument_of_a_journal_issue():
    """In a printed journal issue an 'UZASADNIENIE' explains one resolution; the next 'UCHWAŁA NR ...' head ends
    it: the explained paragraph is a note, the next resolution's paragraphs are provisions again."""
    data = PL_ISSUE.encode()
    b, [(tid, st)] = bundle([(rec("plissue"), data)])
    nodes = b.rows("node")
    text = lambda n: data[n["segments"][0][1]:n["segments"][0][2]].decode()
    provs = [n for n in nodes if n["kind"] == "provision"]
    notes = [n for n in nodes if n["kind"] == "note" and n["ext"].get("role") == "explanatory"]
    assert len(provs) == 4, [(n["ext"]["path"], text(n)[:30]) for n in provs]
    assert any("Klonowa" in text(n) for n in provs)
    assert any("Paragraf pierwszy" in text(n) for n in notes) and not any("Klonowa" in text(n) for n in notes)
    assert not any("UCHWAŁA NR II" in text(n) for n in notes)
    assert st["explanatory_notes"] == len(notes)
    all_pass(b)


def test_text_names_its_normalisation_and_file_itself_has_none():
    """A text that differs from the received file (CR LF, decomposed letters) says which steps made it, so
    offsets are read in the text and never in the file; a file used as received carries no such note."""
    base = lambda i: KEYLIST + f"\n{i}\n".encode()   # distinct texts, so no text row is shared
    crlf = base(1).replace(b"\n", b"\r\n")
    nfd = base(2).replace("arrêté".encode(), "arre\u0302te\u0301".encode())
    both = base(3).replace("arrêté".encode(), "arre\u0302te\u0301".encode()).replace(b"\n", b"\r\n")
    b, _ = bundle([(rec("plain"), KEYLIST), (rec("crlf"), crlf), (rec("nfd"), nfd), (rec("both"), both)])
    by = {t["source_sha256"]: t for t in b.rows("text")}
    note = lambda d: (by[adapter.sha(d)].get("ext") or {}).get("normalised")
    assert note(KEYLIST) is None and by[adapter.sha(KEYLIST)]["text_sha256"] == adapter.sha(KEYLIST)
    assert note(crlf) == ["crlf_to_lf"] and note(nfd) == ["nfc"]
    assert note(both) == ["crlf_to_lf", "nfc"]
    for t in b.rows("text"):
        assert t["method"] == "as_received" and (t["text_sha256"] == t["source_sha256"]) == ("ext" not in t)
    all_pass(b)


def test_retrieval_time_from_the_unit_record_or_withheld(tmp_path):
    """Table 31: a file held from neither a commit nor a release carries the unit's recorded crawl time
    (corpus.json, a UTC instant), which also keys the acquisition; a day alone or no record gives none."""
    import json as _j
    from compiler.frontends.landact import provenance
    for name, doc, want in (("a", {"crawl": {"started": "2026-12-13T23:40:04Z", "updated": "2026-12-14T02:00:00Z"}},
                             ("2026-12-14T02:00:00Z", "corpus.json crawl.updated")),
                            ("b", {"crawl": {"started": "2026-12-13T23:40:04Z"}},
                             ("2026-12-13T23:40:04Z", "corpus.json crawl.started")),
                            ("c", {"checked_on": "2026-12-13"}, (None, None)),
                            ("d", {"crawl": {"updated": "2026-13-40T99:00:00Z"}}, (None, None))):
        (tmp_path / name).mkdir()
        (tmp_path / name / "corpus.json").write_text(_j.dumps(doc))
        assert provenance.crawl_time(str(tmp_path / name)) == want
    assert provenance.crawl_time(str(tmp_path / "absent")) == (None, None)
    t = "2026-12-14T02:00:00Z"
    b, _ = bundle([(rec("x", retrieved_at=t, retrieved_at_basis="corpus.json crawl.updated"), KEYLIST),
                   (rec("y", path="y.md", retrieved_at=None), KEYLIST),
                   (rec("z", path="z.md", commit="abc", retrieved_at=t), KEYLIST)])
    acq = {a["path"]: a for a in b.rows("acquisition")}
    assert acq["x.md"]["retrieved_at"] == t and acq["x.md"]["ext"]["retrieved_at_basis"] == "corpus.json crawl.updated"
    assert "retrieved_at" not in acq["y.md"] and "retrieved_at" not in acq["z.md"]
    b2, _ = bundle([(rec("x", retrieved_at="2026-12-15T00:00:00Z"), KEYLIST)])
    assert b2.rows("acquisition")[0]["acquisition_id"] != acq["x.md"]["acquisition_id"]
    res, _ = checks.run_all(b)                        # the row without any revision or time is named, never passed
    c01 = [r for r in res if r["check"] == "C01_acquisition"][0]
    assert not c01["ok"] and [x[0] for x in c01["examples"]] == [acq["y.md"]["acquisition_id"]]


IE = ("---\ntitle: European Communities (Test) Regulations, 2000\n---\n\n"
      "Arrangement of Regulations\n\n## 1.\n\nCitation.\n\n## 2.\n\nInterpretation.\n\n## 3.\n\nSchedule.\n\n"
      "S.I. No. 7 of 2000.\n\nEUROPEAN COMMUNITIES (TEST) REGULATIONS, 2000\n\nI, the Minister, make these regulations.\n\n"
      "PART I\n\nPreliminary\n\nCitation.\n\n## 1.\n\n1. These Regulations may be cited as the Test Regulations.\n\n"
      "Interpretation.\n\n## 2.\n\n2. In these Regulations a word has its meaning and section 58 is amended:\n\n"
      "\u201c58. The Minister may act.\u201d\n\nPART II\n\nRules\n\nApplication.\n\n## 3.\n\n"
      "3. The Schedule applies.\n\nSCHEDULE\n\n1. Form of notice.\n\n2. Form of reply.\n").encode()

PT_CAP = ("# Regulamento n.º 570/2019\n\n## Artigo 1.º\n\nObjeto\n\nO presente regulamento define as regras.\n\n"
          "## Artigo 2.º\n\nFiscal Único\n\nO fiscal único é nomeado pela assembleia.\n").encode()
BR_TXT = ("# Lei n.º 4595\n\nArt. 1º Fica criado o conselho.\n\nParágrafo único. O conselho reúne.\n\n"
          "Art. 2º O Anexo desta lei vale.\n\nPublicada no diário.\n\nEm vigor.\n").encode()


def _text(A, n):
    return b"".join(A[g[1]:g[2]] for g in n["segments"]).decode()


def test_ie_contents_list_and_numbered_body():
    b, [(tid, st)] = bundle([(rec("si2000-7", unit="ie-statutory-instruments"), IE)])
    nodes = b.rows("node")
    notes = [n for n in nodes if n["kind"] == "note" and n.get("ext", {}).get("role") == "contents"]
    assert len(notes) == 1 and IE[notes[0]["segments"][0][1]:].startswith(b"Arrangement of Regulations")
    provs = [n for n in nodes if n["kind"] == "provision"]
    assert st["provisions"] == 3 and [p["ext"]["path"] for p in provs] == [["reg:1"], ["reg:2"], ["reg:3"]]
    assert "\u201c58. The Minister" in _text(IE, provs[1])            # a quoted number is not a provision
    caps = {n["parent_key"]: IE[n["segments"][0][1]:n["segments"][0][2]].decode()
            for n in nodes if n["kind"] == "heading" and n.get("ext", {}).get("role") == "caption"}
    assert [caps.get(p["node_key"]) for p in provs] == ["Citation.", "Interpretation.", "Application."]
    assert st["annexes"] == 1 if "annexes" in st else True
    ann = [n for n in nodes if n["kind"] == "annex"]
    assert len(ann) == 1 and b"2. Form of reply." in IE[ann[0]["segments"][0][1]:ann[0]["segments"][0][2]]
    pre = [n for n in nodes if n["kind"] == "preamble"]
    assert len(pre) == 1 and IE[pre[0]["segments"][0][1]:].startswith(b"S.I. No. 7 of 2000.")
    divs = [n["ext"]["step"] for n in nodes if n["kind"] == "division"]
    assert divs == ["part:i", "part:ii"]
    all_pass(b)


def test_ie_plain_numbered_body_without_marks():
    t = IE.replace(b"## 1.\n\n1. These", b"1. These").replace(b"## 2.\n\n2. In", b"2. In").replace(
        b"## 3.\n\n3. The", b"3. The")
    b, [(tid, st)] = bundle([(rec("si2000-7b", unit="ie-statutory-instruments"), t)])
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert st["provisions"] == 3 and [p["ext"]["path"] for p in provs] == [["reg:1"], ["reg:2"], ["reg:3"]]
    all_pass(b)


def test_caption_line_after_label_is_the_heading():
    b, [(tid, st)] = bundle([(rec("reg570", unit="pt-local-dre"), PT_CAP)])
    nodes = b.rows("node")
    provs = [n for n in nodes if n["kind"] == "provision"]
    caps = [PT_CAP[n["segments"][0][1]:n["segments"][0][2]].decode() for n in nodes
            if n["kind"] == "heading" and n.get("ext", {}).get("role") == "caption"]
    assert len(provs) == 2 and caps == ["Objeto", "Fiscal Único"]
    for p in provs:                                   # the caption bytes are the heading's, not the provision's
        assert "Fiscal" not in _text(PT_CAP, p) and {g[3] for g in p["segments"]} <= {"lead_in", "closing"}
    all_pass(b)


def test_label_line_with_body_text_has_no_caption():
    b, [(tid, st)] = bundle([(rec("l4595", unit="br-es"), BR_TXT)])
    caps = [n for n in b.rows("node") if n["kind"] == "heading" and n.get("ext", {}).get("role") == "caption"]
    assert caps == []
    all_pass(b)


IE_NC = ("---\ntitle: \"S.I. No. 138/2019 - Test (Amendment) Regulations 2019\"\njurisdiction: \"IE\"\n"
         "official_url: \"https://www.irishstatutebook.ie/eli/2019/si/138/made/en/print\"\n---\n\n"
         "S.I. No. 138 of 2019\n\nTEST (AMENDMENT) REGULATIONS 2019\n\n"
         "I, the Minister, in exercise of the powers conferred on me, hereby make the following regulations:\n\n"
         "Citation\n\n## 1.\n\n1. (1) These Regulations may be cited as the Test Regulations 2019.\n\n"
         "2 Commencement.\n\n## 2.\n\n2. These Regulations come into operation on 1 May 2019.\n\n"
         "## 3.\n\n3. In these Regulations a word has its meaning.\n").encode()


def test_ie_marks_without_contents_list():
    b, [(tid, st)] = bundle([(rec("si2019-138", unit="ie-statutory-instruments"), IE_NC)])
    nodes = b.rows("node")
    provs = [n for n in nodes if n["kind"] == "provision"]
    assert st["provisions"] == 3 and [p["ext"]["path"] for p in provs] == [["reg:1"], ["reg:2"], ["reg:3"]]
    assert "1 May 2019" in _text(IE_NC, provs[1]) and "Commencement" not in _text(IE_NC, provs[0])
    caps = {n["parent_key"]: IE_NC[n["segments"][0][1]:n["segments"][0][2]].decode()
            for n in nodes if n["kind"] == "heading" and n.get("ext", {}).get("role") == "caption"}
    assert [caps.get(p["node_key"]) for p in provs] == ["Citation", "2 Commencement.", None]
    pre = [n for n in nodes if n["kind"] == "preamble"]
    assert len(pre) == 1 and _text(IE_NC, pre[0]).lstrip().startswith("S.I. No. 138 of 2019")
    assert not [n for n in nodes if n.get("ext", {}).get("role") == "contents"]
    all_pass(b)


def test_marks_without_contents_list_outside_ireland_stay_whole():
    t = IE_NC.replace(b'jurisdiction: "IE"\n', b"").replace(b"irishstatutebook.ie", b"example.org").decode()
    lines = t.split("\n")
    fm, body0 = adapter.read_frontmatter(lines)
    assert adapter.ie_layout(lines, body0, fm) is None          # the Irish layout is read only in Irish files
    assert adapter.ie_layout(IE_NC.decode().split("\n"), body0, adapter.read_frontmatter(IE_NC.decode().split("\n"))[0])
    one = IE_NC.replace(b"## 2.\n\n2. These", b"2. These").replace(b"## 3.\n\n3. In", b"3. In").decode().split("\n")
    assert adapter.ie_layout(one, body0, adapter.read_frontmatter(one)[0]) is None   # one marker is no layout


def test_ie_end_of_quoted_amendment_is_no_caption():
    t = IE_NC.replace(b"2 Commencement.\n\n## 2.", "Second Friday in each month at 11 a.m.\u201d.\n\n## 2.".encode())
    b, [(tid, st)] = bundle([(rec("si2019-138q", unit="ie-statutory-instruments"), t)])
    nodes = b.rows("node")
    caps = [n for n in nodes if n["kind"] == "heading" and n.get("ext", {}).get("role") == "caption"]
    assert st["provisions"] == 3 and len(caps) == 1
    all_pass(b)


def test_unmarked_article_keeps_its_printed_label():
    """An article line the splitter did not mark ('Artikel 6 onvrijwillig ontslag', 'Artikel 27 Beëindiging ...')
    is a provision labelled as printed: label_raw 'Artikel 27', label_source 'text', never 'counted' (FLAG-10192)."""
    for name, src in (("cvdr2", SECTIONS), ("arn1", ARNHEM)):
        b, [(tid, st)] = bundle([(rec(name), src)])
        provs = [n for n in b.rows("node") if n["kind"] == "provision"]
        un = [n for n in provs if n["ext"].get("boundary") == "unmarked" and n["ext"]["path"][-1].startswith("art:")]
        assert un, name
        for n in un:
            num = n["ext"]["path"][-1][4:]
            assert n.get("label_raw") == "Artikel " + num and n.get("label_source") == "text", (name, n)
    from compiler.frontends.landact.adapter import article_label, article_line
    line = "Artikel 6 onvrijwillig ontslag"
    assert article_label(line + "\n\nDe tekst.", article_line(line)) == "Artikel 6"
    assert article_label("**Artikel 6.** Titel", article_line("**Artikel 6.** Titel")) == "Artikel 6"
    assert article_label("Hoofdstuk 2 Titel", article_line("Hoofdstuk 2 Titel")) is None


def test_long_unmarked_article_title_keeps_its_printed_label():
    """An article whose title is longer than the boundary rule takes stays one text piece, but its path and
    printed label come from its opening line (FLAG-10192); a later article line inside the piece gives no label."""
    from compiler.frontends.landact import adapter
    t = "Artikel 2 " + "Aanwijzing van wegen " * 8 + "\n\nDe tekst.\n"
    data = t.encode()
    assert adapter.gap_path(data, (0, len(data)), 1) == (["art:2"], "Artikel 2")
    data = ("Inleidende tekst.\n\n" + t).encode()
    assert adapter.gap_path(data, (0, len(data)), 1) == (["art:2"], None)


def test_capitalised_word_after_the_number_opens_the_title():
    """'Artikel 2 Ter beschikking gestelde auto' is article 2 titled 'Ter beschikking ...', not article 2ter;
    'Artikel 3 bis' and 'Artikel 10ter' keep their suffix (FLAG-10192 sample, gen2 s00: 33 provisions)."""
    from compiler.frontends.landact.adapter import article_line, article_label
    line = "Artikel 2 Ter beschikking gestelde auto burgemeester en wethouders"
    c = article_line(line)
    assert c[:2] == ("art", "2") and c[2].strip().startswith("Ter beschikking")
    assert article_label(line, c) == "Artikel 2"
    assert article_line("Artikel 3 bis")[1] == "3bis"
    assert article_line("Artikel 10ter")[1] == "10ter"
    assert article_line("Article 5 bis Titre")[1] == "5bis"
    assert article_line("Artículo 4 Bis Objeto del reglamento")[1] == "4bis"
    assert article_line("Artikel 4 Ter")[1] == "4ter"


def test_compound_in_enumeration_is_a_citation():
    # FLAG-10229: an Awb article listed as item b. of Artikel 8 stays inside Artikel 8.
    data = ('# Test\n\nArtikel 8 Uitoefening van bevoegdheden\n\n1. De volgende bevoegdheden:\n\na.\n\n'
            'Artikel 2:1 tweede lid (het vragen van een machtiging);\n\nb.\n\n'
            'Artikel 6:6, gelegenheid bieden om verzuim te herstellen.\n\nc.\n\n'
            'Artikel 6:17, voor zover het de verzending van stukken betreft;\n\n'
            'Artikel 9 Slot\n\nSlot.\n').encode()
    b, _ = bundle([(rec('enum'), data)])
    pp = [n for n in b.rows('node') if n['kind'] == 'provision']
    assert [n['ext']['path'] for n in pp] == [['art:8'], ['art:9']], [n['ext']['path'] for n in pp]
    _, x, y, *_ = pp[0]['segments'][0]
    assert b'Artikel 6:6, gelegenheid' in data[x:y] and b'Artikel 6:17' in data[x:y]
    all_pass(b)


def test_compound_heading_after_body_text_still_opens():
    data = b'# Test\n\nArtikel 6:5 Eerste\n\nTekst.\n\nArtikel 6:6, Tweede\n\nTekst.\n'
    b, _ = bundle([(rec('enum2'), data)])
    pp = [n['ext']['path'] for n in b.rows('node') if n['kind'] == 'provision']
    assert pp == [['art:6:5'], ['art:6:6']], pp


IE_EN = ("---\ntitle: \"S.I. No. 9/2026 - Test Regulations 2026\"\njurisdiction: \"IE\"\n---\n\n"
         "Notice of the making of this Statutory Instrument was published.\n\nCONTENTS\n\nPART 1\n\nGENERAL\n\n"
         "SCHEDULE 1\n\nFORM\n\nSCHEDULE 2\n\nNOTICE\n\n"
         "I, the Minister, in exercise of the powers conferred on me by section 2 of the Act, make the "
         "following regulations:\n\nPART 1\n\nGENERAL\n\nCitation\n\n## 1.\n\n1. These Regulations may be cited "
         "as the Test Regulations 2026.\n\nCommencement\n\n## 2.\n\n2. These Regulations come into operation on "
         "1 May 2026.\n\nFees\n\n## 3.\n\n3. The fee is set out in Schedule 1.\n\nSCHEDULE 1\n\nForm text.\n\n"
         "SCHEDULE 2\n\nNotice text.\n").encode()


def test_ie_contents_schedules_do_not_end_the_body():
    # FLAG-10228: the schedules named in the contents list stand before the enabling words, not in the body.
    b, [(tid, st)] = bundle([(rec("si2026-9", unit="ie-statutory-instruments"), IE_EN)])
    provs = [n["ext"]["path"] for n in b.rows("node") if n["kind"] == "provision"]
    assert provs == [["reg:1"], ["reg:2"], ["reg:3"]], provs
    ann = [n for n in b.rows("node") if n["kind"] == "annex"]
    assert [IE_EN[n["segments"][0][1]:n["segments"][0][2]].strip() for n in ann] == [
        b"SCHEDULE 1\n\nForm text.", b"SCHEDULE 2\n\nNotice text."]
    all_pass(b)


def test_ie_contents_list_without_si_line_opens_at_enabling_words():
    t = IE_EN.decode().replace("Notice of the making of this Statutory Instrument was published.\n\n", "")
    t = t.replace("CONTENTS", "ARRANGEMENT OF REGULATIONS").replace("## 1.\n\n", "").replace(
        "## 2.\n\n", "").replace("## 3.\n\n", "").encode()
    b, [(tid, st)] = bundle([(rec("si2026-9b", unit="ie-statutory-instruments"), t)])
    provs = [n["ext"]["path"] for n in b.rows("node") if n["kind"] == "provision"]
    assert provs == [["reg:1"], ["reg:2"], ["reg:3"]], provs
    pre = [n for n in b.rows("node") if n.get("ext", {}).get("path") == ["pre"]]
    assert t[pre[0]["segments"][0][1]:].startswith(b"I, the Minister, in exercise")
    all_pass(b)


def test_enabling_words_fallback_needs_irish_front_matter():
    t = IE_EN.decode().replace('jurisdiction: "IE"\n', "").replace("Notice of the making of this Statutory "
        "Instrument was published.\n\n", "").replace("CONTENTS", "ARRANGEMENT OF REGULATIONS").split("\n")
    assert adapter.ie_layout(t, 4, adapter.read_frontmatter(t)[0]) is None


PL_WRAP = ("# Uchwała Nr X/1/2020 Rady Gminy Lubenia\n\nRada Gminy uchwala, co następuje:\n\n"
           "## § 1.\n\nCaption Test\n\nUstala się zasady opisane w niniejszej uchwale dla gminy.\n\n"
           "## § 2.\n\nO każdym wniesieniu skargi wójt informuje niezwłocznie Radę Gminy\n"
           "Lubenia na najbliższej sesji po dniu jej wniesienia.\n"
           "Informacja zawiera opis sprawy.\n\n"
           "## § 3.\n\nWykonanie uchwały powierza się Wójtowi Gminy\n"
           "w terminie trzydziestu dni.\n\n"
           "## § 4.\n\nUchwała    wchodzi    w    życie    z    dniem    ogłoszenia.\n\nKoniec.\n").encode()


def test_wrapped_first_line_is_no_caption():
    """A long first body line wrapped onto the next line, a line continued in lower case and a justified line are
    body text; a short line followed by a blank line stays the caption."""
    b, [(tid, st)] = bundle([(rec("u2020-1", unit="pl-lubenia"), PL_WRAP)])
    nodes = b.rows("node")
    caps = [PL_WRAP[n["segments"][0][1]:n["segments"][0][2]].decode() for n in nodes
            if n["kind"] == "heading" and n.get("ext", {}).get("role") == "caption"]
    assert caps == ["Caption Test"]
    assert st["provisions"] == 4
    assert adapter.wrapped_line("O każdym wniesieniu skargi wójt informuje niezwłocznie Radę Gminy",
                                "Lubenia na najbliższej sesji", True)
    assert not adapter.wrapped_line("Interpretation", "In these Regulations—", False)
    all_pass(b)


HASH_ROWS = """---
title: "Testregeling"
language: "nl"
---

# Hoofdstuk 1 Algemeen

## Artikel 1 Citeertitel

Deze regeling heet de Testregeling.

# | Delete whichever is inapplicable. | 刪去不適用者。 |
# | Delete whichever is inapplicable. | 刪去不適用者。 |

## Artikel 2 Formulieren

De formulieren staan in de bijlage.

#  2002-   12 .  3

#  ,,  -  1

# Hoofdstuk 2 Slot

## Artikel 3 Inwerkingtreding

Deze regeling treedt in werking op 1 juli.
"""


def test_hash_table_rows_and_figure_lines_are_not_headings():
    """'# | ... |' table rows and '#' lines with no word (OCR figure debris) open no division; sibling spans
    never overlap."""
    data = HASH_ROWS.encode()
    b, [(tid, st)] = bundle([(rec("hk"), data)])
    nodes = b.rows("node")
    sp = lambda n: (n["segments"][0][1], n["segments"][-1][2])
    divs = [data[sp(n)[0]:sp(n)[1]].decode().splitlines()[0] for n in nodes
            if n["kind"] == "division" and n.get("segments")]
    assert not [d for d in divs if d.startswith("# |") or "2002" in d or ",," in d], divs
    kids = {}
    for n in nodes:
        if n.get("segments"):
            kids.setdefault(n["parent_key"], []).append(sp(n))
    for ss in kids.values():
        ss.sort()
        assert all(y[0] >= x[1] for x, y in zip(ss, ss[1:])), ss
    provs = [n for n in nodes if n["kind"] == "provision"]
    assert len(provs) == 3, [n["ext"]["path"] for n in provs]
    all_pass(b)


AU_PRINT = ("---\ntitle: \"Sample Amendment Act 2022\"\nunit: \"C2022A00099\"\n---\n"
            "Sample Amendment Act 2022\n\nNo. 99, 2022\n\n\nAn Act to amend the law, and for related purposes\n\n"
            "Contents\n                1        Short title ............................................ 1\n"
            "                2        Commencement ........................................... 2\n"
            "                3        Schedules .............................................. 3\n"
            "Schedule 1—Amendments                                                        4\n"
            "    Sample Act 1991                                                          4\n\n"
            "Sample Amendment Act 2022\n\nNo. 99, 2022\n\nAn Act to amend the law, and for related purposes\n\n"
            "[Assented to 1 April 2022]\n\nThe Parliament of Australia enacts:\n\n"
            "1 Short title\n\n               This Act is the Sample Amendment Act 2022.\n\n"
            "2 Commencement\n\n               This Act commences on the day after Royal Assent.\n\n"
            "3 Schedules\n\n               Legislation that is specified in a Schedule to this Act is amended\n"
            "               as set out in the applicable items in the Schedule.\n\n"
            "Schedule 1—Amendments\n\nSample Act 1991\n\n"
            "1 Subsection 4(1)\n\n               Omit \"day\", substitute \"date\".\n\n"
            "2 Section 7\n\n               Repeal the section.\n").encode()

BC_PRINT = ("BILL 7 — 2011\nSAMPLE REPORTING ACT\nContents\n1\nMinister to publish report\n2\nLegal proceedings\n"
            "3\nPower to make regulations\n4\nCommencement\n"
            "HER MAJESTY, by and with the advice and consent of the Legislative Assembly of the Province of "
            "British Columbia, enacts as follows:\n"
            "Minister to publish report\n\t1\t(1)\tOn or before June 30 in each year, the minister must publish a report.\n"
            "\t(2)\tThe report must cover the year.\n"
            "Legal proceedings\n\t2\tNo legal proceeding lies against the government.\n"
            "Power to make regulations\n\t3\tThe Lieutenant Governor in Council may make regulations.\n"
            "Commencement\n\t4\tThis Act comes into force on Royal Assent.\n").encode()

_DE_TITLES = ["Name", "Aufgaben", "Mitglieder", "Pflichten", "Inkrafttreten"]
DE_TOC = ("---\ntitle: \"Mustersatzung\"\nunit: \"Muster\"\n---\n\nSatzung der Gemeinde Muster\n\nInhaltsverzeichnis\n\n"
          + "".join("## § %d\n\n%s ............................................ %d\n\n" % (i + 1, t, i + 2)
                    for i, t in enumerate(_DE_TITLES))
          + "Satzung der Gemeinde Muster\n\nAufgrund von § 4 der Gemeindeordnung hat der Gemeinderat folgende "
            "Satzung beschlossen:\n\n"
          + "## § 1\n\nName\n(1) Die Feuerwehr ist eine Einrichtung der Gemeinde.\n\n"
            "## § 2\n\nAufgaben\n(1) Die Feuerwehr hilft nach Maßgabe des\n\n## § 3\n\nFwG bei Notständen.\n\n"
            "## § 3\n\nMitglieder\n(1) Mitglied ist, wer aufgenommen wird.\n\n"
            "## § 4\n\nPflichten\n(1) Die Mitglieder nehmen am Dienst teil.\n\n"
            "## § 5\n\nInkrafttreten\nDiese Satzung tritt am Tag nach der Bekanntmachung in Kraft.\n").encode()


def _provs_and_contents(b, data):
    nodes = list(b.rows("node"))
    provs = [n["ext"]["path"] for n in nodes if n["kind"] == "provision"]
    cont = [n for n in nodes if n["kind"] == "note" and n.get("ext", {}).get("role") == "contents"]
    return provs, cont


def test_print_contents_list_counted_once_au():
    # B1.4: a printed contents list with an enacting line counts each section once, from the body.
    b, [(tid, st)] = bundle([(rec("C2022A00099", unit="australia-law"), AU_PRINT)])
    provs, cont = _provs_and_contents(b, AU_PRINT)
    assert st["provisions"] == 3, (st["provisions"], provs)
    assert len(cont) == 1
    s = cont[0]["segments"][0]
    assert AU_PRINT[s[1]:s[2]].lstrip().startswith(b"Contents")
    all_pass(b)


def test_print_contents_tab_numbered_sections_bc():
    b, [(tid, st)] = bundle([(rec("sbc-2011-c-99-en", unit="canada-british-columbia-annual-2011-law",
                                  path="sbc-2011-c-99-en.txt"), BC_PRINT)])
    provs, cont = _provs_and_contents(b, BC_PRINT)
    assert st["provisions"] == 4, (st["provisions"], provs)
    assert st["captions"] == 4, st
    assert len(cont) == 1
    all_pass(b)


def test_markdown_contents_restart_and_wrapped_reference_de():
    # B1.4 (Malsch): the '## § n' contents list is a note, and '## § 3' wrapped from 'nach Maßgabe des' is text.
    b, [(tid, st)] = bundle([(rec("law-2023-muster", unit="de-muster-city-law"), DE_TOC)])
    provs, cont = _provs_and_contents(b, DE_TOC)
    assert st["provisions"] == 5, (st["provisions"], provs)
    assert len(cont) == 1
    all_pass(b)


def _two_column_print():
    left = ["§ %d. Rada Gminy ustala zasady wynagradzania pracownikow urzedu" % i for i in range(1, 21)]
    right = ["2. Wojt Gminy przedstawia informacje o wykonaniu zadania nr %d" % i for i in range(1, 21)]
    rows = []
    for a, b_ in zip(left, right):
        rows.append(a + "      " + b_)
        rows.append("prowadzonych przez jednostki organizacyjne gminy     zgodnie z ustawa o samorzadzie gminnym")
    return ("UCHWAŁA NR 1/2025 RADY GMINY\n\n" + "\n".join(rows) + "\n").encode()


def test_two_column_print_marked_partial_pl():
    # B1.7 #5 (Solina): side-by-side print columns interleave provisions; the tree holds spans as parse_partial.
    data = _two_column_print()
    b, [(tid, st)] = bundle([(rec("2025-706", unit="pl-test-gmina-law", path="2025-706.md"), data)])
    assert st["print_columns"] is True
    nodes = list(b.rows("node"))
    assert nodes and all(n["quality"] == "parse_partial" for n in nodes), {n["quality"] for n in nodes}
    all_pass(b)


def test_single_column_unchanged_pl():
    rows = ["§ %d. Rada Gminy ustala zasady wynagradzania pracownikow urzedu gminy." % i for i in range(1, 41)]
    data = ("UCHWAŁA NR 2/2025 RADY GMINY\n\n" + "\n".join(rows) + "\n").encode()
    b, [(tid, st)] = bundle([(rec("2025-707", unit="pl-test-gmina-law", path="2025-707.md"), data)])
    assert st["print_columns"] is False
    assert all(n["quality"] == "ok" for n in b.rows("node"))
    assert adapter.column_lines(["a" * 10 + " " * 8 + "b"]) == (0, 1)


def _one_line_act_pe():
    line = ("# EMENDA CONSTITUCIONAL Nº 6, DE 28 DE DEZEMBRO DE 1995. Altera o artigo 114 da Constituição do "
            "Estado. A MESA DIRETORA DA ASSEMBLÉIA LEGISLATIVA DO ESTADO DE PERNAMBUCO, nos termos do artigo 17 "
            "da Constituição Estadual, promulga a seguinte Emenda Constitucional: Art. 1º O artigo 114 da "
            "Constituição do Estado passa a vigorar com a seguinte redação: “Art. 114. O Estado aplicará, "
            "anualmente, na manutenção e desenvolvimento do ensino, a parcela da receita prevista em lei. "
            "Parágrafo único. A lei disporá sobre a forma de aplicação.” Art. 2º - Esta Emenda entra em vigor "
            "na data de sua publicação. Art. 3º - Revogam-se as disposições em contrário. Assembléia "
            "Legislativa do Estado de Pernambuco, 28 de dezembro de 1995. JOÃO DA SILVA Presidente")
    fm = '---\ntitle: "EMENDA CONSTITUCIONAL Nº 6"\nlanguage: "pt"\nunit: "BR-PE"\n---\n'
    return (fm + line + "\n").encode()


def _prov_paths(b):
    return [(n.get("ext") or {}).get("path") for n in b.rows("node") if n["kind"] == "provision"]


def test_act_inside_title_line_br_pe():
    # FLAG-10238: the whole act printed in its '# ' title line is read as title, preamble, articles and
    # signing lines; the quoted article inside article 1 stays in article 1.
    data = _one_line_act_pe()
    b, [(tid, st)] = bundle([(rec("emenda-constitucional/1995/6", unit="brazil-pernambuco-law"), data)])
    assert st["provisions"] == 3 and st["preamble"] == 1, st
    assert _prov_paths(b) == [["art:1"], ["art:2"], ["art:3"]]
    a1 = [n for n in b.rows("node") if n["kind"] == "provision"][0]
    text = data[a1["segments"][0][1]:a1["segments"][-1][2]].decode()
    assert "Art. 114." in text and "Parágrafo único" in text
    assert any(n["kind"] == "furniture" for n in b.rows("node"))
    all_pass(b)


def test_short_title_only_line_unchanged_br_pe():
    data = ('---\ntitle: "LEI Nº 14.504"\n---\n# LEI Nº 14.504, DE 1º DE DEZEMBRO DE 2011. '
            'OBSERVAÇÃO: republicada como Lei Complementar nº 196.\n').encode()
    b, [(tid, st)] = bundle([(rec("lei-ordinaria/0000/14504", unit="brazil-pernambuco-law"), data)])
    assert st["provisions"] == 0 and not st["preamble"]
    assert adapter.inline_body("# short title") is None
    all_pass(b)


def _br_dl(body):
    return ("# Decreto-Lei nº 3.932, de 12/12/1941\n\nDECRETO-LEI N. 3.932 – DE 12 DE DEZEMBRO DE 1941\n\n"
            "O Presidente da República, usando da atribuição que lhe confere o art. 180 da Constituição,\n\n"
            "decreta:\n\n" + body + "\nRio de Janeiro, 12 de dezembro de 1941.\n\nGETULIO VARGAS.\n").encode()


def test_ordinal_articles_split_br_decreto_lei():
    # verify3 da70105 B1.3 #14/#15: plain 'Art. 1º A venda ...' lines (U+00BA after the number), which the
    # shared engine reads as no article, are three articles; each keeps its printed label.
    long = " de títulos da Dívida Pública Federal realizada pelos estabelecimentos bancários" * 2
    data = _br_dl("Art. 1º A venda à vista" + long + ".\n\nArt. 2º Aos estabelecimentos bancários que vendem"
                  + long + ".\n\nArt. 3º Este decreto-lei entra em vigor na data de sua publicação; "
                  "revogam-se as disposições em contrário.\n")
    b, [(tid, st)] = bundle([(rec("decreto-lei/1941/12/decreto-lei-3932-de-1941", unit="2:br-originais"), data)])
    assert st["provisions"] == 3 and st["preamble"] == 1 and not st.get("whole_text"), st
    assert _prov_paths(b) == [["art:1"], ["art:2"], ["art:3"]]
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [n.get("label_raw") for n in provs] == ["Art. 1º", "Art. 2º", "Art. 3º"]
    for n, w in zip(provs, ("Art. 1º A venda", "Art. 2º Aos", "Art. 3º Este")):
        assert data[n["segments"][0][1]:n["segments"][-1][2]].decode().startswith(w)
    all_pass(b)


def test_ordinal_and_point_articles_mixed_br():
    # 'Art. 1º' .. 'Art. 9º' then 'Art. 10.': ten articles, none left in the preamble; 'Art. 2º-A' keeps its letter.
    body = "".join("Art. %dº Texto do artigo %d sobre a matéria regulada.\n\n" % (i, i) for i in range(1, 10))
    body += "Art. 9º-A Texto acrescentado.\n\nArt. 10. Revogam-se as disposições em contrário.\n"
    b, [(tid, st)] = bundle([(rec("decreto-lei/1942/10/x", unit="2:br-originais"), _br_dl(body))])
    assert _prov_paths(b) == [["art:%d" % i] for i in range(1, 10)] + [["art:9-A"], ["art:10"]], _prov_paths(b)
    all_pass(b)


def test_ordinal_reference_line_and_quotation_stay_text_br():
    # Negatives: a wrapped reference 'Art. 5º da Lei ...' and a quoted 'Art. 2º' stay inside article 1.
    body = ("Art. 1º Fica alterado o disposto no\nart. 5º da Lei n. 1.000, que passa a vigorar assim:\n\n"
            "\"Art. 2º O prazo é de trinta dias.\"\n\nArt. 2º Revogam-se as disposições em contrário.\n")
    data = _br_dl(body)
    b, [(tid, st)] = bundle([(rec("decreto-lei/1942/10/y", unit="2:br-originais"), data)])
    assert _prov_paths(b) == [["art:1"], ["art:2"]], _prov_paths(b)
    a1 = [n for n in b.rows("node") if n["kind"] == "provision"][0]
    assert "\"Art. 2º O prazo" in data[a1["segments"][0][1]:a1["segments"][-1][2]].decode()
    all_pass(b)


def test_ordinal_letter_o_articles_split_br_lei():
    # verify3 f43f4bfd B1.3 #56/#57 (Lei 11.391/2006): 'Art. 1o Fica aberto ...' lines print the ordinal as a
    # letter o; long first lines are three articles, each keeps its printed label; 'Art. 2o-A' keeps its letter.
    long = " ao Orçamento Fiscal da União, em favor das Justiças Federal, Eleitoral e do Trabalho" * 2
    data = _br_dl("Art. 1o Fica aberto" + long + ".\n\nArt. 2o Os recursos necessários" + long +
                  ".\n\nArt. 2o-A Texto acrescentado.\n\nArt. 3o Esta Lei entra em vigor na data de sua publicação.\n")
    b, [(tid, st)] = bundle([(rec("lei/2006/lei-11391-de-2006", unit="2:br-originais"), data)])
    assert st["provisions"] == 4 and not st.get("whole_text"), st
    assert _prov_paths(b) == [["art:1"], ["art:2"], ["art:2-A"], ["art:3"]], _prov_paths(b)
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [n.get("label_raw") for n in provs] == ["Art. 1o", "Art. 2o", "Art. 2o-A", "Art. 3o"]
    all_pass(b)


def test_ordinal_letter_o_reference_stays_text_br():
    # Negatives: a wrapped reference 'Art. 1o da Lei ...' and a word after a number ('Art. 5 obriga') are no starts.
    body = ("Art. 1o Fica alterado o disposto no\nArt. 1o da Lei n. 1.000, que passa a vigorar assim.\n\n"
            "Art. 2o Revogam-se as disposições em contrário.\n")
    b, [(tid, st)] = bundle([(rec("lei/2006/y", unit="2:br-originais"), _br_dl(body))])
    assert _prov_paths(b) == [["art:1"], ["art:2"]], _prov_paths(b)
    assert adapter.ORD_ART.match("Art. 5 obriga") is None and adapter.ORD_ART.match("Art. 5obra") is None
    all_pass(b)


DE_LN = ("Satzung über die Erhebung von Erschließungsbeiträgen\n\n\u00a7 1 Erhebung des Erschließungsbeitrags\n"
         "Die Gemeinde erhebt Erschließungsbeiträge nach den Vorschriften des Baugesetzbuchs.\n\n"
         "\u00a7 2 Umfang der Erschließungsanlagen\n(1) Beitragsfähig ist der Erschließungsaufwand.\n\n"
         "\u00a7 3 Übergangsregelungen\n(1) Die Regeln gelten weiter.\n\n"
         "\u00a7 4 ln-Kraft-Treten\nDiese Satzung tritt am 01.11.2012 in Kraft.\n")


def test_print_read_ln_kraft_treten_starts_paragraph_de():
    # verify3 f43f4bfd B1.3 #897 (de-fahrenbach 2012-10-08): '§ 22 ln-Kraft-Treten' (print-read 'ln' for 'In')
    # is the last paragraph, not text inside § 21.
    data = DE_LN.encode()
    b, [(tid, st)] = bundle([(rec("satzung/2012/x", unit="l:de-fahrenbach"), data)])
    assert _prov_paths(b) == [["par:1"], ["par:2"], ["par:3"], ["par:4"]], _prov_paths(b)
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert "ln-Kraft" not in _text(data, provs[2]) and "tritt am 01.11.2012" in _text(data, provs[3])
    all_pass(b)


def test_lower_case_ln_reference_line_stays_text_de():
    # Negative: a wrapped reference '§ 3 ln der Fassung' stays text ('ln' must stand before 'Kraft').
    data = DE_LN.replace("(1) Die Regeln gelten weiter.\n", "(1) Die Regeln nach\n\u00a7 1 ln der Fassung vom 1.1.2000 gelten.\n").encode()
    b, [(tid, st)] = bundle([(rec("satzung/2012/y", unit="l:de-fahrenbach"), data)])
    assert _prov_paths(b) == [["par:1"], ["par:2"], ["par:3"], ["par:4"]], _prov_paths(b)
    all_pass(b)


ID_OUTLINE = ("# Peraturan Kalurahan\n\nBAB I\nKETENTUAN UMUM\n\n## Pasal 1\n\nDalam Peraturan ini yang dimaksud dengan:\n"
              "1. Kalurahan adalah desa.\nBAB II\nSISTEMATIKA RPJM KALURAHAN\n\n## Pasal 2\n\n\n"
              "(1) RPJM Kalurahan disusun dengan sistematika sebagai berikut:\nBAB I PENDAHULUAN\n"
              "A. Latar Belakang\nBAB II PROFIL KALURAHAN\nA. Kondisi Umum\nBAB V\n\nPENUTUP\n\nLAMPIRAN :\n"
              "1. SK Tim Penyusun\n2. BA Musyawarah\n(2) Isi dan uraian RPJM Kalurahan tercantum dalam Lampiran.\n\n"
              "## Pasal 3\n\nUntuk melaksanakan RPJM disusun RKP Kalurahan.\nBAB III\nPENUTUP\n\n## Pasal 4\n\n"
              "Peraturan Kalurahan ini mulai berlaku pada tanggal diundangkan.\n")


def test_outline_bab_line_inside_pasal_stays_text_id():
    # verify3 f43f4bfd B1.3/B1.7 #952 (id-bantul-trimurti perdes 2025/2): 'BAB V' / 'PENUTUP' / 'LAMPIRAN :'
    # printed in the outline inside Pasal 2 is text; Pasal 2 runs to '## Pasal 3' with its ayat (2).
    data = ID_OUTLINE.encode()
    b, [(tid, st)] = bundle([(rec("perdes/2025/2", unit="l:id-bantul-trimurti"), data)])
    assert _prov_paths(b) == [["art:1"], ["art:2"], ["art:3"], ["art:4"]], _prov_paths(b)
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    t2 = _text(data, provs[1])
    assert "BAB V" in t2 and "(2) Isi dan uraian" in t2 and "LAMPIRAN" in t2, t2
    all_pass(b)


def test_bab_line_before_pasal_heading_is_chapter_id():
    # Negative: 'BAB III' / 'PENUTUP' right before '## Pasal 4' still ends Pasal 3 and heads chapter III.
    data = ID_OUTLINE.encode()
    b, _ = bundle([(rec("perdes/2025/3", unit="l:id-bantul-trimurti"), data)])
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    t3 = _text(data, provs[2])
    assert "BAB III" not in t3 and t3.rstrip().endswith("RKP Kalurahan."), t3


def _br_plain(body):
    # front matter only, no '#' title: two '## Art. N' headings leave the file in the plain-line reading
    return ("---\ntitle: \"LEI 1120/2021\"\nlanguage: \"pt\"\n---\n\nLEI Nº 1120, DE 14 DE JULHO DE 2021.\n\n"
            "O Prefeito Municipal faz saber que a Câmara aprovou e ele sanciona a seguinte lei:\n\n" + body +
            "\nBalneário Gaivota, 14 de julho de 2021.\n\nPREFEITO MUNICIPAL\n").encode()


def test_ordinal_echo_under_two_article_headings_is_body_br():
    # verify3 f43f4bfd B1.7 #315/#316 (br-balneario-gaivota lei 2021/1120): two '## Art. N' headings each over
    # its 'Art. Nº. ...' body; two provisions, each from its heading, no heading-only provisions.
    data = _br_plain("## Art. 1\nArt. 1º. A rua 04 passa a se chamar Rua José.\n\n"
                     "## Art. 2\nArt. 2º. Esta lei entra em vigor na data de sua publicação.\n")
    b, [(tid, st)] = bundle([(rec("lei/2021/1120", unit="l:br-balneario-gaivota"), data)])
    assert _prov_paths(b) == [["art:1"], ["art:2"]], _prov_paths(b)
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert _text(data, provs[0]).startswith("## Art. 1\nArt. 1º. A rua"), _text(data, provs[0])
    all_pass(b)


def test_ordinal_line_under_other_heading_still_splits_br():
    # Negative: a plain 'Art. 3º Texto' line after the body of '## Art. 2' still opens article 3.
    data = _br_plain("## Art. 1\nArt. 1º. A rua 04 passa a se chamar Rua José.\n\n## Art. 2\n"
                     "Art. 2º. Fica revogada a Lei 3.\n\nArt. 3º Esta lei entra em vigor na data de sua publicação.\n")
    b, _ = bundle([(rec("lei/2021/7", unit="l:br-balneario-gaivota"), data)])
    assert _prov_paths(b) == [["art:1"], ["art:2"], ["art:3"]], _prov_paths(b)

def test_rozdzial_title_with_lower_case_conjunction_cuts_paragraph_pl():
    # verify3 f43f4bfd B1.7 #1629: the title under an indented 'Rozdział 2.' line is in capitals with a
    # lower-case conjunction ('CELE i ZADANIA'); the chapter line still ends § 2 and is not § 2's text.
    data = _pl_uchwala(PL_ROZ.replace(" INNE WYMAGANIA WYNIKAJĄCE Z PLANU GOSPODARKI ODPADAMI\n"
                                      "                    DLA WOJEWÓDZTWA LUBELSKIEGO\n",
                                      "                    CELE i ZADANIA\n"))
    b, [(tid, st)] = bundle([(rec("uchwala/2020/2", unit="pl-krasnik"), data)])
    assert _prov_paths(b) == [["par:1"], ["par:2"], ["par:3"], ["par:4"]], _prov_paths(b)
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert "Rozdział" not in _text(data, provs[1]) and "ZADANIA" not in _text(data, provs[1])
    all_pass(b)


def test_lower_case_title_under_rozdzial_reference_stays_text_pl():
    # a 'Rozdział 2.' line followed by ordinary lower-case text is a reference inside § 2, not a chapter
    data = _pl_uchwala(PL_ROZ.replace(" INNE WYMAGANIA WYNIKAJĄCE Z PLANU GOSPODARKI ODPADAMI\n"
                                      "                    DLA WOJEWÓDZTWA LUBELSKIEGO\n",
                                      "                    stosuje się odpowiednio.\n"))
    b, [(tid, st)] = bundle([(rec("uchwala/2020/3", unit="pl-krasnik"), data)])
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert "stosuje się odpowiednio" in _text(data, provs[1])
    all_pass(b)


def _br_md(body):
    return ("# Resolução nº 70, de 2025\n\nO Presidente da Câmara Municipal faz saber que a Câmara aprovou e ele "
            "promulga a seguinte Resolução:\n\n" + body + "\nSala das Sessões, 3 de março de 2025.\n").encode()


_BR_MD_BODY = ("## Art. 1\nArt. 1º Fica instituído o programa municipal de saúde.\n\n"
               "## § 1\n§ 1º O programa será executado pela Secretaria.\n\n"
               "## § 2\n§ 2º O regulamento fixará os prazos.\n\n"
               "## § 3\n§ 3º Os recursos constarão do orçamento.\n\n"
               "## Art. 2\nArt. 2º O Conselho acompanhará a execução.\n\n"
               "## § 1\n§ 1º O Conselho reúne-se mensalmente.\n\n"
               "## § 2\n§ 2º As atas serão publicadas.\n\n"
               "## Art. 3\nArt. 3º Esta Resolução entra em vigor na data de sua publicação.\n")


def test_md_paragraph_headings_stay_inside_articles_br():
    # '## Art. N' over 'Art. Nº ...' with more '## § N' than article headings: the articles are the provisions
    # (the paragraph headings were taken as the provisions and the articles were lost); '§ 2º' text stays in art 1.
    data = _br_md(_BR_MD_BODY)
    b, [(tid, st)] = bundle([(rec("resolucao/2025/70", unit="2:br-lages"), data)])
    assert _prov_paths(b) == [["art:1"], ["art:2"], ["art:3"]], _prov_paths(b)
    a1 = [n for n in b.rows("node") if n["kind"] == "provision"][0]
    txt = data[a1["segments"][0][1]:a1["segments"][-1][2]].decode()
    assert "§ 2º O regulamento" in txt and "§ 3º Os recursos" in txt and "Art. 2º" not in txt
    all_pass(b)


def test_md_paragraph_headings_scan_unchanged_without_echo_pl():
    # '## Art. 12.' over 'ust. 1 pkt 1' (references set as headings, PL) and '## Art.1' files without paragraph
    # headings: the splitter's input is returned unchanged.
    pl = ["# Uchwała", "", "## Art. 12.", "ust. 1 pkt 1 otrzymuje brzmienie:", "", "## § 1", "§ 1. Tekst.",
          "", "## § 2", "§ 2. Tekst.", "", "## Art. 13.", "ust. 2 skreśla się", "", "## § 3", "§ 3. Tekst."]
    assert adapter.md_par_inside_articles(pl) == pl
    only = ["# Lei", "", "## Art.1", "Art.1º Texto.", "", "## Art.2", "Art.2º Texto."]
    assert adapter.md_par_inside_articles(only) == only
    br = _br_md(_BR_MD_BODY).decode().split("\n")
    out = adapter.md_par_inside_articles(br)
    assert [x for x in out if x.startswith("_## §")] and len(out) == len(br)
    assert [x for x in out if x.startswith("## Art.")] == [x for x in br if x.startswith("## Art.")]


def test_wrapped_pasal_reference_stays_text_id():
    # FLAG-60126 (kebumen perbup 2018/66): 'sebagaimana dimaksud dalam' / '## Pasal 6' / 'ayat (4) dapat ...' is a
    # reference wrapped onto a marker line, not a second article 6; its lines stay in the article before it.
    data = ("# PENGELOLAAN KEUANGAN DESA\n\nBUPATI KEBUMEN,\n\nMEMUTUSKAN:\n\n"
            "## Pasal 6\n\n(1) Kaur melaksanakan tugas.\n\n"
            "## Pasal 7\n\n(1) Kaur dan Kasi dalam melaksanakan tugas sebagaimana dimaksud dalam\n\n"
            "## Pasal 6\n\nayat (4) dapat dibantu oleh tim.\n\n"
            "## Pasal 8\n\n(1) Pelaksanaan sebagaimana dimaksud dalam\n\n"
            "## pasal 7\n\nhuruf b merupakan penerimaan Desa.\n\n"
            "## Pasal 9\n\nLaporan disampaikan paling lambat minggu kedua.\n\n"
            "## Pasal 10\n\nPeraturan Bupati ini mulai berlaku pada tanggal diundangkan.\n").encode()
    b, [(tid, st)] = bundle([(rec("peraturan-bupati/2018/66", unit="2:id-kebumen-regency"), data)])
    assert _prov_paths(b) == [["art:%d" % i] for i in range(6, 11)], _prov_paths(b)
    a7 = [n for n in b.rows("node") if n["kind"] == "provision"][1]
    assert "ayat (4) dapat dibantu" in data[a7["segments"][0][1]:a7["segments"][-1][2]].decode()
    all_pass(b)


def _divs(b):
    return [(n.get("ext") or {}).get("step") for n in b.rows("node") if n["kind"] == "division"]


def _caps(A, b):
    return [_text(A, n) for n in b.rows("node")
            if n["kind"] == "heading" and (n.get("ext") or {}).get("role") == "caption"]


def test_gap_two_levels_own_headings_mx():
    # A title and a chapter opening in the same gap each get their own heading; the chapter division
    # starts at its own line, inside the title division.
    data = ("# REGLAMENTO GENERAL\n\n## TITULO PRIMERO. Prevenciones Generales\n\n### CAPITULO PRIMERO. Finalidades\n\n"
            "###### ARTICULO 1o.\n\nConstituyen materia del presente Reglamento la prevención.\n\n"
            "###### ARTICULO 2o.\n\nLa Secretaría aplicará este Reglamento.\n\n"
            "### CAPITULO SEGUNDO. Especificaciones\n\n###### ARTICULO 3o.\n\nSe declara obligatoria la campaña.\n").encode()
    b, [(tid, st)] = bundle([(rec("1957/scjn-1", unit="2:mx-federal-scjn-secondary"), data)])
    nodes = b.rows("node")
    divs = [n for n in nodes if n["kind"] == "division"]
    assert len(divs) == 3, _divs(b)
    t1, c1 = divs[0], divs[1]
    assert _text(data, t1).startswith("## TITULO PRIMERO") and _text(data, c1).startswith("### CAPITULO PRIMERO")
    assert c1["parent_key"] == t1["node_key"]
    heads = {n["parent_key"]: _text(data, n) for n in nodes if n["kind"] == "heading" and not n.get("ext", {}).get("role")}
    assert heads[t1["node_key"]].startswith("## TITULO PRIMERO") and "CAPITULO" not in heads[t1["node_key"]]
    assert heads[c1["node_key"]].startswith("### CAPITULO PRIMERO")
    assert st["provisions"] == 3
    all_pass(b)


PT_SEC = ("# Regulamento n.º 1/2017\n\nRegulamento dos cemitérios\n\nCapítulo I\nDisposições gerais\nArtigo 1.º\n"
          "Objeto\nO presente regulamento aplica-se aos cemitérios municipais.\nCapítulo II\nDa concessão de terrenos\n"
          "Secção I\nDas formalidades\nArtigo 2.º\nConcessão de terrenos\n1 - Os terrenos podem ser concedidos.\n"
          "2 - A concessão é requerida.\nSecção II\nDos direitos e deveres\nArtigo 3.º\nPrazo de edificação\n"
          "1 - A construção é feita no prazo de um ano.\nCapítulo III\nDisposições finais\nArtigo 4.º\nEntrada em vigor\n"
          "O regulamento entra em vigor no dia seguinte.\n")


def test_seccao_under_capitulo_pt():
    # verify3 da70105 B1.7 #1729: 'Secção I' printed below 'Capítulo IX' is a section division inside the chapter;
    # its lines are not article text.
    data = PT_SEC.encode()
    b, [(tid, st)] = bundle([(rec("municipio-x/2017/regulamento-1-2017", unit="pt-local-dre"), data)])
    assert st["provisions"] == 4, st
    nodes = b.rows("node")
    by = {n["node_key"]: n for n in nodes}
    divs = {(n.get("ext") or {}).get("step"): n for n in nodes if n["kind"] == "division"}
    assert {"chap:ii", "sect-group:i", "sect-group:ii"} <= set(divs), list(divs)
    assert divs["sect-group:i"]["parent_key"] == divs["chap:ii"]["node_key"]
    provs = [n for n in nodes if n["kind"] == "provision"]
    for p in provs:
        assert "Secção" not in _text(data, p) and "Capítulo" not in _text(data, p), _text(data, p)
    assert by[provs[1]["parent_key"]] is divs["sect-group:i"] and by[provs[2]["parent_key"]] is divs["sect-group:ii"]
    all_pass(b)


def test_subseccao_and_seccao_unica_pt():
    data = PT_SEC.replace("Secção II\nDos direitos e deveres\n", "Subsecção I\nDos deveres\n").replace(
        "Secção I\n", "Secção única\n").encode()
    b, [(tid, st)] = bundle([(rec("municipio-x/2017/regulamento-2-2017", unit="pt-local-dre"), data)])
    steps = _divs(b)
    assert "sect-group:única" in steps or "sect-group:unica" in steps, steps
    assert st["provisions"] == 4
    all_pass(b)


def test_seccao_word_inside_text_stays_text_pt():
    data = PT_SEC.replace("2 - A concessão é requerida.\n",
                          "2 - A concessão é requerida.\nSecção I do capítulo anterior aplica-se.\n").encode()
    b, [(tid, st)] = bundle([(rec("municipio-x/2017/regulamento-3-2017", unit="pt-local-dre"), data)])
    a2 = [n for n in b.rows("node") if n["kind"] == "provision"][1]
    assert "capítulo anterior aplica-se" in _text(data, a2)
    all_pass(b)


def _pl_uchwala(body):
    return ("# Uchwała Nr XX/100/2020 Rady Miejskiej w Kraśniku\n\nw sprawie regulaminu utrzymania czystości\n\n"
            "Rada Miejska uchwala, co następuje:\n\n" + body).encode()


PL_ROZ = ("                               Rozdział 1.\n POSTANOWIENIA OGÓLNE\n\n## § 1.\n\nRegulamin określa zasady.\n\n"
          "## § 2.\n\n    1. Częstotliwość opróżniania zbiorników ustala się\nnie rzadziej niż raz na pół roku.\n"
          "                               Rozdział 2.\n INNE WYMAGANIA WYNIKAJĄCE Z PLANU GOSPODARKI ODPADAMI\n"
          "                    DLA WOJEWÓDZTWA LUBELSKIEGO\n\n## § 3.\n\nWymagania określa plan.\n\n"
          "## § 4.\n\nUchwała wchodzi w życie po upływie 14 dni.\n")


def test_plain_rozdzial_line_cuts_paragraph_pl():
    # verify3 da70105 B1.7 #1475: an indented 'Rozdział 2.' line over a title in capitals ends § 2; the
    # chapter line and its title lines are the chapter heading, and § 3, § 4 sit in chapter 2.
    data = _pl_uchwala(PL_ROZ)
    b, [(tid, st)] = bundle([(rec("uchwala/2020/1", unit="pl-krasnik"), data)])
    assert _prov_paths(b) == [["par:1"], ["par:2"], ["par:3"], ["par:4"]], _prov_paths(b)
    nodes = b.rows("node")
    by = {n["node_key"]: n for n in nodes}
    provs = [n for n in nodes if n["kind"] == "provision"]
    assert "Rozdział" not in _text(data, provs[1]) and "LUBELSKIEGO" not in _text(data, provs[1])
    assert _text(data, provs[1]).rstrip().endswith("raz na pół roku.")
    assert [(by[p["parent_key"]].get("ext") or {}).get("step") for p in provs] == ["chap:1", "chap:1", "chap:2", "chap:2"]
    heads = [_text(data, n) for n in nodes if n["kind"] == "heading" and n["parent_key"] == provs[2]["parent_key"]]
    assert heads and heads[0].startswith("Rozdział 2.") and "LUBELSKIEGO" in heads[0], heads
    all_pass(b)


def test_plain_rozdzial_in_sentence_stays_text_pl():
    # Negative: 'Rozdział 2.' followed by ordinary lower-case text is a reference, not a chapter line.
    body = PL_ROZ.replace(" INNE WYMAGANIA WYNIKAJĄCE Z PLANU GOSPODARKI ODPADAMI\n                    DLA WOJEWÓDZTWA LUBELSKIEGO\n",
                          "stosuje się odpowiednio.\n")
    data = _pl_uchwala(body)
    b, [(tid, st)] = bundle([(rec("uchwala/2020/2", unit="pl-krasnik"), data)])
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert [p["ext"]["path"] for p in provs] == [["par:1"], ["par:2"], ["par:3"], ["par:4"]]
    assert "stosuje się odpowiednio" in _text(data, provs[1])
    all_pass(b)


def test_caption_not_body_line_br():
    # verify3 da70105 B1.7 #551: the article's own first line 'Art.4º É de competência ...' printed under the
    # '## Art.4' marker is article text, not a caption.
    body = ("## Art.1\nArt.1º Este decreto regulamenta o processo administrativo ambiental.\n\n"
            "## Art.4\nArt.4º É de competência da Fundação Jaraguaense do Meio\nAmbiente (Fujama) a instrução "
            "do processo de apuração do dano ambiental.\n\n## Art.5\nArt.5º Este decreto entra em vigor na data "
            "de sua publicação.\n")
    data = ("# DECRETO Nº 18.386, DE 2024\n\nO Prefeito Municipal, no uso de suas atribuições,\n\nDECRETA:\n\n"
            + body).encode()
    b, [(tid, st)] = bundle([(rec("decreto/2024/18.386", unit="br-jaragua-do-sul"), data)])
    assert _prov_paths(b) == [["art:1"], ["art:4"], ["art:5"]], _prov_paths(b)
    assert not any("Art.4º" in c for c in _caps(data, b)), _caps(data, b)
    a4 = [n for n in b.rows("node") if n["kind"] == "provision"][1]
    assert "Art.4º É de competência" in _text(data, a4) and "Ambiente (Fujama)" in _text(data, a4)
    all_pass(b)


def test_caption_kept_for_short_title_line_br():
    # Control: a short title line under the marker stays a caption.
    data = ("# DECRETO Nº 1, DE 2024\n\nDECRETA:\n\n## Art. 1\nDo objeto\nEste decreto regulamenta a matéria.\n\n"
            "## Art. 2\nDa vigência\nEste decreto entra em vigor na data de sua publicação.\n").encode()
    b, [(tid, st)] = bundle([(rec("decreto/2024/1", unit="br-jaragua-do-sul"), data)])
    assert _caps(data, b) == ["Do objeto", "Da vigência"], _caps(data, b)
    all_pass(b)


def test_caption_rejects_column_print_pl():
    # verify3 da70105 B1.7 #1617: in a page printed in two columns the short line under '## § 7.' is the
    # start of the left column, not a caption; it stays in the paragraph text.
    body = ("## § 6.\n\nDotacja jest wypłacana w ratach.\n\n## § 7.\n\nWszelkie zmiany porozumienia wymagają\n"
            "–     do 30 października- 3.325 zł                               pod rygorem ich nieważności pisemnej zgody\n"
            "                                                                 stron.\n\n"
            "## § 8.\n\nW sprawach nieuregulowanych stosuje się przepisy Kodeksu cywilnego.\n")
    data = _pl_uchwala(body)
    b, [(tid, st)] = bundle([(rec("uchwala/2009/1966", unit="pl-rymanowie"), data)])
    assert _prov_paths(b) == [["par:6"], ["par:7"], ["par:8"]], _prov_paths(b)
    assert "Wszelkie zmiany porozumienia wymagają" not in _caps(data, b), _caps(data, b)
    p7 = [n for n in b.rows("node") if n["kind"] == "provision"][1]
    assert "Wszelkie zmiany porozumienia" in _text(data, p7)
    all_pass(b)


# verify3 be4b375 B1.3/B1.7 (supp/cuts.json): matter printed after the last words of a provision is cut off it


def _provs(b):
    return [n for n in b.rows("node") if n["kind"] == "provision"]


def _kinds(b, kind):
    return [n for n in b.rows("node") if n["kind"] == kind]


def test_indented_next_instrument_after_last_paragraph_pl():
    # #1392 dukli 2011/2458, #1529, #1436: page numbers, then an indented 'UCHWAŁA NR' of the next instrument
    data = _pl_uchwala("## § 1.\n\nUchwała wchodzi w życie po upływie 14 dni.\n\n                    Przewodniczący Rady\n"
                       "                    Jan Nowak\n\n12\n\n                    UCHWAŁA NR VI/40/2011\n"
                       "                    RADY GMINY DUKLA\n\nw sprawie podatku od nieruchomości\n")
    b, [(tid, st)] = bundle([(rec("uchwala/2011/2458", unit="pl-dukli"), data)])
    p = _provs(b)
    assert len(p) == 1 and "UCHWAŁA NR VI/40" not in _text(data, p[0]), _text(data, p[0])
    assert any((n.get("ext") or {}).get("role") == "next_instrument" for n in _kinds(b, "preamble"))
    all_pass(b)


def test_chapter_line_inside_last_paragraph_pl():
    # #1606 redziny 2023/3197: 'Rozdział 8.' / 'Postanowienia końcowe' printed before '## § 30.'
    data = _pl_uchwala("## § 29.\n\nOdpady zbiera się selektywnie.\n\nRozdział 8.\nPostanowienia końcowe\n\n"
                       "## § 30.\n\nUchwała wchodzi w życie po upływie 14 dni.\n")
    b, [(tid, st)] = bundle([(rec("uchwala/2023/3197", unit="pl-redziny"), data)])
    p = _provs(b)
    assert _prov_paths(b) == [["par:29"], ["par:30"]], _prov_paths(b)
    assert "Rozdział 8" not in _text(data, p[0]) and "Postanowienia" not in _text(data, p[0])
    all_pass(b)


def test_indented_annex_head_after_signer_pl():
    # #1661 swierzawie 2026/1689: the annex head after the signer is an annex, not § 2
    data = _pl_uchwala("## § 1.\n\nZatwierdza się plan.\n\n## § 2.\n\nUchwała wchodzi w życie z dniem podjęcia.\n\n"
                       "                    Przewodnicząca Rady\n                    Urszula Zajda\n\n"
                       "                    Załącznik do uchwały nr XXVII/138/2026\n\nPlan pracy komisji.\n")
    b, [(tid, st)] = bundle([(rec("uchwala/2026/1689", unit="pl-swierzawie"), data)])
    t = _text(data, _provs(b)[-1])
    assert "Załącznik" not in t and "Plan pracy" not in t, t
    assert _kinds(b, "annex")
    all_pass(b)


def _br_act(body, close):
    return ("# Decreto nº 61.593, de 23 de outubro de 2026\n\nO Governador do Estado decreta:\n\n" + body + "\n"
            + close).encode()


_BR_BODY = ("## Art. 1\nArt. 1º Fica aprovado o regulamento.\n\n"
            "## Art. 2\nArt. 2º Este Decreto entra em vigor na data de sua publicação.\n")


@pytest.mark.parametrize("close", [
    "Palácio do Campo das Princesas, Recife, 23 de outubro do ano de 2026, 210º da Revolução Republicana.\n\n"
    "JOÃO DA SILVA\nGovernador do Estado\n",                                    # #1928 br-pe 2026/61593
    "GABINETE DA PREFEITA\n\nMARIA SOUZA\nPrefeita Municipal\n",                 # #438 fraiburgo 2019/047
    "Gabinete do Prefeito, 27 de fevereiro de 2026.\n\nJOSÉ LIMA\nPrefeito\n",   # #368 cerro-negro 2026/1308
])
def test_closing_place_date_and_office_br(close):
    data = _br_act(_BR_BODY, close)
    b, [(tid, st)] = bundle([(rec("decreto/2026/61593", unit="brazil-pernambuco-law"), data)])
    t = _text(data, _provs(b)[-1])
    assert t.rstrip().endswith("data de sua publicação."), t
    assert any((n.get("ext") or {}).get("role") == "closing" for n in _kinds(b, "furniture"))
    all_pass(b)


def test_disposiciones_dado_en_and_anexo_es():
    # #1955 es canary decree 2024/36: final provisions, 'Dado en', signatures, 'ANEXO' after 'Artículo único'
    data = ("# Decreto 36/2024, de 4 de marzo\n\nDISPONGO:\n\n## Artículo único.-\n\nSe aprueba el reglamento.\n\n"
            "Disposición adicional única.- Referencias.\n\nLas referencias se entienden hechas al reglamento.\n\n"
            "Disposición final primera.- Desarrollo.\n\nSe faculta a la consejería.\n\n"
            "Disposición final segunda.- Entrada en vigor.\n\nEl presente Decreto entrará en vigor al día siguiente.\n\n"
            "Dado en Canarias, a 4 de marzo de 2024.\n\nEL PRESIDENTE\n\nANEXO\n\nREGLAMENTO\n").encode()
    b, [(tid, st)] = bundle([(rec("decreto/2024/36", unit="spain-canary-islands-regulations-law"), data)])
    paths = _prov_paths(b)
    assert ["disp_adicional:unica"] in paths and ["disp_final:primera"] in paths \
        and ["disp_final:segunda"] in paths, paths
    for n in _provs(b):
        t = _text(data, n)
        assert "Dado en" not in t and "ANEXO" not in t and ("Disposición" not in t or t.startswith("Disposición")), t
    assert _kinds(b, "annex")
    all_pass(b)


def _no_text_in_two_nodes(b):
    # the harness rule (baseline._lost): the own text of any two nodes of a tree does not overlap
    ix = checks.Index(b)
    own = sorted((tx, s, e, n.get("node_key")) for n in b.rows("node") for tx, s, e in ix.own_pieces(n)
                 if isinstance(s, int) and isinstance(e, int) and e > s)
    bad = [(a[3], c[3]) for a, c in zip(own, own[1:]) if a[0] == c[0] and c[1] < a[2]]
    assert not bad, bad


def test_pieces_cut_inside_a_chapter_stay_under_the_chapter_pl():
    # b1r3 a52e244 pl-blazowej 2009/645 (+ fredropol 2010/2732, jaswily 2009/700, nizanskiego 2009/805): a next
    # instrument cut off a paragraph inside 'Rozdział IV' hung under the root, so the chapter's own text and the
    # cut piece overlapped; the piece now sits under the paragraph's parent
    data = _pl_uchwala("                     Rozdział I\n\n## § 1.\n\n1. Regulamin określa zasady.\n\n"
                       "                     Rozdział IV\n\n## § 11.\n\n1. Wynagrodzenie ustala się.\n"
                       "Burmistrzowi Gminy.                                 Edward Tomecki\n\n\n\n"
                       "                                                        658\n\n"
                       "                                 UCHWAŁA Nr XXVI/164/09\n"
                       "                          RADY MIASTA I GMINY RUDNIK NAD SANEM\n\nw sprawie opłat\n\n"
                       "## § 12.\n\nUchwała wchodzi w życie z dniem podjęcia.\n")
    b, [(tid, st)] = bundle([(rec("uchwala/2009/645", unit="pl-blazowej"), data)])
    _no_text_in_two_nodes(b)
    all_pass(b)


@pytest.mark.parametrize("name", ["indented_next", "chapter_line", "annex_head", "es"])
def test_cut_pieces_partition_text(name):
    items = {
        "indented_next": _pl_uchwala("## § 1.\n\nTreść.\n\n12\n\n                    UCHWAŁA NR VI/40/2011\n\nw sprawie\n"),
        "chapter_line": _pl_uchwala("## § 29.\n\nTreść.\n\nRozdział 8.\nPostanowienia końcowe\n\n## § 30.\n\nKoniec.\n"),
        "annex_head": _pl_uchwala("## § 1.\n\nTreść.\n\n                    Załącznik do uchwały nr X/1/2026\n\nPlan.\n"),
        "es": ("# Decreto 1/2024\n\n## Artículo único.-\n\nSe aprueba.\n\nDisposición final única.- Vigor.\n\n"
               "Entra en vigor.\n\nDado en Canarias, a 4 de marzo de 2024.\n\nANEXO\n\nTexto.\n").encode()}
    b, _ = bundle([(rec("x/2024/1", unit="pl-test"), items[name])])
    _no_text_in_two_nodes(b)
    all_pass(b)


@pytest.mark.parametrize('second,parent', [('ii', 'part:ii'), ('iii', None)])
def test_detached_material_between_chapters(monkeypatch, second, parent):
    # The splitter supplies chapter contexts on either side of unmarked material.
    # A surviving part spans the gap. Its own siblings must not span the gap too.
    data = b'1. Forms.\nOld wording.\nSCHEDULE A\nForm contents.\nAnother line.\n2. Notice.'
    chunks = [dict(context=['part:ii', 'chap:1'], path=['sec:1'], label_raw='1.', a=0, b=1),
              dict(context=['part:' + second, 'chap:4'], path=['sec:2'], label_raw='2.', a=5, b=6)]
    monkeypatch.setattr(adapter, 'layout', lambda text, country: (text.split('\n'), {}, [], chunks, False))
    b, _ = bundle([(rec('forms'), data)])
    by = {n['node_key']: n for n in b.rows('node')}
    annex, = [n for n in by.values() if n['kind'] == 'annex']
    assert by[annex['parent_key']].get('ext', {}).get('step') == parent
    all_pass(b)


def test_reused_chapter_number_shared_ancestry(monkeypatch):
    from compiler.frontends.common import survival
    data = b'1. Forms.\nOld wording.\nSCHEDULE A\nForm contents.\nAnother line.\n2. Notice.'
    chunks = [dict(context=['book:i', 'part:i', 'chap:1'], path=['sec:1'], label_raw='1.', a=0, b=1),
              dict(context=['book:i', 'part:ii', 'chap:1'], path=['sec:2'], label_raw='2.', a=5, b=6)]
    monkeypatch.setattr(adapter, 'layout', lambda text, country: (text.split('\n'), {}, [], chunks, False))
    real, calls = survival.surviving_depth, []

    def trace(open_keys, anchor, parents):
        keys_ = list(open_keys)
        keep = real(keys_, anchor, parents)
        calls.append((keys_, anchor, keep))
        return keep

    monkeypatch.setattr(survival, 'surviving_depth', trace)
    b, _ = bundle([(rec('forms'), data)])
    all_pass(b)
    nodes = list(b.rows('node'))
    annex, = [n for n in nodes if n['kind'] == 'annex']
    book, = [n for n in nodes if n.get('ext', {}).get('step') == 'book:i']
    assert annex['parent_key'] == book['node_key']
    assert any(len(stack) == 3 and anchor == book['node_key'] and depth == 1
               for stack, anchor, depth in calls)


def test_source_count_not_legacy_index_in_stats(tmp_path):
    from compiler.frontends.landact import b1, run
    meta = {"2:test": dict(root=str(tmp_path), licence="CC-BY-4.0", corpus_commit="c1")}
    (tmp_path / "a.md").write_text("DECRETO N. 1\n\nArtigo único. Fica aprovado o regulamento.\n")
    (tmp_path / "b.md").write_bytes(KEYLIST)
    stats, out = [], {}
    run.emit_files(meta, {}, [("2:test", k, k + ".md", 2, "") for k in ("a", "b")], "t", out, stats)
    assert [s["route"] for s in stats] == ["emit", "emit"]
    assert [(s["stated"], s["stated_basis"], s["stated_legacy"]) for s in stats] == [
        (1, "source", 2), (None, "legacy_index_incl_preamble_annex", 2)]
    assert b1.legacy_counts(stats)["indexed"] == 2 and b1.legacy_counts(stats)["equal"] == 1
    assert [r["provisions"] for r in out["index_act"]] == [2, 2]


def test_print_contents_year_in_wrapped_running_title_is_not_an_entry():
    from compiler.frontends.landact import b1
    data = AU_PRINT.replace(b"4\n\nSample Amendment Act 2022", b"4\n\ni    Sample Amendment Act\n2022", 1)
    assert data != AU_PRINT
    n, _, ev = b1.stated_by_source(data, adapter, adapter.MS)
    assert n == 3 and "2022" not in ev["entries"]
    # A listed section still counts even if the body is incomplete.
    assert b1.stated_by_source(data.split(b"2 Commencement")[0], adapter, adapter.MS)[0] == 3


BC_MIXED = ("BILL 1 – 2021\nContents\nPart 1 – Notices\n1\nApplication\n2\nNotices\n"
            "Part 2 – Changes\nDivision 1 – Consequential Amendments\n3-4\nConsequential Amendments\n"
            "5\nCommencement\nHER MAJESTY, by and with the advice and consent of the Legislative Assembly "
            "of the Province of British Columbia, enacts as follows:\n"
            "Part 1 – Notices\nApplication\n1 This Act applies to notices.\nNotices\n2 (1)\tA notice must be made.\n"
            "(2)\tA notice must be in writing.\nPart 2 – Changes\nDivision 1 – Consequential Amendments\n"
            "Consequential Amendments\n3\tSection 5 is repealed.\n4\tSection 6 is repealed.\n"
            "Commencement\n5 This Act comes into force by regulation.\n").encode()


def test_print_contents_consecutive_range_before_bc_enactment():
    from compiler.frontends.landact import b1
    for sep in [b"-", "–".encode()]:
        data = BC_MIXED.replace(b"3-4", b"3" + sep + b"4")
        assert b1.stated_by_source(data, adapter, adapter.MS)[0] == 5
        assert b1.stated_by_source(data.split(b"4\tSection")[0], adapter, adapter.MS)[0] == 5
    for bad in [b"4-3", b"3-99999999"]:
        assert b1.stated_by_source(BC_MIXED.replace(b"3-4", bad), adapter, adapter.MS)[0] is None


def test_bc_listed_mixed_tab_and_space_body_after_enactment():
    b, [(_, st)] = bundle([(rec("sbc-2021-c-01-en", unit="canada-british-columbia-annual-2021-law",
                                 path="sbc-2021-c-01-en.txt"), BC_MIXED)])
    provs, cont = _provs_and_contents(b, BC_MIXED)
    assert len(cont) == 1 and st["provisions"] == 5, provs
    assert st["captions"] == 4
    assert not any(b"Part 2" in BC_MIXED[a:z] for n in b.rows("node") if n["kind"] == "provision"
                   for _, a, z, *_ in n["segments"])
    all_pass(b)
