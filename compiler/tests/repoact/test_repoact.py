"""Acceptance tests of the repositories-per-act adapter on synthetic files (no corpus access)."""
import gzip
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from glcv import keys, checks                     # noqa: E402
from glcv.bundle import Bundle                     # noqa: E402
from compiler.frontends.repoact import adapter, ownership   # noqa: E402
from compiler.frontends.repoact.run import finish, index_row   # noqa: E402

FI = ("1/2020 Laki yhdistyslain muuttamisesta\n\nEduskunnan päätöksen mukaisesti säädetään:\n\n"
      "1 §\n\nYhdistyksen jäsenenä voi olla henkilö.\n\n2 §\n\nTämä laki tulee voimaan 1 päivänä "
      "maaliskuuta 2020.\n").encode()
HU = ("# 2020. évi I. törvény a példáról\n\nMagyar Közlöny 2020/1 · [hiteles PDF](https://example.invalid/mk.pdf)\n\n"
      "---\n\n1. §\n\nE törvény hatálya kiterjed mindenkire.\n\n2. §\n\nEz a törvény a kihirdetését követő napon "
      "lép hatályba.\n").encode()
YAML = ("---\ntitle: Zákon o příkladu\nnumber: 1/2020 Sb.\n---\n\n# Zákon o příkladu\n\n## § 1\n\nTento zákon "
        "upravuje příklad.\n\n## § 2\n\nTento zákon nabývá účinnosti dnem vyhlášení.\n\n## § 3\n\nZrušuje se "
        "předpis.\n").encode()
TAXT = "1/2021 Tuloverolain muuttamisesta"


def rec(name, unit="n:test", path=None, **kw):
    r = dict(unit=unit, act=name, path=path or name + ".md", work="w:%s/%s" % (unit, name), expression="current",
             holding=unit, retrieved_from="file:/fixture/" + (path or name), retrieved_at="2026-12-15T00:00:00Z")
    r.update(kw)
    return r


def bundle(items):
    out, stats = {}, []
    for r, data in items:
        stats.append(adapter.emit(out, r, data, keys, "test"))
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


def roles(b, kind):
    return [n.get("ext", {}).get("role") for n in b.rows("node") if n["kind"] == kind]


def test_number_title_line():
    b, [(tid, st)] = bundle([(rec("fi1"), FI)])
    assert st["provisions"] == 2 and "title" in roles(b, "heading")
    all_pass(b)


def test_publisher_line_after_title():
    b, [(tid, st)] = bundle([(rec("hu1"), HU)])
    assert st["provisions"] == 2 and "publisher_line" in roles(b, "note")
    all_pass(b)


def test_yaml_front_matter():
    b, [(tid, st)] = bundle([(rec("cz1"), YAML)])
    assert st["front_matter"] and st["provisions"] == 3 and "front_matter" in roles(b, "note")
    all_pass(b)


def test_crlf_offsets():
    b, [(tid, st)] = bundle([(rec("crlf"), HU.replace(b"\n", b"\r\n"))])
    assert st["provisions"] == 2
    all_pass(b)


def test_astral_and_trailing_empty_lines():
    s = FI.decode() .replace("henkilö.", "henkilö \U0001D538 \U00020000.") + "\n\n\n"
    b, [(tid, st)] = bundle([(rec("astral"), s.encode())])
    assert st["provisions"] == 2
    A = b.blobs[b.rows("text")[0]["text_sha256"]]
    for n in b.rows("node"):
        for seg in n["segments"]:
            A[seg[1]:seg[2]].decode("utf-8")      # spans cut on code point boundaries
    all_pass(b)


def test_line_offsets_match_whole_encoded_text():
    for raw in (FI, HU.replace(b"\n", b"\r\n"), (FI.decode() + "\U0001D538\n\n\n").encode()):
        A = adapter.as_text(raw)
        lines = A.decode("utf-8").split("\n")
        off = adapter.line_offsets(lines)
        for i, ln in enumerate(lines):
            assert A[off[i]:off[i] + len(ln.encode())] == ln.encode()


def test_reverse_order_two_paths_and_determinism():
    """Same bytes at two paths: two acquisitions, one source row, two trees; keys independent of order."""
    r1, r2 = rec("x", path="a/x.md"), rec("x2", path="b/x.md")
    b1, s1 = bundle([(r1, HU), (r2, HU)])
    b2, s2 = bundle([(r2, HU), (r1, HU)])
    acq = {a["acquisition_id"] for a in b1.rows("acquisition")}
    assert len(acq) == 2 and acq == {a["acquisition_id"] for a in b2.rows("acquisition")}
    assert len(b1.rows("source")) == 1
    assert {t for t, _ in s1} == {t for t, _ in s2} and len({t for t, _ in s1}) == 2
    k = lambda b: sorted((n["node_key"], n["content_key"], n["subtree_key"]) for n in b.rows("node"))
    assert k(b1) == k(b2)
    b3, s3 = bundle([(r1, HU), (r2, HU)])
    assert k(b3) == k(b1) and [t for t, _ in s3] == [t for t, _ in s1]
    all_pass(b1)


def test_acquisition_binds_revision():
    out = {}
    adapter.emit(out, rec("x", revision="aaa"), FI, keys, "t")
    adapter.emit(out, rec("x", revision="bbb"), FI, keys, "t")
    assert len({r["acquisition_id"] for r in out["acquisition"]}) == 2


def test_guard_routes_fail_closed():
    g = ownership.Guard(["n:test", "n:other"], claims={"n:other": "glc-f-gazette"},
                        claimed_paths={("/r", "c/z.md")}, tax_sha={adapter.sha(YAML): "tax/x.json"})
    assert g(rec("a"), FI)[0] == "emit"
    assert g(rec("a", unit="n:unknown"), FI) == ("held", {"reason": "unit_not_in_frozen_manifest"})
    assert g(rec("a", unit="n:other"), FI)[0] == "quarantine"
    assert g(rec("a", root="/r", path="c/z.md"), FI)[0] == "quarantine"
    assert g(rec("a"), None, True)[1]["reason"] == "directory_per_act_layout_not_this_family"
    assert g(rec("a"), YAML)[0] == "profile"
    assert g(rec("a", title=TAXT), FI)[1]["reason"] == "ownership_partition_unverified"
    assert g(rec("a", title="Laki yhdistyslain muuttamisesta"), FI)[0] == "emit"


def test_index_row_explains_preamble_only():
    st = dict(provisions=2, preamble=1)
    assert "explanation" in index_row("n:t", "a", "w:n:t/a", 3, st)
    assert "explanation" not in index_row("n:t", "a", "w:n:t/a", 4, st)
    assert "file not parsed here (route held)" == index_row("n:t", "a", "w", 4, None, "held")["explanation"]


def test_build_shard_store_layout(tmp_path, monkeypatch):
    from compiler.frontends.repoact import run as R
    root = tmp_path / "corpus"
    (root / "a" / "dir").mkdir(parents=True)
    for n, d in (("f.md", FI), ("h.md", HU), ("h2.md", HU), ("t.md", FI)):
        (root / "a" / n).write_bytes(d)
    scope = tmp_path / "gen1"
    scope.mkdir()
    (scope / "UNITS.json").write_text(json.dumps({"units": [dict(unit="n:test", root=str(root), licence="CC0",
                                                                  corpus_commit="c1")], "files_sha256": "x"}))
    rows = ["0\tn:test\tf\ta/f.md\t2\t\tLaki", "0\tn:test\th\ta/h.md\t2\t\tTörvény",
            "0\tn:test\th2\ta/h2.md\t\t\tTörvény", "0\tn:test\tt\ta/t.md\t2\t\t" + TAXT,
            "0\tn:test\td\ta/dir\t3\t\tLaki", "0\tn:test\tgone\ta/gone.md\t1\t\tLaki"]
    with gzip.open(scope / "FILES.tsv.gz", "wt") as f:
        f.write("\n".join(rows) + "\n")
    monkeypatch.setattr(R, "TAX_SHA", str(tmp_path / "none.tsv"))
    monkeypatch.setattr(R, "CLAIM_FILES", ())
    monkeypatch.setattr(R, "other_claims", lambda files=(): {})
    R.build_shard(str(scope), 0, "t")
    d = scope / "s00"
    assert (d / "manifest.json").exists() and (d / "tables").is_dir() and (d / "blobs").is_dir()
    st = [json.loads(l) for l in open(d / "stats.jsonl")]
    assert [s["route"] for s in st] == ["emit", "emit", "emit", "held", "held", "error"]
    assert [s["stated_legacy"] for s in st] == [2, 2, None, 2, 3, 1]
    assert all(s["stated"] is None and s["stated_basis"] == "legacy_index_incl_preamble_annex" for s in st)
    for s in st[:3]:
        assert s["sha_ok"] is True and s["replay"] == "pass" and s["validator"] == "pass", s
        assert s["tree_id"] and s["provisions"] == 2 and "nodes" in s and "references" in s
    for s in st[3:]:
        assert s["validator"] == "unknown" and s["replay"] == "unknown"     # never an inferred pass
    man = json.load(open(d / "manifest.json"))
    v = man["verdicts"]
    assert v["routes"] == {"emit": 3, "profile": 0, "quarantine": 0, "held": 2, "error": 1}
    assert v["validator_tree"]["pass"] == 3 and v["replay_tree"]["pass"] == 3
    assert man["host"] and man["threads"] == 1 and man["exit"] == "unknown_until_process_ends"
    R.stamp_exit(str(scope), 0, 0)
    assert json.load(open(d / "manifest.json"))["exit"] == 0
    b = Bundle.load(str(d))
    assert len(b.rows("source")) == 2 and len(b.rows("acquisition")) == 3 and len(b.rows("tree")) == 3
    assert R.build_shard(str(scope), 0, "t")[1] == "skipped"


def test_summary_counts_from_stats(tmp_path, monkeypatch):
    from compiler.frontends.repoact import run as R
    from compiler.frontends.repoact.summary import summarise
    root = tmp_path / "c"
    root.mkdir()
    (root / "f.md").write_bytes(FI)
    (root / "t.md").write_bytes(FI)
    scope = tmp_path / "g"
    scope.mkdir()
    (scope / "UNITS.json").write_text(json.dumps({"shards": 1, "units": [
        dict(unit="n:test", root=str(root), languages="fi,sv", files=2, manifest_provisions=4),
        dict(unit="n:x", root="/none", excluded="sealed")]}))
    with gzip.open(scope / "FILES.tsv.gz", "wt") as f:
        f.write("0\tn:test\tf\tf.md\t2\t\tLaki\n0\tn:test\tt\tt.md\t2\t\t%s\n" % TAXT)
    monkeypatch.setattr(R, "TAX_SHA", str(tmp_path / "none.tsv"))
    monkeypatch.setattr(R, "other_claims", lambda files=(): {})
    R.build_shard(str(scope), 0, "t")
    sm = summarise(str(scope))
    t = sm["total"]
    assert t["trees"] == 1 and t["provisions"] == 2 and t["route_held"] == 1 and sm["shares"]["basic_pass"] == 1.0
    assert t["reason_ownership_partition_unverified"] == 1 and sm["units_excluded"] == {"n:x": "sealed"}
    assert set(sm["by_language"]) == {"fi", "sv"} and sm["census_provisions"] == 4


def test_pilot_unit_excluded_before_listing():
    from compiler.frontends.repoact import run
    assert run.exclusion("n:ee", "/data/lint/corpora/estonia-law", {}) == "pilot unit: glc-p2-ee"
    assert run.exclusion("l:pl-radom", "/data/lint/local/corpora/poland-radom-city-law", {}) is None


def test_main_build_writes_runs_log(tmp_path, monkeypatch):
    from compiler.frontends.repoact import run as R
    root = tmp_path / "corpus"
    (root / "a").mkdir(parents=True)
    (root / "a" / "f.md").write_bytes(FI)
    scope = tmp_path / "gen1"
    scope.mkdir()
    (scope / "UNITS.json").write_text(json.dumps({"units": [dict(unit="n:test", root=str(root), licence="CC0",
                                                                  corpus_commit="c1")], "files_sha256": "x"}))
    with gzip.open(scope / "FILES.tsv.gz", "wt") as f:
        f.write("0\tn:test\tf\ta/f.md\t2\t\tLaki\n")
    monkeypatch.setattr(R, "TAX_SHA", str(tmp_path / "none.tsv"))
    monkeypatch.setattr(R, "CLAIM_FILES", ())
    assert R.main(["build", "--scope", str(scope), "--shards", "0-0", "--workers", "1", "--run", "t"]) == 0
    lines = [json.loads(l) for l in (scope / "RUNS.jsonl").read_text().splitlines()]
    assert lines[0]["shard"] == 0 and lines[-1]["exit"] == 0
    assert json.loads((scope / "s00" / "manifest.json").read_text())["exit"] == 0

# --- verify_one verdict rules: missing != N/A != pass; red prevails (coach 06, 21:00Z) ---
def _stub(monkeypatch, results):
    from compiler.frontends.repoact import run as R
    from glcv.checks import Result
    monkeypatch.setattr(R.checks, "run_all", lambda b, corpus=None: ([Result(*r) for r in results], None))
    monkeypatch.setattr(R, "finish", lambda b: b)
    return R


def test_verify_missing_c01_is_fail_when_applicable(monkeypatch):
    R = _stub(monkeypatch, [("C03_replay", 3, 3, []), ("C02_x", 2, 2, [])])
    v = R.verify_one({"text": [{"method": "as_received"}]}, "t")
    assert v["replay"] == "fail" and v["missing_checks"] == ["C01_replay_source"]


def test_verify_c01_not_required_without_as_received(monkeypatch):
    R = _stub(monkeypatch, [("C03_replay", 3, 3, []), ("C02_x", 2, 2, [])])
    v = R.verify_one({"text": [{"method": "markup_stripped"}]}, "t")
    assert v["replay"] == "pass" and v["validator"] == "pass" and v["missing_checks"] == []


def test_verify_all_green_zero_denominators_is_unknown(monkeypatch):
    R = _stub(monkeypatch, [("C01_replay_source", 0, 0, []), ("C03_replay", 0, 0, []), ("C02_x", 0, 0, [])])
    v = R.verify_one({"text": [{"method": "as_received"}]}, "t")
    assert v["replay"] == "unknown" and v["validator"] == "unknown"
    assert v["zero_denominator"] == ["C01_replay_source", "C03_replay"]


def test_verify_red_prevails(monkeypatch):
    R = _stub(monkeypatch, [("C01_replay_source", 0, 0, []), ("C03_replay", 1, 2, ["x"]), ("C02_x", 0, 1, ["y"])])
    v = R.verify_one({"text": [{"method": "as_received"}]}, "t")
    assert v["replay"] == "fail" and v["validator"] == "fail"
    assert v["denominators"]["C03_replay"] == [1, 2]


def test_verify_duplicate_red_then_green_fails(monkeypatch):
    """Coach 08: a red row followed by a green row for the same check must not pass."""
    R = _stub(monkeypatch, [("C03_replay", 1, 2, ["x"]), ("C03_replay", 2, 2, []),
                            ("C02_x", 0, 1, ["y"]), ("C02_x", 1, 1, [])])
    v = R.verify_one({"text": [{"method": "markup_stripped"}]}, "t")
    assert v["replay"] == "fail" and v["validator"] == "fail"
    assert v["duplicate_checks"] == ["C03_replay", "C02_x"]
    assert v["denominators"]["C03_replay"] == [1, 2] and v["denominators"]["C02_x"] == [0, 1]


def test_verify_duplicate_green_rows_rejected(monkeypatch):
    """Two green rows for one check are rejected too, and give no positive validator evidence."""
    R = _stub(monkeypatch, [("C03_replay", 2, 2, []), ("C02_x", 1, 1, []), ("C02_x", 1, 1, [])])
    v = R.verify_one({"text": [{"method": "markup_stripped"}]}, "t")
    assert v["replay"] == "pass" and v["validator"] == "fail" and v["failed_checks"] == ["C02_x"]


def test_verify_positive_coverage_real_bundle():
    """A real tree (no stubs) must reach pass with non-zero denominators on both replays."""
    from compiler.frontends.repoact import run as R
    one = {}
    adapter.emit(one, rec("fi1", path="fi1.txt"), FI, keys, "t")
    v = R.verify_one(one, "t")
    assert v["replay"] == "pass", v
    assert v["validator"] == "pass", v
    for c in ("C01_replay_source", "C03_replay"):
        assert v["denominators"][c][1] > 0


def test_form_feed_ends_a_line_like_the_index():
    """The legacy index reads text with str.splitlines(): a form feed (page break) ends a line, so a
    designation after it starts a provision. Offsets must still replay against the whole bytes."""
    GR = ("ΝΟΜΟΣ ΥΠ' ΑΡΙΘ. 1\nΤίτλος\nΆρθρο 1\nΠρώτο κείμενο.\nΆρθρο 2\nΔεύτερο τέλος.\fΆρθρο 3\n"
          "Τρίτο κείμενο.\n").encode()
    lines, seps = adapter.split_lines(GR.decode())
    assert lines[:-1] == GR.decode().splitlines() and lines[-1] == "" and seps.count("\f") == 1
    off = adapter.line_offsets(lines, seps)
    for i, ln in enumerate(lines):
        assert GR[off[i]:off[i] + len(ln.encode())] == ln.encode()
    one = {}
    tid, st = adapter.emit(one, rec("gr1", path="gr1.txt"), GR, keys, "t")
    assert st["provisions"] == 3, st
    from compiler.frontends.repoact import run as R
    v = R.verify_one(one, "t")
    assert v["replay"] == "pass" and v["validator"] == "pass", v


def test_split_lines_rebuilds_text():
    for s in ("", "a", "a\n", "a\fb\n\nc", "x\u2028y\x85z\n", "𝔸\n\f"):
        lines, seps = adapter.split_lines(s)
        assert "".join(l + (seps[i] if i < len(seps) else "") for i, l in enumerate(lines)) == s
        assert len(lines) == len(seps) + 1


def test_index_row_stale_rows_explain_only_up_to_their_number():
    st = dict(provisions=8, preamble=0)
    assert "explanation" in index_row("n:t", "a", "w:n:t/a", 9, st, stale=1)
    assert "explanation" not in index_row("n:t", "a", "w:n:t/a", 10, st, stale=1)
    assert "explanation" not in index_row("n:t", "a", "w:n:t/a", 9, st, stale=0)


def test_stale_rows_counts_reference_line_starts():
    from compiler.frontends.repoact.run import stale_rows
    lines = ["Άρθρο 1", "Κείμενο.", "άρθρο 1 παρ. 1 του ν. 1590/1986 (Α΄− 49) και άλλες διατάξεις που ισχύουν",
             "Άρθρο 2", "Κείμενο."]
    assert stale_rows(lines, [dict(line_start=1), dict(line_start=3), dict(line_start=4)]) == 1
    assert stale_rows(lines, [dict(line_start=2, path=["pre"]), dict(line_start=3, path=["art", "1"])]) == 1


def test_index_row_annexes_and_combined_explanation():
    st = dict(provisions=52, preamble=1, annexes=5)
    r = index_row("n:t", "a", "w:n:t/a", 58, st)
    assert "5 annexes" in r["explanation"] and "1 preamble" in r["explanation"]
    assert "explanation" not in index_row("n:t", "a", "w:n:t/a", 59, st)
    assert "explanation" in index_row("n:t", "a", "w:n:t/a", 59, st, stale=1)
    assert "explanation" not in index_row("n:t", "a", "w:n:t/a", 52, st)


def test_staged_read_records_original_paths(tmp_path, monkeypatch):
    """A shard built from a read-only staged copy equals the direct build; records keep the original path."""
    from compiler.frontends.repoact import run as R
    real = tmp_path / "real"
    (real / "a").mkdir(parents=True)
    for n, d in (("f.md", FI), ("h.md", HU)):
        (real / "a" / n).write_bytes(d)
    stage = tmp_path / "stage"
    copy = stage / str(real).lstrip("/")
    (copy / "a").mkdir(parents=True)
    for n in ("f.md", "h.md"):
        (copy / "a" / n).write_bytes((real / "a" / n).read_bytes())
    monkeypatch.setattr(R, "TAX_SHA", str(tmp_path / "none.tsv"))
    monkeypatch.setattr(R, "other_claims", lambda files=(): {})
    out = {}
    for name, st in (("direct", ""), ("staged", str(stage))):
        scope = tmp_path / name
        scope.mkdir()
        (scope / "UNITS.json").write_text(json.dumps({"units": [dict(unit="n:test", root=str(real), licence="CC0",
                                                                      corpus_commit="c1")]}))
        with gzip.open(scope / "FILES.tsv.gz", "wt") as f:
            f.write("0\tn:test\tf\ta/f.md\t2\t\tLaki\n0\tn:test\th\ta/h.md\t2\t\tTörvény\n")
        monkeypatch.setattr(R, "STAGE", st)
        if name == "staged":
            for n in ("f.md", "h.md"):
                (real / "a" / n).unlink()          # the staged build can only read the copy
        R.build_shard(str(scope), 0, "t")
        d = scope / "s00"
        out[name] = ([{k: v for k, v in json.loads(l).items() if k != "ms"} for l in open(d / "stats.jsonl")],
                     {t: open(d / "tables" / t).read() for t in sorted(os.listdir(d / "tables"))})
        m = json.load(open(d / "manifest.json"))
        assert m["staged"] is bool(st) and len(m["engine_core_sha256"]) == 64
    assert out["direct"] == out["staged"]
    assert [s["route"] for s in out["staged"][0]] == ["emit", "emit"]
    assert ("file:" + str(real / "a" / "f.md")) in out["staged"][1]["acquisition.jsonl"]
    assert str(stage) not in "".join(out["staged"][1].values())


def test_guard_act_identity_routes_tax_acts_by_number():
    acts = ownership.tax_acts_of([("GR", "gr/n4646_2019_text-layer_greece-law.json"),
                                  ("GR", "gr/n4512_2018_art214_greece-law.json"),
                                  ("GR", "gr/kfe_art011_v20251219_greece-law.json")])
    g = ownership.Guard(["n:gr", "l:gr-attica"], tax_acts=acts)
    r = g(rec("a", unit="n:gr", act="laws/2019/4646/text-layer"), FI)
    assert r == ("profile", {"upstream_file": "gr/n4646_2019_text-layer_greece-law.json", "rule": "act_identity"})
    r = g(rec("a", unit="n:gr", act="laws/2018/4512/text-layer"), FI)
    assert r[0] == "held" and r[1]["reason"] == "tax_tree_covers_part_of_act"
    assert g(rec("a", unit="n:gr", act="laws/2019/4647/text-layer"), FI)[0] == "emit"
    assert g(rec("a", unit="l:gr-attica", act="laws/2019/4646/text-layer"), FI)[0] == "emit"
    assert ownership.Guard(["n:gr"])(rec("a", unit="n:gr", act="laws/2019/4646/text-layer"), FI)[0] == "emit"


def test_no_provision_key_minted_outside_resolver():
    out = {}
    adapter.emit(out, rec("x"), FI, keys, "t")
    nodes = [n for n in out["node"] if n["kind"] == "provision"]
    assert nodes
    for n in nodes:
        assert "provision_key" not in n
        assert n["ext"]["identity_status"] == "pending"
        c = n["ext"]["provision_candidate"]
        assert c["work"] == "w:n:test/x" and c["path"] and len(c["digest"]) == 20


def test_acquisition_states_rights_and_retrieval_basis():
    out = {}
    adapter.emit(out, rec("x", commit="abc"), FI, keys, "t")
    adapter.emit(out, rec("y"), FI, keys, "t")
    a = {r["path"]: r for r in out["acquisition"]}
    assert a["x.md"]["rights"] == "not_recorded" and a["x.md"]["retrieval_basis"] == "corpus_commit"
    assert a["y.md"]["retrieval_basis"] == "held_copy_mtime" and a["y.md"]["licence"] == "not_recorded"


def test_shard_digest_covers_content_not_manifest(tmp_path):
    from compiler.frontends.repoact import run
    (tmp_path / "tables").mkdir()
    (tmp_path / "tables" / "a.jsonl").write_text("1")
    (tmp_path / "stats.jsonl").write_text("{}")
    (tmp_path / "manifest.json").write_text("{}")
    d0 = run.shard_digest(str(tmp_path))
    (tmp_path / "manifest.json").write_text('{"x": 1}')
    assert run.shard_digest(str(tmp_path)) == d0
    (tmp_path / "tables" / "a.jsonl").write_text("2")
    assert run.shard_digest(str(tmp_path)) != d0


def _spoil_one_blob(monkeypatch, R):
    """The shard is saved, then one saved blob no longer hashes to its name."""
    save = R.Bundle.save

    def spoiled(self, path):
        save(self, path)
        blobs = os.path.join(path, "blobs")
        with open(os.path.join(blobs, min(n for n in os.listdir(blobs) if len(n) == 64)), "ab") as f:
            f.write(b"x")
    monkeypatch.setattr(R.Bundle, "save", spoiled)


def test_failed_blob_hash_reaches_the_manifest(tmp_path, monkeypatch):
    from compiler.frontends.repoact import run as R
    root, scope = tmp_path / "corpus", tmp_path / "gen1"
    root.mkdir()
    scope.mkdir()
    (root / "f.md").write_bytes(FI)
    (root / "h.md").write_bytes(HU)
    (scope / "UNITS.json").write_text(json.dumps({"units": [dict(unit="n:test", root=str(root), licence="CC0",
                                                                  corpus_commit="c1")], "files_sha256": "x"}))
    with gzip.open(scope / "FILES.tsv.gz", "wt") as f:
        f.write("0\tn:test\tf\tf.md\t2\t\tLaki\n0\tn:test\th\th.md\t2\t\tT\u00f6rv\u00e9ny\n")
    monkeypatch.setattr(R, "TAX_SHA", str(tmp_path / "none.tsv"))
    monkeypatch.setattr(R, "CLAIM_FILES", ())
    monkeypatch.setattr(R, "other_claims", lambda files=(): {})
    _spoil_one_blob(monkeypatch, R)
    R.build_shard(str(scope), 0, "t")
    d = str(scope / "s00")
    st = [json.loads(l) for l in open(os.path.join(d, "stats.jsonl"))]
    em = [s for s in st if s["route"] == "emit"]
    assert em and all(s["sha_ok"] is False for s in em)
    man = json.load(open(os.path.join(d, "manifest.json")))
    assert man["verdicts"]["sha_ok"] == {"true": 0, "false": len(em)}      # the manifest agrees with the stats
    assert man["content_digest"] == R.shard_digest(d)
