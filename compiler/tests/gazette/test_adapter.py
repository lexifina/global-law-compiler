"""Acceptance tests of the gazette adapter (suite adapted from glc-f-land-act f28640a) on synthetic files (no corpus access)."""
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from glcv import keys, checks                     # noqa: E402
from glcv.bundle import Bundle                     # noqa: E402
from compiler.frontends.gazette import adapter     # noqa: E402
from compiler.frontends.gazette.run import finish, index_row   # noqa: E402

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
    r.update(kw)
    if not any(r.get(k) for k in ("commit", "release", "retrieved_at")):
        r["release"] = "fixture"                  # test records only: a fixture has no acquisition basis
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
                      tables=out, blobs=blobs), keys)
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
    pk = lambda b: {n["provision_key"] for n in b.rows("node") if n.get("provision_key")}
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
    from compiler.frontends.gazette import run as R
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
    assert all(r["stated"] is None for r in st)
    assert by["y"]["stated_legacy"] == 3 and by["gone"]["stated_legacy"] == 1
    assert by["y"]["stated_basis"] == "legacy_index_incl_preamble_annex"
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
    from compiler.frontends.gazette.summary import summarise
    sm = summarise(str(scope))
    assert sm["total"]["trees"] == 5 and sm["total"]["provisions"] == 13 and sm["shares"]["basic_pass"] == 1.0
    assert sm["total"]["route_error"] == 1 and sm["total"]["route_gap"] == 1 and sm["shard_validator"] == {"false": 1}
    assert sm["by_language"]["und"]["counts"]["trees"] == 5


def test_index_row_explains_preamble_and_annexes():
    from compiler.frontends.gazette.run import index_row
    st = dict(provisions=2, preamble=1, annexes=36)
    assert "annexes" in index_row("u", "a", "w:u/a", 39, st)["explanation"]       # 2 + 1 + 36
    assert "preamble" in index_row("u", "a", "w:u/a", 3, st)["explanation"]
    assert "explanation" not in index_row("u", "a", "w:u/a", 40, st)                 # a real loss stays a loss
    assert "explanation" not in index_row("u", "a", "w:u/a", 2, st)


def test_claims_of_other_lanes_excluded_fail_closed(tmp_path):
    from compiler.frontends.gazette import scope
    (tmp_path / "claims-x.tsv").write_text("2:a-unit\tglc-f-land-act\tT\n2:b-unit\tglc-f-gazette\tT\n")
    (tmp_path / "other.tsv").write_text("2:c-unit\tglc-f-land-act\tT\n")
    got, used = scope.read_claims(str(tmp_path))
    assert set(got) == {"2:a-unit"} and "glc-f-land-act" in got["2:a-unit"]
    assert [u[0] for u in used] == ["claims-x.tsv"] and used[0][2] == 2
    r = {"u": "2:a-unit", "root": ""}
    assert scope.exclusion(r, got).startswith("claimed by glc-f-land-act")
    assert scope.exclusion({"u": "2:b-unit", "root": ""}, got) is None
    (tmp_path / "claims-bad.tsv").write_text("2:d-unit\n")
    import pytest
    with pytest.raises(ValueError):
        scope.read_claims(str(tmp_path))


def test_rescope_drops_claimed_units_and_reshards(tmp_path, monkeypatch):
    import gzip as gz
    import json as js
    from compiler.frontends.gazette import scope
    src, out = tmp_path / "a", tmp_path / "b"
    src.mkdir()
    units = [dict(unit="2:x", root="", files=3), dict(unit="2:y", root="", files=2),
             dict(unit="2:z", root="", excluded="sealed")]
    js.dump(dict(units=units, files_sha256="0", shards=2), open(src / "UNITS.json", "w"))
    with gz.open(src / "FILES.tsv.gz", "wt") as f:
        for i, u in enumerate(["2:x"] * 3 + ["2:y"] * 2):
            f.write("%d\t%s\tact%d\tp%d\t\t\n" % (i // 2, u, i, i))
    monkeypatch.setattr(scope, "SHARD", 2)
    doc = scope.rescope(str(src), str(out), {"2:x": "claimed by glc-f-land-act"})
    rows = [l.split("\t") for l in gz.open(out / "FILES.tsv.gz", "rt")]
    assert [(r[0], r[1], r[2]) for r in rows] == [("0", "2:y", "act3"), ("0", "2:y", "act4")]
    by = {e["unit"]: e for e in doc["units"]}
    assert by["2:x"]["excluded"].startswith("claimed") and by["2:z"]["excluded"] == "sealed"
    assert by["2:y"]["first_shard"] == 0 and doc["shards"] == 1


def test_staged_run_reads_stage_records_corpus_path(tmp_path, monkeypatch):
    import gzip
    import json as _j
    from compiler.frontends.gazette import run as R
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
    from compiler.frontends.gazette.run import verdicts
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
    from compiler.frontends.gazette.run import verdicts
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
    assert paths == [["art:1"], ["art:2"], ["art:3"], ["expl", "art:1"], ["expl", "art:2"]], paths
    assert "bijlage: de bij" in text(provs[0]) and text(provs[1]).startswith("Artikel 2 presentiegeld")
    assert len({n["provision_key"] for n in provs}) == 5
    ann = [n for n in nodes if n["kind"] == "annex"]
    assert len(ann) == 1 and text(ann[0]).startswith("Bijlage behorende") and "Toelichting" not in text(ann[0])
    steps = {n["node_key"]: n["ext"].get("step") for n in nodes if n["kind"] == "division"}
    assert steps[provs[1]["parent_key"]] == "sect-group:2"
    par = {n["node_key"]: n["parent_key"] for n in nodes}
    assert steps[par[provs[1]["parent_key"]]] == "hoofdstuk:II"
    assert any(v == "expl" for v in steps.values())
    all_pass(b)


@pytest.mark.parametrize('marker', ['Article', 'Artikel', 'Artículo'])
def test_heading_only_at_eof(marker):
    """FLAG-60144: the last heading has no following body line to scan."""
    data = f'# Test\n\n## {marker} 1\n\nBody.\n\n## {marker} 2\n'.encode()
    b, [(_, st)] = bundle([(rec('terminal'), data)])
    assert st['provisions'] == 2
    assert [n.get('label_raw') for n in b.rows('node') if n['kind'] == 'provision'] == [
        marker + ' 1', marker + ' 2']
    all_pass(b)


def test_bare_article_and_terminal_gap():
    data = (b'# LOI\n\n- Nature : Loi\n- Date du texte : 2003-11-07\n- Source : JORFTEXT000000000001\n\n## Article\n\nANNEXES\n\nTableau A\n\n' +
            b'\n'.join(f'## Article {i}\n'.encode() for i in (*range(2, 9), 10)))
    b, [(_, st)] = bundle([(rec('terminal', unit='2:fr-jo-r2'), data)])
    assert st['provisions'] == 9
    labels = [n.get('label_raw') for n in b.rows('node') if n['kind'] == 'provision']
    assert labels == [None] + [f'Article {i}' for i in (*range(2, 9), 10)]
    all_pass(b)


def test_failed_blob_hash_reaches_the_manifest(tmp_path, monkeypatch):
    """The shard is saved, then one saved blob no longer hashes to its name."""
    import gzip
    import json as _j
    from compiler.frontends.gazette import run as R
    save = R.Bundle.save

    def spoiled(self, path):
        save(self, path)
        blobs = os.path.join(path, "blobs")
        with open(os.path.join(blobs, min(n for n in os.listdir(blobs) if len(n) == 64)), "ab") as f:
            f.write(b"x")
    root, scope = tmp_path / "corpus", tmp_path / "gen1"
    root.mkdir()
    scope.mkdir()
    (root / "k.md").write_bytes(KEYLIST)
    (root / "y.md").write_bytes(YAML)
    (scope / "UNITS.json").write_text(_j.dumps({"units": [dict(unit="2:test", root=str(root), licence="CC-BY-4.0",
                                                                corpus_commit="c1", print_derived=False)]}))
    with gzip.open(scope / "FILES.tsv.gz", "wt") as f:
        f.write("0\t2:test\tk\tk.md\t2\t\n0\t2:test\ty\ty.md\t3\t\n")
    monkeypatch.setattr(R, "TAX", str(tmp_path / "none.tsv"))
    monkeypatch.setattr(R.Bundle, "save", spoiled)
    R.build_shard(str(scope), 0, "t")
    d = scope / "s00"
    em = [s for s in map(_j.loads, open(d / "stats.jsonl")) if s["route"] == "emit"]
    assert len(em) == 2 and all(s["sha_ok"] is False for s in em)
    man = _j.load(open(d / "manifest.json"))
    assert man["verdicts"]["sha_ok"] == {"true": 0, "false": 2}      # the manifest agrees with the stats
