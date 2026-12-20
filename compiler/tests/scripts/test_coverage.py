"""Coverage matrix: non-Latin units only, sealed units never listed, owners from claims and frozen
manifests, everything else UNCLAIMED (fail closed)."""
import json

from scripts import coverage as C


def _census(tmp_path):
    rows = [
        {"u": "n:jp", "acts": 2, "provs": 20, "langs": ["ja"], "famkey": "F1A", "lay": "A", "root": "/c/jp"},
        {"u": "l:cn-wuxi", "acts": 1, "provs": 7, "langs": ["zh"], "famkey": "F2A", "lay": "A", "root": "/c/wuxi"},
        {"u": "n:tw", "acts": 1, "provs": 5, "langs": ["zh"], "famkey": "F1A", "lay": "A", "root": "/c/tw"},
        {"u": "n:rs", "acts": 1, "provs": 9, "langs": ["sr"], "famkey": "F1A", "lay": "A", "root": "/c/rs"},
        {"u": "n:fr", "acts": 1, "provs": 9, "langs": ["fr"], "famkey": "F1A", "lay": "A", "root": "/c/fr"},
        {"u": "n:en", "acts": 1, "provs": 9, "langs": ["['en']"], "famkey": "F1A", "lay": "A", "root": "/c/en"},
        {"u": "c:coe-ecthr", "acts": 1, "provs": 9, "langs": ["ru"], "famkey": "C", "lay": "A",
         "root": "/data/lint/jud/corpora/coe-ecthr"},
        {"u": "n:mm", "acts": 1, "provs": 3, "langs": ["my"], "famkey": "F1A", "lay": "A", "root": "/c/mm"},
        {"u": "n:lk", "acts": 1, "provs": 2, "langs": ["ta"], "famkey": "F1A", "lay": "A", "root": "/c/lk"},
        {"u": "n:et", "acts": 1, "provs": 4, "langs": ["am,en"], "famkey": "F1A", "lay": "A", "root": "/c/et"},
    ]
    p = tmp_path / "census.jsonl"
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    return str(p)


def _owners(tmp_path):
    glc = tmp_path / "glc"; glc.mkdir()
    (glc / "claims-x.tsv").write_text("n:rs\tglc-f-x\t2026-12-15T20:00Z\n", encoding="utf-8")
    store = tmp_path / "store"; (store / "glc-f-y" / "gen1").mkdir(parents=True)
    (store / "glc-f-y" / "gen1" / "UNITS.json").write_text(json.dumps(
        {"units": [{"unit": "n:tw"}, {"unit": "l:cn-wuxi", "excluded": "out of scope"}]}))
    return C.owners(glc=str(glc), store=str(store), repo_prov=False)


def test_matrix_rows(tmp_path):
    rows = {r[0]: r for r in C.matrix(_census(tmp_path), _owners(tmp_path))}
    assert set(rows) == {"n:jp", "l:cn-wuxi", "n:tw", "n:rs", "n:mm", "n:lk", "n:et"}   # no Latin, no sealed
    assert rows["n:jp"][2:4] == ("Jpan", "ja-Jpan/1") and rows["n:jp"][6] == "glc-p5-jp"
    assert rows["n:tw"][2:4] == ("Hant", "zh-Hant/1") and rows["n:tw"][6] == "glc-f-y"
    assert rows["l:cn-wuxi"][2:4] == ("Hans", "zh-Hans/1")
    assert rows["l:cn-wuxi"][6] == "UNCLAIMED"           # excluded in the manifest: not owned
    assert rows["n:rs"][2:4] == ("Cyrl", "sr-Cyrl/1") and rows["n:rs"][6] == "glc-f-x"
    assert rows["n:mm"][2:4] == ("Mymr", "my-Mymr/1")
    assert rows["n:lk"][2:4] == ("Taml", "none")          # no grammar: shallow tree, still counted
    assert rows["n:et"][3] == "per-file"                   # two languages: decided per file
    assert rows["n:et"][1] == "am,en"


def test_sealed_never_listed(tmp_path):
    rows = C.matrix(_census(tmp_path), {})
    assert not any("coe-ecthr" in r[0] or "coe-ecthr" in r[10] for r in rows)


def test_junk_language_strings():
    assert C.lang_base("['en']") == "en"
    assert C.lang_base("zh-Hant") == "zh"
    assert C.script_of_lang(["['en']"], "n:en") is None


def test_write_roundtrip(tmp_path):
    rows = C.matrix(_census(tmp_path), {})
    out = tmp_path / "m.tsv"
    C.write(str(out), rows)
    lines = out.read_text(encoding="utf-8").splitlines()
    assert lines[0].split("\t") == list(C.HEAD) and len(lines) == len(rows) + 1


def test_crosstest_lines_ours_right():
    """Our side of the land-prov cross-test: every printed line reads to its correct key."""
    from scripts import crosstest_landprov as X
    bad = [(l, X.ours(l), w) for l, w in X.LINES if X.ours(l) != w]
    assert not bad, bad
