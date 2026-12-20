"""premint.py: one sequential mint of a generation's registry; workers load it frozen."""
import csv, json, os, subprocess, sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
FE = os.path.join(ROOT, "compiler", "frontends")
sys.path.insert(0, ROOT); sys.path.insert(0, FE); sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))
from courts2 import common  # noqa: E402

COLS = ["decision_id", "court_id", "level", "date", "case_number", "official_identifier", "decision_type",
        "language", "official_url", "source"]
TEXT = "VRHOVNI SUD REPUBLIKE HRVATSKE\nBroj: Rev %d/2020-2\n\nU I M E   R E P U B L I K E   H R V A T S K E\n\nR J E Š E N J E\n\nRevizija se odbija.\n"


def make(tmp, ids, staged, other=()):
    stage = tmp / "stage"; (stage / "hr-vsrh" / "text").mkdir(parents=True)
    p = tmp / "decisions.csv"
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS); w.writeheader()
        for n, i in enumerate(ids):
            w.writerow(dict(decision_id=i, court_id="hr-other" if i in other else "hr-vsrh", level="J1",
                            date="2020-01-01", decision_type="Rješenje", language="hr", source="x"))
            if i in staged:
                (stage / "hr-vsrh" / "text" / (i + ".txt")).write_text(TEXT % (n % 2), encoding="utf-8")
    return stage, p


def premint(tmp, stage, p):
    out = tmp / "gen"
    r = subprocess.run([sys.executable, os.path.join(FE, "courts2", "premint.py"), "--out", str(out), "--stage",
                        str(stage), "--court", "hr-vsrh=%s" % p, "--procs", "2"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-1500:]
    return out


def test_premint_order_skips_and_frozen_reload(tmp_path):
    ids = ["d3", "d1", "d4", "d2", "d5"]
    stage, p = make(tmp_path, ids, staged={"d3", "d1", "d2", "d5"}, other={"d5"})
    out = premint(tmp_path, stage, p)
    info = json.load(open(out / "premint.json"))
    c = info["courts"][0]
    assert c["minted"] == 3 and c["skipped"] == {"other_court": 1, "no_revision": 0, "not_staged": 1}
    binds = [json.loads(l) for l in open(out / "registry.jsonl.bind.jsonl")]
    assert [b["decision"] for b in binds] == ["hr-vsrh/d1", "hr-vsrh/d2", "hr-vsrh/d3"]  # shard order = decision_id
    m = common.Minter(str(out / "registry.jsonl"), frozen=True)
    assert m.head() == {"seq": 3, "hash": binds[-1]["hash"]}
    assert m.work_expr("hr-vsrh/d2") == (binds[1]["work"], binds[1]["expression"])
    with pytest.raises(ValueError, match="binding_frozen"):
        m.work_expr("hr-vsrh/d4")
    counts = json.load(open(out / "idcount.json"))["counts"]
    assert all(k.startswith("hr-vsrh|") for k in counts)
    assert sum(counts.values()) == info["courts"][0]["id_occurrences"]


def test_premint_is_deterministic_and_swap_fails(tmp_path):
    ids = ["a%d" % i for i in range(6)]
    stage, p = make(tmp_path, ids, staged=set(ids))
    out = premint(tmp_path, stage, p)
    first = {f: open(out / f, "rb").read() for f in ("registry.jsonl", "registry.jsonl.bind.jsonl", "idcount.json")}
    out2 = premint(tmp_path, stage, p)
    assert first == {f: open(out2 / f, "rb").read() for f in first}
    lines = first["registry.jsonl.bind.jsonl"].splitlines(keepends=True)
    lines[0], lines[1] = lines[1], lines[0]
    open(out / "registry.jsonl.bind.jsonl", "wb").write(b"".join(lines))
    with pytest.raises(ValueError, match="binding_chain|binding_order"):
        common.Minter(str(out / "registry.jsonl"), frozen=True)
