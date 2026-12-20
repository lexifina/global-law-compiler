"""FLAG-60120 (seadused/kmsk, "index para:11..371 absent"): measured, not an index or tree loss.

At PIN the held snapshot of seadused/kmsk has 100 provision files. The flat index
(/data/lint/index/ee) and the adapter's trees both cover exactly those 100 files. The
paragraphs 11..371 are absent from the snapshot itself: the files were deleted in the
history (76b92bfccb8 2004-01-08, 4a55bb803bd 2004-04-25, ec3facba89c 2009-07-01). Their
earlier text is kept by the version records: every deleted path has its add observation
with text and a dated deletion observation plus a removal row. Counts come from git here,
not from the module under test.
"""
import os
import re
import subprocess

import pytest
from conftest import HISTORY
from ee_git import versions as V
from ee_git import run_bundle as RB

H = str(HISTORY)
ENV = dict(os.environ, GIT_NO_LAZY_FETCH="1")
ACT = "seadused/kmsk"
INDEX = os.environ.get("GLC_EE_INDEX", "/data/lint/index/ee")
DELETING = {"76b92bfccb8": "2004-01-08", "4a55bb803bd": "2004-04-25", "ec3facba89c": "2009-07-01"}


def _git(*a, text=True):
    return subprocess.run(["git", "-C", H, "-c", "gc.auto=0", "-c", "maintenance.auto=false", *a],
                          capture_output=True, text=text, env=ENV, check=True, timeout=900).stdout


def _num(path):
    """(number, inserted index) of para-N.md or para-NbK.md; para-N-M.md (a joint range) -> (N, -1)."""
    m = re.fullmatch(r".*/para-(\d+)(?:b(\d+)|-(\d+))?\.md", path)
    if not m:
        return None
    return (int(m.group(1)), -1 if m.group(3) else int(m.group(2) or 0))


def _gap(nums, lo=1):
    have = sorted({n for n, s in nums if s == 0})
    return [n for n in range(lo, have[-1] + 1) if n not in have]


@pytest.fixture(scope="module")
def current():
    names = _git("ls-tree", "--name-only", V.PIN, ACT + "/").split()
    return sorted(p for p in names if V.is_provision(p))


@pytest.fixture(scope="module")
def ever():
    out = _git("log", "--no-renames", "--name-status", "--format=", V.PIN, "--", ACT)
    return sorted({ln.split("\t")[1] for ln in out.splitlines()
                   if ln.strip() and V.is_provision(ln.split("\t")[1])})


def test_snapshot_has_100_files_and_gap_is_the_corpus(current):
    assert len(current) == 100
    gap = _gap([_num(p) for p in current])
    assert gap[0] == 11 and gap[-1] == 371 and len(gap) == 279     # the flag's own range


def test_trees_cover_every_file(current):
    files = [(p, _git("show", f"{V.PIN}:{p}", text=False)) for p in current]
    b, stats = RB.build(files, "run-test-60120")
    routed = {r["path"] for r in b.manifest["routing"]}
    treed = {s["path"] for s in stats}
    assert treed | routed == set(current) and not (treed & routed)
    assert len(b.rows("tree")) == len(treed)
    # "# ." files carry no printed label: no label key is invented for them
    blank = [s for s in stats if s.get("label_key") is None]
    assert all(s["state"] in ("empty", "unknown") for s in blank)


def test_index_covers_the_same_files(current):
    pq = pytest.importorskip("pyarrow.parquet")
    if not os.path.exists(f"{INDEX}/provisions.parquet"):
        pytest.skip("flat index not held here")
    t = pq.read_table(f"{INDEX}/provisions.parquet", columns=["act_id", "file"]).to_pylist()
    files = {r["file"] for r in t if r["act_id"] == ACT}
    assert files == set(current)


@pytest.fixture(scope="module")
def kmsk_versions():
    cs = V.read_log(H, V.PIN)
    for c in cs:
        c["files"] = [f for f in c["files"] if f[2].startswith(ACT + "/")]
    cs = [c for c in cs if c["files"]]
    specs = [f"{c['sha']}:{o}" for c in cs for st, o, cur in c["files"]
             if st != "D" and V.is_provision(cur)]
    return V.build(cs, V.blob_facts(H, specs))


def test_deleted_paragraphs_keep_their_history(current, ever, kmsk_versions):
    T = kmsk_versions
    gone = set(ever) - set(current)
    assert len(gone) == 236
    obs = {}
    for o in T["observation"]:
        obs.setdefault(o["path"], []).append(o)
    removed = {r["path"]: r for r in T["removal"]}
    for p in gone:
        rows = obs[p]
        assert rows[0]["change"] == "A" and rows[0]["blob"], p
        assert rows[-1]["change"] == "D", p
        assert rows[-1]["revision"][:11] in DELETING, p
        assert removed[p]["date"] == DELETING[rows[-1]["revision"][:11]], p
    o11 = obs["seadused/kmsk/para-011.md"]
    assert o11[0]["first_line"].startswith("# § 11.") and o11[0]["text_state"] == "text"
    # every number in the flag's gap was either a held file deleted in history (text kept
    # above) or never a file in any held commit (no text held anywhere, nothing to lose)
    cur = {n for n, _ in (_num(p) for p in current)}
    gap = [n for n in range(11, 372) if n not in cur]
    held = set()
    for p in ever:
        m = re.fullmatch(r".*/para-(\d+)(?:-(\d+))?\.md", p)
        if m:
            held |= set(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
    deleted = [n for n in gap if n in held]
    never = [n for n in gap if n not in held]
    assert (len(gap), len(deleted), len(never)) == (279, 242, 37)
    assert never == [*range(75, 91), *range(93, 109), 285, 342, 343, 344, 345]
